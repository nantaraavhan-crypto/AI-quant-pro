from pathlib import Path
import pandas as pd


def get_latest_research_summary():
    files = sorted(Path("reports/experiments").glob("*.csv"), reverse=True)

    if not files:
        return {
            "available": False,
            "message": "No research reports found.",
            "file": None,
            "data": pd.DataFrame()
        }

    latest = files[0]
    df = pd.read_csv(latest)

    return {
        "available": True,
        "message": "Latest research report loaded.",
        "file": latest.name,
        "data": df
    }