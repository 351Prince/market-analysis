# Market Pattern Analysis Dashboard


## Overview

This project analyzes historical OHLC (Open, High, Low, Close)
market data to discover repeatable price movement patterns
across different symbols and timeframes.

The objective is to calculate statistical behavior of price
movement and visualize insights through an interactive dashboard.


## Setup

Create virtual environment:

python -m venv venv


Activate environment:

source venv/bin/activate


Install dependencies:

pip install -r requirements.txt


## Run Project

Start dashboard:

streamlit run app.py


## Data Source

Historical market data is collected and processed in OHLC format.

Supported instruments:

- Apple (AAPL)
- Microsoft (MSFT)
- Tesla (TSLA)
- EURUSD


Supported timeframes:

- 1 Minute
- 5 Minute
- 15 Minute
- 1 Hour
- 1 Day


## Analysis Performed


### Price Direction Probability

- Probability of upward movement
- Probability of downward movement


### Range Analysis

- Average price range
- Median range
- Candle body size


### Breakout Analysis

- High breakout probability
- Low breakout probability
- Both side breakout probability
- False breakout frequency


### Forward Movement Analysis

- Average forward return
- Median forward return


### Risk Analysis

- Maximum Favorable Excursion (MFE)
- Maximum Adverse Excursion (MAE)


### Market Behaviour Analysis

- Time based recurring patterns
- Price expansion after selected ranges
- Volatility behaviour


## Methodology

1. Historical OHLC data is loaded.

2. Data is grouped into recurring time windows.

3. Each time window is analyzed across historical samples.

4. Statistical metrics are calculated.

5. Results are stored as CSV files.

6. Dashboard visualizes market behaviour patterns.


## Dashboard Features

- Symbol selection
- Timeframe selection
- OHLC candlestick visualization
- Statistical summary
- Probability charts
- Breakout analysis
- False breakout analysis


## Project Structure


market-analysis/

├── analysis/
│   ├── analyzer.py
│   ├── metrics.py
│   ├── statistics.py
│   ├── preprocess.py
│   └── windows.py

├── data/
│   └── OHLC CSV files

├── analysis/results/
│   └── Generated statistical results

├── app.py
│   └── Streamlit Dashboard

├── fetch_data.py
│   └── Data downloader

├── run_all_analysis.py
│   └── Analysis runner

├── reports/
│   └── report.md

├── requirements.txt

└── README.md


## Limitations

- Historical data does not guarantee future results.
- Transaction costs and slippage are not included.
- Only price based analysis is performed.
- Market news and fundamental factors are ignored.


## Future Improvements

- Real-time MetaTrader 5 integration
- Machine learning based prediction models
- Additional technical indicators
- More financial instruments
- Automated trading alerts


## Conclusion

This project demonstrates how statistical analysis of
historical OHLC data can identify recurring market behaviours.

The interactive dashboard provides a way to explore price
patterns across multiple symbols and timeframes.
