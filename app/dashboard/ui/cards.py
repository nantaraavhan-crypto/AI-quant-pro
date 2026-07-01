import streamlit as st


def hero():
    st.markdown("""
    <div class="terminal-card">
        <div class="big-title">AI QUANT TERMINAL</div>
        <div class="subtle">Live Indian Market Intelligence • AI Scanner • Paper Trading • Research Engine</div>
        <br>
        <span class="status-pill">● SYSTEM ONLINE</span>
    </div>
    """, unsafe_allow_html=True)


def metric_card(col, label, value, small):
    with col:
        st.markdown(f"""
        <div class="terminal-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="subtle">{small}</div>
        </div>
        """, unsafe_allow_html=True)