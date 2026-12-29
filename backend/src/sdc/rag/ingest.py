"""Ingest SOPs into the knowledge base.

TODO(2.3): upload data/sops to S3 and start a Bedrock Knowledge Base ingestion job
(bedrock-agent: start_ingestion_job). Record the vector-store choice in docs/04-architecture.
"""

from pathlib import Path

from sdc.config import get_settings


def list_sop_files(sop_dir: Path | None = None) -> list[Path]:
    sop_dir = sop_dir or get_settings().data_dir / "sops"
    return sorted(sop_dir.glob("*.md"))
