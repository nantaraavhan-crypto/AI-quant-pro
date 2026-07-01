import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
import pandas as pd
import plotly.express as px

from core.research.multi_stock_runner import run_multi_stock_test
from core.portfolio.ranking import rank_stocks

st.set_page_config(page_title="AI Quant V2", layout="wide")

st.title("AI Quant Research Platform V2")

default_symbols = [
    "RELIANCE.NS",
    "TCS.NS",
    "INFY.NS",
    "HDFCBANK.NS",
    "ICICIBANK.NS",
    "SBIN.NS",
    "AXISBANK.NS",
    "LT.NS",
    "ITC.NS",
    "BAJFINANCE.NS"
]

symbols_text = st.sidebar.text_area("Symbols", "\n".join(default_symbols))
capital = st.sidebar.number_input("Capital per stock", value=100000)

symbols = [s.strip() for s in symbols_text.split("\n") if s.strip()]

if st.button("Run Research Test"):
    with st.spinner("Running multi-stock research..."):
        results = run_multi_stock_test(symbols, capital)
        ranked = rank_stocks(results)

    df = pd.DataFrame(ranked)

    st.subheader("Ranked Opportunities")
    st.dataframe(df, use_container_width=True)

    trade_df = df[df["Decision"] == "TRADE"]
    skip_df = df[df["Decision"] == "SKIP"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Stocks", len(df))
    col2.metric("Trade Candidates", len(trade_df))
    col3.metric("Skipped", len(skip_df))

    st.subheader("Scores")
    fig = px.bar(
        df,
        x="Symbol",
        y="Score",
        color="Decision",
        text="Score",
        title="Stock Ranking Score"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Return Comparison")
    fig2 = px.bar(
        df,
        x="Symbol",
        y="Return %",
        color="Decision",
        text="Return %",
        title="Return % by Stock"
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Profit Factor Comparison")
    fig3 = px.bar(
        df,
        x="Symbol",
        y="Profit Factor",
        color="Decision",
        text="Profit Factor",
        title="Profit Factor by Stock"
    )
    st.plotly_chart(fig3, use_container_width=True)