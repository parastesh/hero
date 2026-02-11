import streamlit as st

def login_form():
    st.subheader("ورود به سیستم")

    username = st.text_input("نام کاربری")
    password = st.text_input("رمز عبور", type="password")

    if st.button("ورود"):
        # لاگین ساده (بعداً می‌تونی DB وصل کنی)
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success("ورود موفق ✅")
            st.rerun()
        else:
            st.error("نام کاربری یا رمز عبور اشتباه است")
