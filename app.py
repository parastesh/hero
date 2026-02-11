import streamlit as st
from auth.session import init_session
from auth.login import login_form

st.set_page_config(page_title="Gold Streamlit App", layout="wide")

init_session()

if not st.session_state.logged_in:
    #login_form()
    st.stop()

st.sidebar.success(f"خوش آمدی {st.session_state.username}")

if st.sidebar.button("خروج"):
    st.session_state.logged_in = False
    st.session_state.username = None
    st.rerun()

st.title("Gold Trading Dashboard For Hero Traders 🦸‍♂️")
st.write("از منوی سمت چپ وارد صفحات شوید")
#########33

#import streamlit as st
# from data.gold_price import get_gold_data
# from charts.candlestick import gold_candlestick
# from streamlit_autorefresh import st_autorefresh

# st.title("چارت کندلی طلا (XAU/USD)")

# # هر ۶۰ ثانیه رفرش
# st_autorefresh(interval=60*1000, key="gold_refresh")

# df = get_gold_data(interval="15min", outputsize="50")
# if not df.empty:
#     fig = gold_candlestick(df)
#     st.plotly_chart(fig, use_container_width=True)
# else:
#     st.warning("دیتا در حال حاضر قابل دریافت نیست!")
