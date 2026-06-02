
import argparse
import os

from bot.client import BinanceFuturesClient
from bot.orders import submit_order
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True, dest="order_type")
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise RuntimeError("Set BINANCE_API_KEY and BINANCE_API_SECRET")

    client = BinanceFuturesClient(api_key, api_secret)

    print("\n=== ORDER REQUEST ===")
    print(vars(args))

    response = submit_order(
        client=client,
        symbol=args.symbol,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        price=args.price,
    )

    print("\n=== ORDER RESPONSE ===")
    print(f"orderId: {response.get('orderId')}")
    print(f"status: {response.get('status')}")
    print(f"executedQty: {response.get('executedQty')}")
    print(f"avgPrice: {response.get('avgPrice')}")
    print("\nSUCCESS")

if __name__ == "__main__":
    main()
