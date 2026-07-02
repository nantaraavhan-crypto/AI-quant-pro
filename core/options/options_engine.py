import pandas as pd


def calculate_option_chain_summary(symbol: str = "NIFTY") -> dict:
    return {
        "Symbol": symbol,
        "PCR": "Coming soon",
        "Max Pain": "Coming soon",
        "Highest Call OI": "Coming soon",
        "Highest Put OI": "Coming soon",
        "Status": "Option chain requires broker/NSE option-chain source."
    }


def mock_options_table() -> pd.DataFrame:
    return pd.DataFrame([
        {"Strike": 22000, "Call OI": 120000, "Put OI": 90000, "Signal": "Resistance"},
        {"Strike": 22100, "Call OI": 95000, "Put OI": 110000, "Signal": "Neutral"},
        {"Strike": 22200, "Call OI": 70000, "Put OI": 150000, "Signal": "Support"},
    ])