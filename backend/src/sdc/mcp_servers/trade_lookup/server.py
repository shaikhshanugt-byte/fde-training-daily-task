"""MCP server: read-only trade lookup.

Run locally (stdio):  uv run python -m sdc.mcp_servers.trade_lookup.server
"""

from mcp.server.mcpserver import MCPServer

from sdc import data_access

mcp = MCPServer(
    name="trade-lookup",
    instructions="Read-only lookup of booked trades in Northbridge trade capture.",
)


@mcp.tool()
def get_trade(trade_id: str) -> dict:
    """Return the booked trade for a trade ID (e.g. 'T-1001'): counterparty, ISIN, side,
    quantity, price, trade date and settlement date. Read-only; never modifies a trade.
    Returns {"error": ...} if the trade ID does not exist."""
    trade = data_access.get_trade(trade_id)
    return trade.model_dump() if trade else {"error": f"trade {trade_id} not found"}


if __name__ == "__main__":
    mcp.run()
