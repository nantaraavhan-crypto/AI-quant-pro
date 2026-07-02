import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def require_login():
    password = os.getenv("APP_PASSWORD", "admin123")

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in:
        return True

    st.title("🔐 AI Quant Pro Login")
    st.caption("Enter access password to open terminal.")

    entered = st.text_input("Password", type="password")

    if st.button("Login"):
        if entered == password:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Wrong password")

    return False