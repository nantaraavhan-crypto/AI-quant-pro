import streamlit as st
import plotly.express as px


def render_heatmap(df):
    st.subheader("🗺️ Market Heatmap")

    heatmap_df = df.head(20).copy()
    heatmap_df["Label"] = (
        heatmap_df["Symbol"]
        + "<br>Score "
        + heatmap_df["AI Score"].astype(str)
    )

    fig = px.treemap(
        heatmap_df,
        path=["Label"],
        values="AI Score",
        color="AI Score",
        color_continuous_scale=["#7f1d1d", "#f59e0b", "#22c55e"]
    )

    fig.update_layout(
        height=420,
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    st.plotly_chart(fig, use_container_width=True)