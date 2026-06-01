"""
Input validation functions for the Binance Futures trading bot.
"""

from typing import Any
from bot.exceptions import ValidationException

def validate_symbol(symbol: Any) -> str:
    """
    Validates the trading symbol (e.g., BTCUSDT).
    Must be a non-empty string.
    """
    if not isinstance(symbol, str):
        raise ValidationException("Symbol must be a string.")
    
    clean_symbol = symbol.strip().upper()
    if not clean_symbol:
        raise ValidationException("Symbol cannot be empty.")
    
    return clean_symbol


def validate_side(side: Any) -> str:
    """
    Validates the order side (BUY or SELL).
    Must be a string matching 'BUY' or 'SELL' (case-insensitive).
    """
    if not isinstance(side, str):
        raise ValidationException("Side must be a string.")
    
    clean_side = side.strip().upper()
    if clean_side not in ("BUY", "SELL"):
        raise ValidationException(f"Invalid side '{side}'. Side must be 'BUY' or 'SELL'.")
    
    return clean_side


def validate_order_type(order_type: Any) -> str:
    """
    Validates the order type (MARKET or LIMIT).
    Must be a string matching 'MARKET' or 'LIMIT' (case-insensitive).
    """
    if not isinstance(order_type, str):
        raise ValidationException("Order type must be a string.")
    
    clean_type = order_type.strip().upper()
    if clean_type not in ("MARKET", "LIMIT"):
        raise ValidationException(f"Invalid order type '{order_type}'. Type must be 'MARKET' or 'LIMIT'.")
    
    return clean_type


def validate_quantity(quantity: Any) -> float:
    """
    Validates the order quantity.
    Must be greater than 0.
    """
    try:
        val = float(quantity)
    except (ValueError, TypeError):
        raise ValidationException(f"Quantity must be a valid number, got '{quantity}'.")
    
    if val <= 0:
        raise ValidationException(f"Quantity must be greater than 0, got {val}.")
        
    return val


def validate_price(price: Any, order_type: str) -> float | None:
    """
    Validates the order price.
    - LIMIT orders: price is mandatory and must be greater than 0.
    - MARKET orders: price must be None.
    """
    clean_type = validate_order_type(order_type)
    
    if clean_type == "LIMIT":
        if price is None:
            raise ValidationException("Price is mandatory for LIMIT orders.")
        try:
            val = float(price)
        except (ValueError, TypeError):
            raise ValidationException(f"Price must be a valid number, got '{price}'.")
        
        if val <= 0:
            raise ValidationException(f"Price must be greater than 0, got {val}.")
        return val
    else:  # MARKET
        if price is not None:
            raise ValidationException("Price should not be specified for MARKET orders.")
        return None
