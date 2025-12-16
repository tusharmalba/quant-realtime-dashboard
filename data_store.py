import pandas as pd

buffer = []

def add_tick(tick):
    if tick:
        buffer.append(tick)
    if len(buffer) > 5000:
        buffer.pop(0)

def get_dataframe():
    df = pd.DataFrame(buffer)
    if not df.empty:
        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
        df.set_index("timestamp", inplace=True)
    return df
