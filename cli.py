from config import VALID_SIDES, VALID_ORDER_TYPES

def get_user_input():
    symbol = input("Symbol (BTCUSDT): ").upper()

    side = input("Side (BUY/SELL): ").upper()
    if side not in VALID_SIDES:
        raise ValueError("Invalid side")

    order_type = input("Order Type (MARKET/LIMIT/STOP_LIMIT): ").upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Invalid order type")

    quantity = float(input("Quantity: "))

    price = stop_price = None

    if order_type in ["LIMIT", "STOP_LIMIT"]:
        price = float(input("Price: "))

    if order_type == "STOP_LIMIT":
        stop_price = float(input("Stop Price: "))

    return symbol, side, order_type, quantity, price, stop_price
