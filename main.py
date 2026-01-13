from bot import BasicBot
from cli import get_user_input
from logger import setup_logger
from config import API_KEY, API_SECRET, BASE_URL

setup_logger()

def main():
    bot = BasicBot(API_KEY, API_SECRET, BASE_URL)

    try:
        symbol, side, order_type, qty, price, stop_price = get_user_input()

        if order_type == "MARKET":
            result = bot.market_order(symbol, side, qty)

        elif order_type == "LIMIT":
            result = bot.limit_order(symbol, side, qty, price)

        elif order_type == "STOP_LIMIT":
            result = bot.stop_limit_order(symbol, side, qty, price, stop_price)

        print("\nOrder Result:")
        print(result)

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
