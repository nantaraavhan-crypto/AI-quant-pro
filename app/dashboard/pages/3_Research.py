import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
import plotly.express as px

from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme
from core.research_engine.v2.research_summary import get_latest_research_summary

st.set_page_config(page_title="Research", page_icon="🧠", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("🧠 Research Engine 2.0")

summary = get_latest_research_summary()

if not summary["available"]:
    st.warning(summary["message"])
    st.code("python -m core.research_engine.run_experiment")
    st.stop()

st.success(f"Loaded: {summary['file']}")

df = summary["data"]
st.dataframe(df, use_container_width=True)

if "Feature" in df.columns and "Importance" in df.columns:
    fig = px.bar(df.head(25), x="Importance", y="Feature", orientation="h")
    fig.update_layout(height=650)
    st.plotly_chart(fig, use_container_width=True)

elif "model" in df.columns:
    st.subheader("Model Comparison")
    st.dataframe(df, use_container_width=True)

    if "roc_auc" in df.columns:
        fig = px.bar(df, x="model", y="roc_auc", color="roc_auc")
        st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Research file loaded. No chartable research columns detected.")