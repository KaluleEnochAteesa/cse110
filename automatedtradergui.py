import alpaca_trade_api as tradeapi
import tkinter as tk
from tkinter import messagebox
import time

# Replace these with your Alpaca API credentials
API_KEY = 'your_api_key'
API_SECRET = 'your_api_secret'
BASE_URL = 'https://paper-api.alpaca.markets'  # Use the paper trading URL for testing

# Initialize the Alpaca API
api = tradeapi.REST(API_KEY, API_SECRET, BASE_URL, api_version='v2')

class TradingBot:
    def __init__(self, root):
        self.root = root
        self.root.title("Trading Bot")
        self.root.geometry("400x300")
        self.root.configure(bg="light green")

        self.symbol = tk.StringVar()
        self.buy_threshold = tk.DoubleVar()
        self.sell_threshold = tk.DoubleVar()

        tk.Label(root, text="Symbol:", bg="light green").pack(pady=5)
        tk.Entry(root, textvariable=self.symbol).pack(pady=5)

        tk.Label(root, text="Buy Threshold:", bg="light green").pack(pady=5)
        tk.Entry(root, textvariable=self.buy_threshold).pack(pady=5)

        tk.Label(root, text="Sell Threshold:", bg="light green").pack(pady=5)
        tk.Entry(root, textvariable=self.sell_threshold).pack(pady=5)

        tk.Button(root, text="Start Trading", command=self.start_trading, bg="light blue").pack(pady=20)
        self.status_label = tk.Label(root, text="Status: Ready", bg="light green")
        self.status_label.pack(side='bottom', fill='x')

    def start_trading(self):
        self.status_label.config(text="Status: Trading started")
        self.trading_strategy()

    def trading_strategy(self):
        symbol = self.symbol.get()
        buy_threshold = self.buy_threshold.get()
        sell_threshold = self.sell_threshold.get()

        while True:
            barset = api.get_barset(symbol, 'minute', limit=1)
            current_price = barset[symbol][0].c

            if current_price < buy_threshold:
                self.status_label.config(text=f"Buying {symbol} at {current_price}")
                api.submit_order(
                    symbol=symbol,
                    qty=1,
                    side='buy',
                    type='market',
                    time_in_force='gtc'
                )

            elif current_price > sell_threshold:
                self.status_label.config(text=f"Selling {symbol} at {current_price}")
                api.submit_order(
                    symbol=symbol,
                    qty=1,
                    side='sell',
                    type='market',
                    time_in_force='gtc'
                )

            time.sleep(60)  # Run the strategy every minute

if __name__ == "__main__":
    root = tk.Tk()
    app = TradingBot(root)
    root.mainloop()
