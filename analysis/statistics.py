def basic_statistics(group):

    total = len(group)

    up = (group["Direction"] == "UP").sum()
    down = (group["Direction"] == "DOWN").sum()

    valid = group.dropna(subset=["BreakHigh", "BreakLow"])

    break_high = round(float(valid["BreakHigh"].mean() * 100), 2)
    break_low = round(float(valid["BreakLow"].mean() * 100), 2)
    break_both = round(
        float((valid["BreakHigh"] & valid["BreakLow"]).mean() * 100),
        2
    )

    forward = group["ForwardReturn"].dropna()

    mfe = group["MFE"].dropna()
    mae = group["MAE"].dropna()

    return {

        "Total Samples": int(total),

        "Up Probability": round(float(up / total * 100), 2),

        "Down Probability": round(float(down / total * 100), 2),

        "Average Range": round(float(group["Range"].mean()), 4),

        "Median Range": round(float(group["Range"].median()), 4),

        "Average Body": round(float(group["Body"].mean()), 4),

        "Break High %": break_high,

        "Break Low %": break_low,

        "Break Both %": break_both,

        "Average Forward Return %": round(float(forward.mean()), 4),

        "Median Forward Return %": round(float(forward.median()), 4),

        "Average MFE %": round(float(mfe.mean()), 4),

        "Average MAE %": round(float(mae.mean()), 4)
    }
