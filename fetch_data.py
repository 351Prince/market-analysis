import os
import yfinance as yf

os.makedirs("data", exist_ok=True)


symbols = {
    "AAPL": "AAPL",
    "MSFT": "MSFT",
    "TSLA": "TSLA",
    "EURUSD_X": "EURUSD=X"
}


timeframes = {
    "1m": "7d",
    "5m": "60d",
    "15m": "60d",
    "1h": "730d",
    "1d": "10y",
}


for name, symbol in symbols.items():

    for interval, period in timeframes.items():

        print(f"Downloading {name} {interval}")


        df = yf.download(
            symbol,
            interval=interval,
            period=period,
            auto_adjust=False,
            progress=False
        )


        if df.empty:
            print(f"No data found for {name} {interval}")
            continue


        # Flatten columns if required
        if getattr(df.columns, "nlevels", 1) > 1:
            df.columns = df.columns.get_level_values(0)


        # Remove unnecessary column
        if "Adj Close" in df.columns:
            df = df.drop(columns=["Adj Close"])


        df.reset_index(inplace=True)


        filename = f"data/{name}_{interval}.csv"


        df.to_csv(
            filename,
            index=False
        )


        print(f"Saved {filename}")


print("Data download completed")
