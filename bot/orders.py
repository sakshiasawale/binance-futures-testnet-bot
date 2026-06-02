
from .validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
)

def submit_order(client, symbol, side, order_type, quantity, price=None):
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(float(quantity))

    params = {
        "symbol": symbol.upper(),
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("price is required for LIMIT orders")
        params["price"] = price
        params["timeInForce"] = "GTC"

    return client.place_order(**params)
