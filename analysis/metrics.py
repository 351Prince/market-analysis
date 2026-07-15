def false_breakout(high, low, close):
    """
    High/Low breakout hua lekin close wapas range ke andar aa gaya
    """

    false_high = (high > high.shift(1)) & (close < high.shift(1))

    false_low = (low < low.shift(1)) & (close > low.shift(1))

    total = len(close)

    if total == 0:
        return 0

    return round(
        ((false_high | false_low).sum() / total) * 100,
        2
    )
