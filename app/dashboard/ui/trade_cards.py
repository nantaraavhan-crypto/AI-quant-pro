import streamlit as st


def safe(row, key, default="N/A"):
    try:
        value = row.get(key, default)
        if value is None:
            return default
        return value
    except Exception:
        return default


def render_trade_cards(df, top_n=5):
    st.subheader("🏆 Top Trade Intelligence Cards")

    top_df = df.head(top_n)

    for _, row in top_df.iterrows():
        action = str(safe(row, "Action"))

        if "STRONG" in action:
            st.success(f"🟢 {safe(row, 'Symbol')} — {action}")
        elif "BUY" in action:
            st.success(f"🟢 {safe(row, 'Symbol')} — {action}")
        elif "HOLD" in action or "WAIT" in action:
            st.warning(f"🟡 {safe(row, 'Symbol')} — {action}")
        else:
            st.error(f"🔴 {safe(row, 'Symbol')} — {action}")

        st.caption(f"Trade Quality: {safe(row, 'Trade Quality')}")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric("Price", f"₹{safe(row, 'Price')}")
            st.metric("Entry", f"₹{safe(row, 'Entry Low')} - ₹{safe(row, 'Entry High')}")
            st.metric("Quantity", safe(row, "Suggested Quantity"))

        with c2:
            st.metric("Master Score", safe(row, "Master Score"))
            st.metric("Stop Loss", f"₹{safe(row, 'Stop Loss')}")
            st.metric("Capital Required", f"₹{safe(row, 'Capital Required')}")

        with c3:
            st.metric("ML Probability", f"{safe(row, 'ML Probability %')}%")
            st.metric("Target 1", f"₹{safe(row, 'Target 1')}")
            st.metric("Max Risk", f"₹{safe(row, 'Max Risk ₹')}")

        with c4:
            st.metric("Risk/Reward", safe(row, "Risk/Reward"))
            st.metric("Target 2", f"₹{safe(row, 'Target 2')}")
            st.metric("Trend", safe(row, "Trend"))

        st.markdown("**Why AI likes/dislikes this:**")
        st.write(safe(row, "Reasons"))

        st.markdown("**Fundamental:**")
        st.write(safe(row, "Fundamental Reasons"))

        st.markdown("**Volume:**")
        st.write(safe(row, "Volume Reasons"))

        st.divider()