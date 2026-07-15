from analysis.loader import load_data
from analysis.preprocess import preprocess
from analysis.windows import group_by_time
from analysis.statistics import basic_statistics
from analysis.metrics import false_breakout


def analyze(symbol, timeframe):

    df = load_data(symbol, timeframe)

    df = preprocess(df)

    groups = group_by_time(df)

    results = []


    for time, group in groups.items():

        stats = basic_statistics(group)


        stats["False Breakout %"] = false_breakout(
            group["High"],
            group["Low"],
            group["Close"]
        )


        stats["Time"] = time

        results.append(stats)


    return results
