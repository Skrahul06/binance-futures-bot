from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str):
        # Initialize client with testnet=True
        self.client = Client(api_key, api_secret, testnet=True)

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        try:
            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity
            }

            if order_type.upper() == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC" # Good Till Cancelled

            logger.info(f"Attempting to place {order_type} {side} order for {quantity} {symbol}...")
            
            # Using futures_create_order for USDT-M Futures
            response = self.client.futures_create_order(**params)
            
            logger.info(f"Order Successful! Order ID: {response.get('orderId')}")
            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.message} (Code: {e.code})")
            raise e
        except BinanceRequestException as e:
            logger.error(f"Network/Request Error: {e}")
            raise e
        except Exception as e:
            logger.error(f"Unexpected Error: {str(e)}")
            raise e