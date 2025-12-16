def resample_data(df, timeframe):
    if df.empty:
        return df
    rule = {"1s": "1S", "1m": "1T", "5m": "5T"}[timeframe]
    return df.resample(rule).last().dropna()
