import websocket
import json
import threading
import time

latest_price = None

def on_message(ws, message):
    global latest_price
    data = json.loads(message)
    latest_price = {
        "timestamp": data["T"],
        "price": float(data["p"]),
        "quantity": float(data["q"])
    }

def start_socket(symbol="btcusdt"):
    socket = f"wss://stream.binance.com:9443/ws/{symbol}@trade"
    ws = websocket.WebSocketApp(socket, on_message=on_message)
    ws.run_forever()

def run_socket():
    t = threading.Thread(target=start_socket)
    t.daemon = True
    t.start()
