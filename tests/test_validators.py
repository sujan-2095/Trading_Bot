"""
Unit tests for the validator functions in bot/validators.py.
"""

import pytest
from bot.exceptions import ValidationException
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)

def test_validate_symbol_success() -> None:
    assert validate_symbol("btcusdt") == "BTCUSDT"
    assert validate_symbol("  ETHUSDT  ") == "ETHUSDT"

def test_validate_symbol_failures() -> None:
    with pytest.raises(ValidationException, match="Symbol must be a string"):
        validate_symbol(123)
    with pytest.raises(ValidationException, match="Symbol cannot be empty"):
        validate_symbol("")
    with pytest.raises(ValidationException, match="Symbol cannot be empty"):
        validate_symbol("   ")

def test_validate_side_success() -> None:
    assert validate_side("buy") == "BUY"
    assert validate_side("SELL") == "SELL"
    assert validate_side("  Buy ") == "BUY"

def test_validate_side_failures() -> None:
    with pytest.raises(ValidationException, match="Side must be a string"):
        validate_side(None)
    with pytest.raises(ValidationException, match="Invalid side"):
        validate_side("HOLD")

def test_validate_order_type_success() -> None:
    assert validate_order_type("market") == "MARKET"
    assert validate_order_type("LIMIT") == "LIMIT"

def test_validate_order_type_failures() -> None:
    with pytest.raises(ValidationException, match="Order type must be a string"):
        validate_order_type(12.3)
    with pytest.raises(ValidationException, match="Invalid order type"):
        validate_order_type("STOP_LOSS")

def test_validate_quantity_success() -> None:
    assert validate_quantity("0.001") == 0.001
    assert validate_quantity(1.5) == 1.5

def test_validate_quantity_failures() -> None:
    with pytest.raises(ValidationException, match="Quantity must be a valid number"):
        validate_quantity("abc")
    with pytest.raises(ValidationException, match="Quantity must be greater than 0"):
        validate_quantity(0)
    with pytest.raises(ValidationException, match="Quantity must be greater than 0"):
        validate_quantity(-1.5)

def test_validate_price_market() -> None:
    # MARKET orders must not have a price specified
    assert validate_price(None, "MARKET") is None
    with pytest.raises(ValidationException, match="Price should not be specified for MARKET orders"):
        validate_price(100.0, "MARKET")

def test_validate_price_limit() -> None:
    # LIMIT orders require a positive price
    assert validate_price(55000.5, "LIMIT") == 55000.5
    assert validate_price("60000", "LIMIT") == 60000.0
    
    with pytest.raises(ValidationException, match="Price is mandatory for LIMIT orders"):
        validate_price(None, "LIMIT")
    with pytest.raises(ValidationException, match="Price must be a valid number"):
        validate_price("abc", "LIMIT")
    with pytest.raises(ValidationException, match="Price must be greater than 0"):
        validate_price(0, "LIMIT")
    with pytest.raises(ValidationException, match="Price must be greater than 0"):
        validate_price(-50.0, "LIMIT")
