"""
High-level order placement functions.
"""

from typing import Any, Dict
from bot.client import BinanceClient

def place_market_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    quantity: float
) -> Dict[str, Any]:
    """
    Places a MARKET order on Binance Futures.

    :param client: An instance of BinanceClient.
    :param symbol: Trading symbol (e.g. BTCUSDT).
    :param side: Side of the order (BUY or SELL).
    :param quantity: Quantity of asset to trade.
    :return: Formatted dictionary containing order response details.
    """
    return client.create_futures_order(
        symbol=symbol,
        side=side,
        order_type="MARKET",
        quantity=quantity,
        price=None
    )


def place_limit_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    quantity: float,
    price: float
) -> Dict[str, Any]:
    """
    Places a LIMIT order on Binance Futures.

    :param client: An instance of BinanceClient.
    :param symbol: Trading symbol (e.g. BTCUSDT).
    :param side: Side of the order (BUY or SELL).
    :param quantity: Quantity of asset to trade.
    :param price: Price limit for the order.
    :return: Formatted dictionary containing order response details.
    """
    return client.create_futures_order(
        symbol=symbol,
        side=side,
        order_type="LIMIT",
        quantity=quantity,
        price=price
    )
