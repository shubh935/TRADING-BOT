from binance import Client
from binance.exceptions import BinanceAPIException
import logging

class BasicBot:
    def __init__(self, api_key, api_secret, base_url):
        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = base_url
        self.logger = logging.getLogger(__name__)

    def market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            self.logger.info(order)
            return order
        except BinanceAPIException as e:
            self.logger.error(e)
            return {"error": str(e)}

    def limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
            self.logger.info(order)
            return order
        except BinanceAPIException as e:
            self.logger.error(e)
            return {"error": str(e)}

    def stop_limit_order(self, symbol, side, quantity, price, stop_price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )
            self.logger.info(order)
            return order
        except BinanceAPIException as e:
            self.logger.error(e)
            return {"error": str(e)}
