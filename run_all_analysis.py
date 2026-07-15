from analysis.analyzer import analyze
import pandas as pd
import os


symbols = [
    "AAPL",
    "MSFT",
    "TSLA",
    "EURUSD_X"
]


timeframes = [
    "1m",
    "5m",
    "15m",
    "1h",
    "1d"
]


os.makedirs(
    "analysis/results",
    exist_ok=True
)


for symbol in symbols:

    for timeframe in timeframes:

        file = f"data/{symbol}_{timeframe}.csv"

        if os.path.exists(file):

            print(
                f"Running {symbol} {timeframe}"
            )

            results = analyze(
                symbol,
                timeframe
            )

            df = pd.DataFrame(results)

            df.to_csv(
                f"analysis/results/{symbol}_{timeframe}_results.csv",
                index=False
            )


print("All analysis completed")
