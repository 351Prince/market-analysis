# Market Pattern Analysis Report


## 1. Project Objective

The objective of this project is to analyze historical OHLC
(Open, High, Low, Close) market data and identify repeatable
price movement patterns across different timeframes.

The analysis focuses on understanding how price behaves after
specific time windows and measuring probabilities of future
movements.


## 2. Data Analysis Approach

Historical OHLC datasets were analyzed for multiple symbols:

- AAPL
- MSFT
- TSLA
- EURUSD_X


Multiple chart timeframes were evaluated:

- 1 Minute
- 5 Minute
- 15 Minute
- 1 Hour
- 1 Day


For each recurring time window, statistical calculations were
performed.


## 3. Statistical Metrics Calculated


### Price Direction

Calculated:

- Probability of upward movement
- Probability of downward movement


### Range Behaviour

Measured:

- Average candle range
- Median candle range
- Candle body size


### Breakout Behaviour

Analyzed:

- Probability of breaking previous high
- Probability of breaking previous low
- Probability of breaking both sides


### Forward Performance

Calculated:

- Average forward return
- Median forward return


### Risk Analysis

Measured:

- Maximum Favorable Excursion (MFE)
- Maximum Adverse Excursion (MAE)



## 4. Key Observations


The analysis showed that market behaviour changes
depending on symbol and timeframe.

Some time windows demonstrated higher probability of
upward movement, while others showed increased breakout
activity.


Breakout analysis showed that high and low levels are
frequently tested after specific ranges, but not every
breakout results in sustained movement.


MFE and MAE analysis provided insight into potential
profit opportunity and risk exposure after a selected
time window.



## 5. Dashboard


An interactive Streamlit dashboard was developed with:

- Symbol selection
- Timeframe selection
- OHLC candlestick charts
- Statistical tables
- Probability visualization
- Breakout analysis charts


The dashboard allows users to compare market behaviour
across different instruments and timeframes.


## 6. Limitations


The project has following limitations:

- Historical data does not guarantee future results.
- Transaction costs and slippage are not included.
- Only price-based analysis is performed.
- Market news and fundamental factors are ignored.
- Some timeframes have limited historical samples.


## 7. Future Improvements


Future improvements include:

- Real-time MetaTrader 5 data integration
- Machine learning based prediction models
- Additional technical indicators
- Real-time alerts
- More financial instruments


## Conclusion


This project demonstrates how statistical analysis of
historical OHLC data can reveal recurring market behaviours.

The developed dashboard provides a simple way to explore
patterns across different symbols and timeframes.
