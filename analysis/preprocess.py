import pandas as pd


def preprocess(df):

    df = df.copy()


    df["Datetime"] = pd.to_datetime(
        df["Datetime"],
        utc=True
    )


    df["Date"] = df["Datetime"].dt.date

    df["Time"] = df["Datetime"].dt.strftime("%H:%M")


    df["Range"] = df["High"] - df["Low"]

    df["Body"] = df["Close"] - df["Open"]


    df["Direction"] = df["Body"].apply(
        lambda x: "UP" if x > 0 else "DOWN"
    )


    # Previous candle levels

    df["Previous_High"] = df["High"].shift(1)

    df["Previous_Low"] = df["Low"].shift(1)


    df["BreakHigh"] = (
        df["High"] > df["Previous_High"]
    )


    df["BreakLow"] = (
        df["Low"] < df["Previous_Low"]
    )


    # Forward return (next candle movement)

    df["ForwardReturn"] = (
        (df["Close"].shift(-1) - df["Close"])
        /
        df["Close"]
    ) * 100


    # MFE / MAE

    df["MFE"] = (
        (df["High"].shift(-1) - df["Close"])
        /
        df["Close"]
    ) * 100


    df["MAE"] = (
        (df["Low"].shift(-1) - df["Close"])
        /
        df["Close"]
    ) * 100


    return df
