"""Bedrock Converse API wrapper with token/cost logging and JSON-output retry.

Increments: 1.0 (first Converse call), 2.1 (structured triage call).
"""

import json
import logging
from dataclasses import dataclass
from typing import Any

import boto3
from pydantic import BaseModel, ValidationError

from sdc.config import get_settings

logger = logging.getLogger(__name__)


@dataclass
class LLMResponse:
    text: str
    input_tokens: int
    output_tokens: int


def _client():
    return boto3.client("bedrock-runtime", region_name=get_settings().aws_region)


def converse(prompt: str, system: str | None = None, **inference: Any) -> LLMResponse:
    """Single-turn Converse call. Logs token usage for the cost model (1.7)."""
    settings = get_settings()
    kwargs: dict[str, Any] = {
        "modelId": settings.bedrock_model_id,
        "messages": [{"role": "user", "content": [{"text": prompt}]}],
        "inferenceConfig": {"maxTokens": 1024, "temperature": 0.0, **inference},
    }
    if system:
        kwargs["system"] = [{"text": system}]

    resp = _client().converse(**kwargs)
    usage = resp.get("usage", {})
    out = LLMResponse(
        text=resp["output"]["message"]["content"][0]["text"],
        input_tokens=usage.get("inputTokens", 0),
        output_tokens=usage.get("outputTokens", 0),
    )
    logger.info(
        "converse model=%s in_tokens=%d out_tokens=%d",
        settings.bedrock_model_id,
        out.input_tokens,
        out.output_tokens,
    )
    return out


def converse_json[T: BaseModel](
    prompt: str, schema: type[T], system: str | None = None, max_retries: int = 2
) -> T:
    """Ask for JSON matching ``schema``; retry with the validation error if output is invalid."""
    instructions = (
        f"{prompt}\n\nRespond with ONLY a JSON object matching this JSON schema:\n"
        f"{json.dumps(schema.model_json_schema())}"
    )
    last_error: Exception | None = None
    for attempt in range(max_retries + 1):
        text = converse(instructions, system=system).text.strip()
        text = text.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        try:
            return schema.model_validate_json(text)
        except ValidationError as exc:
            last_error = exc
            logger.warning("invalid JSON from model (attempt %d): %s", attempt + 1, exc)
            instructions += f"\n\nYour previous answer was invalid: {exc}. Try again."
    raise ValueError(f"model did not return valid {schema.__name__}") from last_error
