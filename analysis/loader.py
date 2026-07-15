import pandas as pd
import os


def load_data(symbol, timeframe):

    if symbol == "EURUSD":
        symbol = "EURUSD=X"

    file = f"data/{symbol}_{timeframe}.csv"

    if not os.path.exists(file):
        raise FileNotFoundError(f"File not found: {file}")

    df = pd.read_csv(file)

    if "Datetime" in df.columns:
        df["Datetime"] = pd.to_datetime(
            df["Datetime"],
            utc=True
        )

    elif "Date" in df.columns:
        df["Datetime"] = pd.to_datetime(
            df["Date"],
            utc=True
        )

    return df
