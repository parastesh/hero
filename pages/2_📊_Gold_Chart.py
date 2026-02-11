import streamlit as st
#from streamlit_autorefresh import st_autorefresh

from data.gold_price import get_gold_data
from charts.candlestick import gold_candlestick

from data.request_counter import get_counter, init_counter


st.title("چارت کندلی طلا (XAU/USD)")

# # هر 60 ثانیه رفرش
# st_autorefresh(interval=60 * 1000, key="gold_refresh")

# # گرفتن دیتا از Twelve Data (کد جدید)
# df = get_gold_data(interval="15min", outputsize="50")

###############################3
# مقداردهی اولیه شمارنده
init_counter()

# دکمه Refresh در Sidebar
if st.sidebar.button("بروزرسانی دیتا"):
    st.session_state.refresh = True
else:
    # اگر state موجود نباشد، مقدار False بده
    if "refresh" not in st.session_state:
        st.session_state.refresh = False

# اگر refresh True باشد یا هنوز دیتایی نداریم، دیتا را دریافت کن
if st.session_state.refresh or "df" not in st.session_state:
    st.session_state.df = get_gold_data(interval="15min", outputsize="50")
    st.session_state.refresh = False  # بعد از دریافت دیتا، مقدار را ریست کن

df = st.session_state.df
##############################
if not df.empty:
    fig = gold_candlestick(df)
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("دیتا در حال حاضر قابل دریافت نیست!")

    # نمایش تعداد درخواست‌های API
st.info(f"تعداد درخواست‌های API: {get_counter()}")