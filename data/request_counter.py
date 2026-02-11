import streamlit as st

def init_counter():
    if "api_requests" not in st.session_state:
        st.session_state.api_requests = 0

def increase_counter():
    st.session_state.api_requests += 1

def get_counter():
    return st.session_state.api_requests
