import streamlit as st
from core.execution.paper_journal import load_trades


def render_journal():
    st.subheader("📒 Paper Trading Journal")

    journal_df = load_trades()

    if journal_df.empty:
        st.info("No paper trades yet. Run a scan, then click Create Paper Trade.")
    else:
        st.dataframe(journal_df, use_container_width=True)