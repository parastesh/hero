import streamlit as st
from datetime import datetime

st.title("ثبت نظرات کاربران")

#######
if not st.session_state.get("authenticated"):
    st.warning("لطفاً ابتدا وارد شوید")
    st.stop()

########3
# مقداردهی اولیه لیست نظرات در session_state
if "user_feedbacks" not in st.session_state:
    st.session_state.user_feedbacks = []

st.header("فرم ثبت نظر")

with st.form(key="feedback_form"):

    status = st.radio(
    "وضعیت فعلی شما نسبت به معامله",
    [
        "Waiting For Enter",
        "Watching For Confirmation",
        "Just Entered Position",
        "In Trade",
        "No Trade"
    ]
)


    st.subheader("Upper TF Zone")
    upper_zone_type = st.selectbox(
        "نوع Zone",
        ["OrderBlock", "Unused Shadow Hunt", "Other"]
    )
    upper_zone_price = st.text_input("محدوده قیمت (دو عدد با فاصله)", value="")

    st.subheader("Lower TF Zone")
    lower_zone_type = st.selectbox(
        "نوع Zone",
        ["OrderBlock", "Unused Shadow Hunt", "Other"],
        key="lower_zone_type"
    )
    lower_zone_price = st.text_input("محدوده قیمت (دو عدد با فاصله)", value="", key="lower_zone_price")

    trend = st.radio(
        "در حال حاضر بازار",
        ["UpTrending", "DownTrending"]
    )

    delayed_orders = st.checkbox("In Trend Delayed Orders")
    price_hit_zone = st.checkbox("Price Just hit the Zone")

    st.subheader("Waiting For Confirmations")
    waiting_confirmations = st.multiselect(
        "انتخاب موارد مورد انتظار",
        [
            "Type1", "Type2", "Type3", "Type4",
            "Type5", "Type6", "Type7", "Type8"
        ]
    )

    single_candle = st.checkbox("Waiting for single candle")
    watchful = st.checkbox("Watchful for enter the position")
    just_entered = st.checkbox("Just Entered the position (order specification)")
    confidence = st.slider(
    "میزان اطمینان شما به این تحلیل (%)",
    min_value=20,
    max_value=90,
    step=5
    )


    submitted = st.form_submit_button("وارد کردن نظر شما")

if submitted:
    feedback = {
        "user": st.session_state.username,  # ⭐ بسیار مهم
        "status": status,            # ⭐ بسیار مهم
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "upper_zone_type": upper_zone_type,
        "upper_zone_price": upper_zone_price,
        "lower_zone_type": lower_zone_type,
        "lower_zone_price": lower_zone_price,
        "trend": trend,
        "delayed_orders": delayed_orders,
        "price_hit_zone": price_hit_zone,
        "waiting_confirmations": waiting_confirmations,
        "single_candle": single_candle,
        "watchful": watchful,
        "just_entered": just_entered,
        "confidence": confidence

    }

    st.session_state.user_feedbacks.append(feedback)
    st.success("نظر شما با موفقیت ثبت شد ✅")

# نمایش نظرات ثبت شده به صورت کارت
st.header("نظرات کاربران")
for fb in reversed(st.session_state.user_feedbacks):
    with st.container():
        st.markdown("---")
        st.markdown(f"👤 **User:** `{fb['user']}`")
        st.markdown(f"**زمان ثبت:** {fb['time']}")
        st.markdown(f"**Upper TF Zone:** {fb['upper_zone_type']} | {fb['upper_zone_price']}")
        st.markdown(f"**Lower TF Zone:** {fb['lower_zone_type']} | {fb['lower_zone_price']}")
        st.markdown(f"**Trend:** {fb['trend']}")
        st.markdown(f"**In Trend Delayed Orders:** {fb['delayed_orders']}")
        st.markdown(f"**Price Just hit the Zone:** {fb['price_hit_zone']}")
        st.markdown(f"**Waiting for Confirmations:** {', '.join(fb['waiting_confirmations']) if fb['waiting_confirmations'] else '-'}")
        st.markdown(f"**Waiting for single candle:** {fb['single_candle']}")
        st.markdown(f"**Watchful for enter the position:** {fb['watchful']}")
        st.markdown(f"**Just Entered the position:** {fb['just_entered']}")
