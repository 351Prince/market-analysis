import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import os


st.set_page_config(
    page_title="Market Pattern Analysis Dashboard",
    layout="wide"
)


st.title("📊 Market Pattern Analysis Dashboard")


symbol = st.selectbox(
    "Select Symbol",
    [
        "AAPL",
        "MSFT",
        "TSLA",
        "EURUSD_X"
    ]
)


timeframe = st.selectbox(
    "Select Timeframe",
    [
        "1m",
        "5m",
        "15m",
        "1h",
        "1d"
    ]
)


result_file = f"analysis/results/{symbol}_{timeframe}_results.csv"

price_file = f"data/{symbol}_{timeframe}.csv"



# =====================
# Statistics
# =====================

if os.path.exists(result_file):

    result_df = pd.read_csv(result_file)


    st.subheader("📌 Statistical Analysis")


    st.dataframe(
        result_df,
        use_container_width=True
    )


    col1, col2, col3, col4 = st.columns(4)


    col1.metric(
        "Avg Up Probability",
        f"{result_df['Up Probability'].mean():.2f}%"
    )


    col2.metric(
        "Avg Break High",
        f"{result_df['Break High %'].mean():.2f}%"
    )


    col3.metric(
        "Avg MFE",
        f"{result_df['Average MFE %'].mean():.2f}%"
    )


    col4.metric(
        "False Breakout",
        f"{result_df['False Breakout %'].mean():.2f}%"
    )



    st.subheader("📈 Probability Chart")


    fig1 = px.line(
        result_df,
        x="Time",
        y=[
            "Up Probability",
            "Down Probability"
        ],
        markers=True
    )


    st.plotly_chart(
        fig1,
        use_container_width=True
    )



    st.subheader("🚀 Breakout Analysis")


    fig2 = px.bar(
        result_df,
        x="Time",
        y=[
            "Break High %",
            "Break Low %",
            "Break Both %",
            "False Breakout %"
        ],
        barmode="group"
    )


    st.plotly_chart(
        fig2,
        use_container_width=True
    )



# =====================
# Candlestick
# =====================


if os.path.exists(price_file):

    price_df = pd.read_csv(price_file)


    st.subheader("🕯 Candlestick Chart")



    if "Datetime" in price_df.columns:

        price_df["Datetime"] = pd.to_datetime(
            price_df["Datetime"],
            utc=True
        )

        price_df["Datetime"] = (
            price_df["Datetime"]
            .dt.tz_localize(None)
        )

        x_axis = price_df["Datetime"]


    else:

        price_df["Date"] = pd.to_datetime(
            price_df["Date"]
        )

        x_axis = price_df["Date"]



    price_df["Open"] = pd.to_numeric(
        price_df["Open"]
    )

    price_df["High"] = pd.to_numeric(
        price_df["High"]
    )

    price_df["Low"] = pd.to_numeric(
        price_df["Low"]
    )

    price_df["Close"] = pd.to_numeric(
        price_df["Close"]
    )



    fig3 = go.Figure()


    fig3.add_trace(

        go.Candlestick(

            x=x_axis,

            open=price_df["Open"],

            high=price_df["High"],

            low=price_df["Low"],

            close=price_df["Close"]

        )

    )


    fig3.update_layout(

        height=600,

        xaxis_rangeslider_visible=False

    )


    st.plotly_chart(
        fig3,
        use_container_width=True
    )


else:

    st.error(
        "Price data not available"
    )
