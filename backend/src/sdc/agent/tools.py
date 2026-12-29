"""Tool dispatch for the agent.

Increment 2.2: tools start as local functions. Increment 2.7 replaces ``call_tool`` with an MCP
client session so the agent reaches the servers through MCP, not direct imports.
"""

from collections.abc import Callable
from typing import Any

from sdc.mcp_servers.ssi_lookup.server import get_ssi
from sdc.mcp_servers.trade_lookup.server import get_trade

TOOLS: dict[str, Callable[..., dict[str, Any]]] = {"get_trade": get_trade, "get_ssi": get_ssi}


def call_tool(name: str, **kwargs: Any) -> dict[str, Any]:
    if name not in TOOLS:
        raise KeyError(f"unknown tool {name}")
    return TOOLS[name](**kwargs)
