"""MCP server: read-only standing settlement instruction (SSI) lookup.

SSI data is CONFIDENTIAL - account numbers are masked before leaving this server.
Run locally (stdio):  uv run python -m sdc.mcp_servers.ssi_lookup.server
"""

from mcp.server.mcpserver import MCPServer

from sdc import data_access
from sdc.guardrails.redaction import mask_account

mcp = MCPServer(
    name="ssi-lookup",
    instructions="Read-only lookup of standing settlement instructions per counterparty.",
)


@mcp.tool()
def get_ssi(counterparty_id: str) -> dict:
    """Return the standing settlement instruction on file for a counterparty ID
    (e.g. 'CP-ALPHA'): custodian BIC, masked account number and currency. Read-only.
    Returns {"error": ...} if no SSI exists for the counterparty."""
    ssi = data_access.get_ssi(counterparty_id)
    if ssi is None:
        return {"error": f"no SSI for counterparty {counterparty_id}"}
    out = ssi.model_dump()
    out["account_number"] = mask_account(ssi.account_number)
    return out


if __name__ == "__main__":
    mcp.run()
