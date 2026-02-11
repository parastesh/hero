# import yfinance as yf

# def get_gold_data(period="30d", interval="1h"):
#     return yf.download("XAUUSD=X", period=period, interval=interval)


###################3

import streamlit as st
import requests
import pandas as pd

from data.request_counter import increase_counter,init_counter
#from datetime import datetime, timedelta

# =========================
# تنظیم API Key خودت اینجا
# =========================
API_KEY = "8bc9b21abc8540e29e62b18ca079e886"  # ← جایگزین کن با کلید واقعی


init_counter()  # مقداردهی اولیه شمارنده
# =========================
# کش حرفه‌ای Streamlit
# =========================
@st.cache_data(ttl=300)  # ۵ دقیقه TTL، بعد از آن دیتا مجدد گرفته می‌شود
def get_gold_data(interval="15min", outputsize="30"):

    # افزایش شمارنده هر بار که API واقعی فراخوانی می‌شود
    increase_counter()
    """
    دریافت داده‌های XAU/USD از Twelve Data
    interval: تایم‌فریم کندل (1min, 5min, 15min, 1h, 1day)
    outputsize: تعداد کندل‌ها
    """
    url = f"https://api.twelvedata.com/time_series"
    params = {
        "symbol": "XAU/USD",
        "interval": interval,
        "apikey": API_KEY,
        "format": "JSON",
        "outputsize": outputsize
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        # بررسی خطا
        if "values" not in data:
            raise ValueError(f"خطا در دریافت دیتا: {data}")

        df = pd.DataFrame(data["values"])
        df["datetime"] = pd.to_datetime(df["datetime"])
        df.set_index("datetime", inplace=True)
        df = df[["open", "high", "low", "close"]].astype(float)
        df.sort_index(inplace=True)

        return df

    except Exception as e:
        st.error(f"خطا در دریافت دیتا: {e}")
        return pd.DataFrame()  # اگر خطا باشد دیتا خالی برمی‌گرداند
