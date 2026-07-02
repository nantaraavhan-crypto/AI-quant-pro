import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
import pandas as pd

from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme
from core.execution.paper_journal import load_trades

st.set_page_config(page_title="Portfolio", page_icon="💼", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("💼 Portfolio Dashboard")

df = load_trades()

if df is None or df.empty:
    st.warning("No trades found. Run scanner and create paper trades.")
    st.stop()

st.subheader("📊 Open Positions")

open_df = df[df.get("Status", "OPEN") == "OPEN"] if "Status" in df.columns else df

col1, col2, col3 = st.columns(3)

col1.metric("Open Trades", len(open_df))
col2.metric("Total Trades", len(df))
col3.metric("Active Symbols", df["Symbol"].nunique() if "Symbol" in df.columns else 0)

st.dataframe(df, use_container_width=True, height=500)

st.subheader("📈 Portfolio Summary")

if "PnL" in df.columns:
    st.bar_chart(df.groupby("Symbol")["PnL"].sum())
else:
    st.info("PnL data not available yet (will be added in next upgrade).")