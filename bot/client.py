"""
Binance Futures Client wrapper class.
"""

import os
import json
import traceback
from typing import Any, Dict
from binance import Client
from binance.exceptions import BinanceAPIException as SDKBinanceAPIException

from bot.exceptions import BinanceAPIException, ValidationException
from bot.logging_config import logger

class BinanceClient:
    """Wrapper class for interacting with the Binance Futures Testnet API."""

    def __init__(self) -> None:
        """
        Initializes the BinanceClient by loading credentials from environment variables
        and setting up the Binance Client connection on the Futures Testnet.
        """
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValidationException(
                "Binance API keys not found in environment. "
                "Please configure BINANCE_API_KEY and BINANCE_API_SECRET in your .env file."
            )

        try:
            # Initialize python-binance client with testnet enabled
            self.client = Client(self.api_key, self.api_secret, testnet=True)
        except Exception as e:
            logger.error(f"ERROR:\n{traceback.format_exc()}")
            raise BinanceAPIException(
                message=f"Failed to initialize Binance Client connection: {str(e)}"
            )

    def create_futures_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None
    ) -> Dict[str, Any]:
        """
        Submits an order to the Binance Futures Testnet (USDT-M).

        :param symbol: The trading symbol (e.g. BTCUSDT)
        :param side: The order side (BUY or SELL)
        :param order_type: The order type (MARKET or LIMIT)
        :param quantity: The trade quantity
        :param price: The limit price (required for LIMIT orders)
        :return: Standardized response dict
        """
        # Formulate payload for request logging
        req_payload: Dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }
        if price is not None:
            req_payload["price"] = price

        # Log requests as requested
        logger.info(f"REQUEST:\n{json.dumps(req_payload, indent=2)}")

        try:
            if order_type == "LIMIT":
                res = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity,
                    price=str(price),
                    timeInForce="GTC"
                )
            else:  # MARKET
                res = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity
                )

            # Extract info to return standardized response
            order_id = res.get("orderId")
            status = res.get("status")
            executed_qty = res.get("executedQty", "0.0")
            avg_price = res.get("avgPrice", "0.0")

            # Fallback for limit order avgPrice if it is 0.0 but price exists
            if (
                float(avg_price) == 0.0
                and "price" in res
                and float(res["price"]) > 0.0
            ):
                avg_price = res["price"]

            res_payload = {
                "orderId": order_id,
                "status": status,
                "executedQty": float(executed_qty),
                "avgPrice": float(avg_price),
            }

            # Log responses as requested
            logger.info(f"RESPONSE:\n{json.dumps(res_payload, indent=2)}")
            return res_payload

        except SDKBinanceAPIException as e:
            # Log full exception details and traceback
            logger.error(f"ERROR:\n{traceback.format_exc()}")
            raise BinanceAPIException(
                message=e.message,
                code=e.code,
                status_code=e.status_code
            )
        except Exception as e:
            # Log full exception details and traceback
            logger.error(f"ERROR:\n{traceback.format_exc()}")
            raise BinanceAPIException(
                message=f"An unexpected error occurred during order placement: {str(e)}"
            )
