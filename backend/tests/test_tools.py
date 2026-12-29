from sdc.agent.tools import call_tool


def test_get_trade_found():
    assert call_tool("get_trade", trade_id="T-1001")["isin"] == "US0378331005"


def test_get_trade_missing():
    assert "error" in call_tool("get_trade", trade_id="T-9999")


def test_get_ssi_masks_account_number():
    ssi = call_tool("get_ssi", counterparty_id="CP-ALPHA")
    assert ssi["account_number"] == "********2333"
