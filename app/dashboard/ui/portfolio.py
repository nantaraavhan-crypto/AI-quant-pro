import streamlit as st
from core.portfolio.paper_portfolio import get_paper_portfolio


def render_portfolio():
    portfolio = get_paper_portfolio()

    st.subheader("💼 Paper Portfolio")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Trades", portfolio["total_trades"])
    c2.metric("Open Trades", portfolio["open_trades"])
    c3.metric("Open Position Value", f"₹{portfolio['total_position_value']}")

    if not portfolio["open_positions"].empty:
        st.dataframe(portfolio["open_positions"], use_container_width=True)