import os
import time
from binance.client import Client
from binance.enums import *
from dotenv import load_dotenv

# Load environment variables from the .env file (DO NOT hardcode API keys here!)
load_dotenv()

# Get your API keys from the .env file
API_KEY = os.getenv('BINANCE_TESTNET_API_KEY')
API_SECRET = os.getenv('BINANCE_TESTNET_API_SECRET')

# Initialize the Binance Client using the Testnet
client = Client(API_KEY, API_SECRET, testnet=True)

SYMBOL = 'BTCUSDT'
TRADE_QUANTITY = 0.001 # Amount of BTC to trade

def get_current_price(symbol):
    """Fetches the current price of a given symbol."""
    try:
        ticker = client.get_symbol_ticker(symbol=symbol)
        return float(ticker['price'])
    except Exception as e:
        print(f"Error fetching price: {e}")
        return None

def execute_trade(symbol, quantity, side):
    """Executes a testnet market trade (Buy or Sell)."""
    try:
        print(f"Executing {side} order for {quantity} {symbol}...")
        order = client.create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_MARKET,
            quantity=quantity
        )
        print("✅ Order executed successfully!")
        return order
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        return None

def main():
    print("🤖 Binance Testnet Trading Bot Started...")
    print("Press Ctrl+C to stop.")
    
    # Basic loop to fetch prices (Add your custom RSI/MACD logic here)
    try:
        while True:
            price = get_current_price(SYMBOL)
            if price:
                print(f"Current {SYMBOL} Price: ${price:,.2f}")
            
            # --- EXAMPLE TRADING LOGIC PLACEHOLDER ---
            # if price < 40000: 
            #     execute_trade(SYMBOL, TRADE_QUANTITY, SIDE_BUY)
            
            time.sleep(10) # Wait 10 seconds before checking the price again
            
    except KeyboardInterrupt:
        print("\n🛑 Bot stopped by user.")

if __name__ == "__main__":
    main()