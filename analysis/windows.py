import pandas as pd

def group_by_time(df):
    """
    Groups all candles by recurring clock time.
    Example:
    09:30 -> all 09:30 candles across all days
    """

    grouped = {}

    for time, group in df.groupby("Time"):
        grouped[time] = group.reset_index(drop=True)

    return grouped
