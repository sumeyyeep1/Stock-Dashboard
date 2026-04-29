import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Stock Price Dashboard", layout="centered")

st.title("📈 Stock Price Dashboard")

st.sidebar.header("Settings")

stocks = {
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Nvidia": "NVDA",
    "Tesla": "TSLA",
    "Amazon": "AMZN",
    "Google": "GOOGL",
    "THY": "THYAO.IS",
    "Aselsan": "ASELS.IS",
    "Bitcoin": "BTC-USD"
}

selected_stock = st.sidebar.selectbox("Choose Stock", list(stocks.keys()))
stock = stocks[selected_stock]

period = st.sidebar.selectbox("Select Period", ["1mo", "3mo", "6mo", "1y", "5y"])

ticker = yf.Ticker(stock)
df = ticker.history(period=period)

if df.empty:
    st.error("No data found. Please choose another stock or period.")
else:
    df["MA_7"] = df["Close"].rolling(window=7).mean()
    df["MA_30"] = df["Close"].rolling(window=30).mean()
    df["Daily_Return"] = df["Close"] - df["Open"]

    current_price = round(df["Close"].iloc[-1], 2)
    avg_return = round(df["Daily_Return"].mean(), 2)
    best_day = str(df["Daily_Return"].idxmax().date())
    worst_day = str(df["Daily_Return"].idxmin().date())

    st.subheader(f"{selected_stock} Summary")

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    with col1:
        st.metric("Current Price", current_price)

    with col2:
        st.metric("Avg Daily Return", avg_return)

    with col3:
        st.metric("Best Day", best_day)

    with col4:
        st.metric("Worst Day", worst_day)

    st.subheader("Recent Stock Data")
    st.dataframe(df.tail(5), use_container_width=True)

    st.subheader("Price Trend and Moving Averages")

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.plot(df.index, df["Close"], label="Close Price", linewidth=1.5)
    ax.plot(df.index, df["MA_7"], label="7 Day MA", linewidth=1.3)
    ax.plot(df.index, df["MA_30"], label="30 Day MA", linewidth=1.3)

    ax.set_title(f"{stock} Price Trend", fontsize=12)
    ax.set_xlabel("Date", fontsize=9)
    ax.set_ylabel("Price", fontsize=9)
    ax.legend(fontsize=8)
    ax.grid(True)

    plt.xticks(rotation=25, fontsize=8)
    plt.yticks(fontsize=8)
    plt.tight_layout()

    st.pyplot(fig, use_container_width=False)