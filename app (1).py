# ==========================================
# 👨‍💻 Ahmed Ismail - Backend Developer
# ==========================================

import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px

# Application Title
st.title("📈 Stock Market Analysis System")

# User Input
symbol = st.text_input("Enter Stock Symbol (e.g., AAPL):")

# Select Time Period
period = st.selectbox(
    "Select Period",
    ["7d", "1mo", "3mo", "6mo", "1y"]
)

# Check Input
if symbol:
    try:
        # Fetch Stock Data
        stock = yf.Ticker(symbol)
        data = stock.history(period=period)

        # Handle Invalid Symbols
        if data.empty:
            st.error("Invalid stock symbol ❌")

        else:

            # ==========================================
            # 📊 Mohamed Abdelstar - Data Processing
            # ==========================================

            # Select Important Columns
            data = data[['Open', 'High', 'Low', 'Close', 'Volume']]

            # Moving Average
            data['Moving Average'] = (
                data['Close'].rolling(window=5).mean()
            )

            # Daily Change
            data['Daily Change'] = (
                data['Close'].pct_change()
            )

            # Current Price
            current_price = data['Close'].iloc[-1]

            # ==========================================
            # 🎨 Nouran Ali - UI / Testing / Documentation
            # ==========================================

            st.success("Data Loaded Successfully ✅")

            # Company Information
            info = stock.info

            st.subheader("📌 Stock Information")

            st.write(
                "Company Name:",
                info.get('longName', 'N/A')
            )

            st.write(
                "Sector:",
                info.get('sector', 'N/A')
            )

            st.write(
                "Current Price:",
                current_price
            )

            st.divider()

            # ==========================================
            # 📈 Nadine Yasser - Visualization
            # ==========================================

            st.subheader("📊 Stock Price Chart")

            fig = px.line(
                data,
                y=['Close', 'Moving Average'],
                title="Stock Price & Moving Average"
            )

            st.plotly_chart(fig)

            # ==========================================
            # 🎨 Nouran Ali - Data Table Display
            # ==========================================

            st.subheader("📋 Recent Stock Data")

            st.dataframe(data.tail())

    except:
        st.error("Error fetching stock data ❌")