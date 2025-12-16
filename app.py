import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import threading
import json
import time
from websocket import WebSocketApp

st.set_page_config(layout="wide")
st.title("📈 Real-Time Quant Dashboard")

# ---------------- GLOBAL DATA ----------------
data = []
lock = threading.Lock()

WINDOW = 50  # rolling window
Z_THRESHOLD = 2

# ---------------- WEBSOCKET ----------------
def on_message(ws, message):
    msg = json.loads(message)
    with lock:
        data.append({
            "time": pd.to_datetime(msg["T"], unit="ms"),
            "price": float(msg["p"])
        })
        if len(data) > 1000:
            data.pop(0)

def start_ws():
    ws = WebSocketApp(
        "wss://stream.binance.com:9443/ws/btcusdt@trade",
        on_message=on_message
    )

    ws.run_forever()

threading.Thread(target=start_ws, daemon=True).start()

# ---------------- UI LOOP ----------------
price_placeholder = st.empty()
z_placeholder = st.empty()
alert_placeholder = st.empty()

while True:
    with lock:
        snapshot = list(data)

    if snapshot:
        df = pd.DataFrame(snapshot).set_index("time")

        # Rolling stats
        df["mean"] = df["price"].rolling(WINDOW).mean()
        df["std"] = df["price"].rolling(WINDOW).std()
        df["z"] = (df["price"] - df["mean"]) / df["std"]

        # Price chart
        price_fig = px.line(df, y="price", title="BTC Live Price")
        price_placeholder.plotly_chart(price_fig, use_container_width=True)

        # Z-score chart
        z_fig = px.line(df, y="z", title="Z-Score")
        z_fig.add_hline(y=Z_THRESHOLD, line_dash="dash", line_color="red")
        z_fig.add_hline(y=-Z_THRESHOLD, line_dash="dash", line_color="red")
        z_placeholder.plotly_chart(z_fig, use_container_width=True)

        # Alert
        latest_z = df["z"].iloc[-1]
        if not np.isnan(latest_z) and abs(latest_z) > Z_THRESHOLD:
            alert_placeholder.error(f"🚨 Z-Score Alert: {latest_z:.2f}")
        else:
            alert_placeholder.empty()

    time.sleep(1)
