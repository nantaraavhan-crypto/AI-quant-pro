import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme
from core.institutional.flow_engine import get_institutional_flow_summary, mock_flow_table

st.set_page_config(page_title="Institutional Flow", page_icon="🏦", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("🏦 Institutional Flow Engine")

summary = get_institutional_flow_summary()

c1, c2, c3, c4 = st.columns(4)
c1.metric("FII", summary["FII Flow"])
c2.metric("DII", summary["DII Flow"])
c3.metric("Delivery", summary["Delivery Data"])
c4.metric("Bulk Deals", summary["Bulk Deals"])

st.warning(summary["Status"])
st.dataframe(mock_flow_table(), use_container_width=True)