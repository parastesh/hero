import streamlit as st
from auth.users import USERS, hash_password

st.title("ورود کاربران")

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
    st.session_state.username = None

if st.session_state.authenticated:
    st.success(f"خوش آمدی {st.session_state.username} ✅")
    st.info("از منوی سمت چپ وارد صفحات دیگر شو")
    st.stop()

username = st.text_input("نام کاربری")
password = st.text_input("رمز عبور", type="password")

if st.button("ورود"):
    if username in USERS and USERS[username] == hash_password(password):
        st.session_state.authenticated = True
        st.session_state.username = username
        st.success("ورود موفق بود")
        st.rerun()
    else:
        st.error("نام کاربری یا رمز عبور اشتباه است ❌")
