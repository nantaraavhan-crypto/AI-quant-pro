import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
import pandas as pd
import plotly.express as px

from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme
from core.data.historical_data import get_historical_data


st.set_page_config(page_title="Markets", page_icon="📈", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("📈 Live Market Dashboard")
st.warning("Data source: Yahoo/yfinance. It may be delayed. Use for research/demo only.")

INDEX_SYMBOLS = {
    "NIFTY 50": "^NSEI",
    "BANK NIFTY": "^NSEBANK",
    "SENSEX": "^BSESN",
    "INDIA VIX": "^INDIAVIX",
    "S&P 500": "^GSPC",
    "NASDAQ": "^IXIC",
}

def get_index_snapshot(name, symbol):
    df = get_historical_data(symbol, period="5d", interval="1d")

    if df.empty or len(df) < 2:
        return {
            "Name": name,
            "Symbol": symbol,
            "Price": 0,
            "Change %": 0,
            "Trend": "Unavailable"
        }

    latest = float(df["Close"].iloc[-1])
    prev = float(df["Close"].iloc[-2])
    change = ((latest - prev) / prev) * 100

    trend = "Bullish" if change > 0 else "Bearish"

    return {
        "Name": name,
        "Symbol": symbol,
        "Price": round(latest, 2),
        "Change %": round(change, 2),
        "Trend": trend
    }


snapshots = [get_index_snapshot(name, symbol) for name, symbol in INDEX_SYMBOLS.items()]
market_df = pd.DataFrame(snapshots)

st.subheader("🌍 Market Overview")

cols = st.columns(3)

for i, row in market_df.iterrows():
    with cols[i % 3]:
        if row["Change %"] >= 0:
            st.success(f"{row['Name']} | ₹{row['Price']} | +{row['Change %']}%")
        else:
            st.error(f"{row['Name']} | ₹{row['Price']} | {row['Change %']}%")

st.write("")

st.subheader("📊 Index Performance")

fig = px.bar(
    market_df,
    x="Name",
    y="Change %",
    color="Change %",
    text="Change %",
    color_continuous_scale=["#ef4444", "#f59e0b", "#22c55e"],
)

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(15,23,42,0.75)",
    font_color="white",
    height=450
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("📋 Market Table")
st.dataframe(market_df, use_container_width=True)

st.subheader("🧠 Market Mood")

nifty = market_df[market_df["Name"] == "NIFTY 50"]["Change %"].iloc[0]
banknifty = market_df[market_df["Name"] == "BANK NIFTY"]["Change %"].iloc[0]
vix = market_df[market_df["Name"] == "INDIA VIX"]["Change %"].iloc[0]

score = 50

if nifty > 0:
    score += 20
else:
    score -= 20

if banknifty > 0:
    score += 15
else:
    score -= 15

if vix < 0:
    score += 15
else:
    score -= 15

if score >= 70:
    st.success(f"🟢 Risk ON Market | Mood Score: {score}")
elif score >= 45:
    st.warning(f"🟡 Neutral Market | Mood Score: {score}")
else:
    st.error(f"🔴 Risk OFF Market | Mood Score: {score}")