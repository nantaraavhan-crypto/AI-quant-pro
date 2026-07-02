import pandas as pd


def get_institutional_flow_summary() -> dict:
    return {
        "FII Flow": "Data source required",
        "DII Flow": "Data source required",
        "Delivery Data": "Data source required",
        "Bulk Deals": "Data source required",
        "Status": "Institutional flow requires NSE/BSE files or paid data API."
    }


def mock_flow_table() -> pd.DataFrame:
    return pd.DataFrame([
        {"Category": "FII", "Flow": "Unavailable", "Interpretation": "Connect data source"},
        {"Category": "DII", "Flow": "Unavailable", "Interpretation": "Connect data source"},
        {"Category": "Delivery", "Flow": "Unavailable", "Interpretation": "Connect data source"},
    ])