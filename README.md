# 📈 Real-Time Quant Dashboard

## 📌 Overview

This project is a **real-time quantitative analytics dashboard** that streams live cryptocurrency prices and computes statistical indicators such as **rolling mean, volatility, and Z-score** for market analysis.

The dashboard is designed to be:

* Fast and smooth
* Stable for real-time streaming
* Robust against UI lag and race conditions

It uses **Binance WebSocket** for live tick data and visualizes analytics using **Streamlit + Plotly**.

---

## ⚙️ Tech Stack

* **Python 3.11**
* **Streamlit** – dashboard UI
* **WebSocket (Binance API)** – real-time data ingestion
* **Pandas & NumPy** – data processing
* **Plotly** – interactive charts
* **Threading** – background data ingestion

---

## 🏗️ Architecture

```
Binance WebSocket
        │
        ▼
Background Thread (Data Ingestion)
        │
        ▼
Shared In-Memory Buffer (Thread-safe)
        │
        ▼
Rolling Analytics (Mean, Std, Z-score)
        │
        ▼
Streamlit UI (Live Charts + Alerts)
```

---

## 📊 Features

### ✅ Real-Time Price Streaming

* Live BTC/USDT trade prices
* WebSocket-based low-latency ingestion

### ✅ Rolling Quant Analytics

* Rolling Mean
* Rolling Standard Deviation
* Z-score calculation:

  ```
  Z = (Price − Rolling Mean) / Rolling Std
  ```

### ✅ Z-Score Alerts

* Visual alert when |Z| > 2
* Helps identify statistically significant deviations

### ✅ Smooth Live Visualization

* Continuous chart updates
* No Streamlit reruns or UI freezing
* Stable performance on Windows

---

## 🧠 Design Decisions (Important)

### Why no sidebar controls?

Streamlit widgets trigger script reruns, which conflict with continuous real-time loops.
To ensure **UI stability and smooth updates**, core parameters (window size, thresholds) are fixed in code.

> This trade-off prioritizes **real-time correctness over UI reactivity**.

---

## ▶️ How to Run

### 1️⃣ Install dependencies

```bash
pip install streamlit pandas numpy plotly websocket-client
```

### 2️⃣ Run the app

```bash
streamlit run app.py
```

---

## 🚨 Known Behavior

* The dashboard uses a continuous loop for smooth real-time updates.
* This approach is suitable for **streaming dashboards**, but differs from Streamlit’s reactive rerun model.
* The design avoids race conditions and UI lag commonly seen with frequent reruns.

---

## 📈 Use Cases

* Quantitative trading dashboards
* Market monitoring tools
* Mean reversion signal analysis
* Real-time financial data visualization

---

## 🎯 Future Enhancements

* Parameter controls via safe state management
* Multiple asset support
* Historical data persistence
* Strategy backtesting module

---

## 🏁 Conclusion

This project demonstrates **real-time data ingestion, statistical analysis, and visualization**, with a strong focus on **stability, performance, and practical system design**.
