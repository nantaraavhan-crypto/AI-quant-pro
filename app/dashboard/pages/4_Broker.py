import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st

from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme

from core.broker.broker_manager import available_brokers, get_broker


st.set_page_config(page_title="Broker", page_icon="🔌", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("🔌 Broker Manager")

st.warning(
    "Live broker execution should only be enabled after credentials, symbol format, "
    "order payload, and compliance requirements are fully verified."
)

broker_name = st.selectbox(
    "Select Broker",
    available_brokers()
)

broker = get_broker(broker_name)
status = broker.get_status()

c1, c2, c3 = st.columns(3)

c1.metric("Broker", status.get("broker"))
c2.metric("Connected", "Yes" if status.get("connected") else "No")
c3.metric("Mode", status.get("mode"))

st.info(status.get("message"))

st.subheader("🧾 Test Order Preview")

symbol = st.text_input("Symbol / Instrument Token", value="RELIANCE.NS")
quantity = st.number_input("Quantity", min_value=1, value=1)
price = st.number_input("Reference Price", min_value=0.0, value=1000.0)

order = {
    "symbol": symbol,
    "action": "BUY",
    "quantity": quantity,
    "entry_price": price,
    "mode": "MANUAL_CONFIRM_REQUIRED"
}

st.json(order)

confirm = st.checkbox("I understand and confirm this test order.")

if st.button("Send Test Order", use_container_width=True):
    if not confirm:
        st.error("Please confirm before sending.")
    else:
        result = broker.place_order(order)
        st.write(result)

st.divider()

st.subheader("Supported Broker Architecture")

st.code("""
AI Signal
↓
Trade Plan
↓
Order Preview
↓
Manual Confirmation
↓
Broker Manager
↓
Selected Broker Adapter
""")