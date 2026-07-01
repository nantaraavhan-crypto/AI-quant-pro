import streamlit as st


def apply_theme():
    st.markdown("""
    <style>
    .stApp {
        background: radial-gradient(circle at top left, #0f172a 0%, #020617 40%, #000000 100%);
        color: #e5e7eb;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #020617, #08111f);
        border-right: 1px solid rgba(59,130,246,0.35);
    }
    .block-container { padding-top: 1rem; }
    .terminal-card {
        background: linear-gradient(135deg, rgba(15,23,42,0.96), rgba(30,41,59,0.76));
        border: 1px solid rgba(96,165,250,0.28);
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0 0 30px rgba(37,99,235,0.14);
    }
    .big-title {
        font-size: 42px;
        font-weight: 950;
        background: linear-gradient(90deg, #38bdf8, #8b5cf6, #22c55e);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .subtle { color: #94a3b8; font-size: 14px; }
    .metric-value { font-size: 30px; font-weight: 900; color: #22c55e; }
    .metric-label { color: #94a3b8; font-size: 13px; font-weight: 600; }
    .status-pill {
        display: inline-block;
        padding: 7px 14px;
        border-radius: 999px;
        background: rgba(34,197,94,0.15);
        color: #22c55e;
        border: 1px solid rgba(34,197,94,0.4);
        font-weight: 800;
    }
    </style>
    """, unsafe_allow_html=True)