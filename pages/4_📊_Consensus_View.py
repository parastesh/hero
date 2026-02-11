import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 اجماع کاربران (Consensus View)")

# محافظت
if not st.session_state.get("authenticated"):
    st.warning("لطفاً ابتدا وارد شوید")
    st.stop()

feedbacks = st.session_state.get("user_feedbacks", [])

if not feedbacks:
    st.info("هنوز نظری ثبت نشده است")
    st.stop()

df = pd.DataFrame(feedbacks)
##########33
required_columns = ["status", "trend", "confidence", "user"]

missing = [c for c in required_columns if c not in df.columns]

if missing:
    st.error(f"داده‌ها ناقص هستند. ستون‌های گم‌شده: {missing}")
    st.stop()
###########3
# --- فیلترها ---
st.sidebar.header("فیلترها")

status_filter = st.sidebar.selectbox(
    "وضعیت معامله",
    sorted(df["status"].unique())
)

trend_filter = st.sidebar.selectbox(
    "روند بازار",
    sorted(df["trend"].unique())
)

filtered_df = df[
    (df["status"] == status_filter) &
    (df["trend"] == trend_filter)
]

st.subheader(f"📌 نظرات مربوط به: {status_filter}")

# --- نمایش کارت‌ها ---
for _, row in filtered_df.iterrows():
    with st.container():
        st.markdown("---")
        st.markdown(f"👤 **User:** `{row['user']}`")
        st.markdown(f"🧠 Trend: **{row['trend']}**")
        st.markdown(f"🎯 Confidence: **{row['confidence']}%**")

# --- نمودار اجماع ---
st.subheader("📈 نمودار اجماع کاربران")

chart_df = filtered_df.copy()
chart_df["topic"] = status_filter  # محور X مفهومی

fig = px.scatter(
    chart_df,
    x="topic",
    y="confidence",
    color="user",
    symbol="user",
    size="confidence",
    hover_data=["user", "confidence"],
)

fig.update_layout(
    yaxis_title="درصد اطمینان",
    xaxis_title="وضعیت تحلیل",
    yaxis_range=[0, 100],
)

st.plotly_chart(fig, use_container_width=True)
