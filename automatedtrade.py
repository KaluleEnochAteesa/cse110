import alpaca_trade_api as tradeapi
import time

# Replace these with your Alpaca API credentials
API_KEY = 'your_api_key'
API_SECRET = 'your_api_secret'
BASE_URL = 'https://paper-api.alpaca.markets'  # Use the paper trading URL for testing

# Initialize the Alpaca API
api = tradeapi.REST(API_KEY, API_SECRET, BASE_URL, api_version='v2')

# Define the trading strategy
def trading_strategy():
    # Example: Buy if the price is below a certain threshold, sell if above another threshold
    symbol = 'AAPL'
    buy_threshold = 150.00
    sell_threshold = 160.00

    # Get the current price of the stock
    barset = api.get_barset(symbol, 'minute', limit=1)
    current_price = barset[symbol][0].c

    # Check if we should buy
    if current_price < buy_threshold:
        print(f"Buying {symbol} at {current_price}")
        api.submit_order(
            symbol=symbol,
            qty=1,
            side='buy',
            type='market',
            time_in_force='gtc'
        )

    # Check if we should sell
    elif current_price > sell_threshold:
        print(f"Selling {symbol} at {current_price}")
        api.submit_order(
            symbol=symbol,
            qty=1,
            side='sell',
            type='market',
            time_in_force='gtc'
        )

# Main loop to run the trading strategy
while True:
    trading_strategy()
    time.sleep(60)  # Run the strategy every minute
