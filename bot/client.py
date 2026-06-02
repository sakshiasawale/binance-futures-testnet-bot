
import logging
from binance.um_futures import UMFutures
from binance.error import ClientError

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str):
        self.client = UMFutures(
            key=api_key,
            secret=api_secret,
            base_url="https://testnet.binancefuture.com"
        )

    def place_order(self, **params):
        logger.info("REQUEST: %s", params)
        try:
            response = self.client.new_order(**params)
            logger.info("RESPONSE: %s", response)
            return response
        except ClientError as e:
            logger.exception("Binance API error")
            raise RuntimeError(
                f"API Error [{e.status_code}] {e.error_code}: {e.error_message}"
            )
