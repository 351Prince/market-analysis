from analysis.analyzer import analyze
import pandas as pd


results = analyze("AAPL", "5m")


# dataframe banana
df = pd.DataFrame(results)


print(df.head())


# CSV save
df.to_csv(
    "analysis/AAPL_5m_results.csv",
    index=False
)


print("CSV saved successfully")
