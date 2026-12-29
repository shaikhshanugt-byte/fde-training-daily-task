"""Retrieve cited SOP chunks.

Local fallback: naive keyword scoring over Markdown sections in data/sops.
TODO(2.3): swap for bedrock-agent-runtime ``retrieve`` against the Knowledge Base.
"""

import re

from sdc.rag.ingest import list_sop_files
from sdc.schemas import Citation

_WORD = re.compile(r"[a-z]{3,}")


def _sections(text: str) -> list[tuple[str, str]]:
    parts = re.split(r"^#{1,3}\s+(.+)$", text, flags=re.MULTILINE)
    # parts = [preamble, heading1, body1, heading2, body2, ...]
    return [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)]


def retrieve(query: str, k: int = 3) -> list[Citation]:
    terms = set(_WORD.findall(query.lower().replace("_", " ")))
    scored: list[tuple[int, Citation]] = []
    for path in list_sop_files():
        for heading, body in _sections(path.read_text()):
            score = len(terms & set(_WORD.findall(f"{heading} {body}".lower())))
            if score:
                citation = Citation(document=path.name, section=heading, snippet=body[:300])
                scored.append((score, citation))
    scored.sort(key=lambda s: s[0], reverse=True)
    return [c for _, c in scored[:k]]
