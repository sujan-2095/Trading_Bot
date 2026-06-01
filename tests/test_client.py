"""
Unit and mock tests for the BinanceClient class.
"""

import os
import pytest
from unittest.mock import patch, MagicMock
from binance.exceptions import BinanceAPIException as SDKBinanceAPIException

from bot.client import BinanceClient
from bot.exceptions import BinanceAPIException, ValidationException
from bot.orders import place_market_order, place_limit_order

@patch("bot.client.Client")
def test_client_init_missing_env(mock_binance_client: MagicMock) -> None:
    """Verifies that missing environment variables raise a ValidationException."""
    with patch.dict(os.environ, {}, clear=True):
        with pytest.raises(ValidationException, match="Binance API keys not found"):
            BinanceClient()

@patch("bot.client.Client")
def test_client_init_success(mock_binance_client: MagicMock) -> None:
    """Verifies client initializes correctly when keys are present."""
    with patch.dict(os.environ, {"BINANCE_API_KEY": "test_key", "BINANCE_API_SECRET": "test_secret"}):
        client = BinanceClient()
        assert client.api_key == "test_key"
        assert client.api_secret == "test_secret"
        mock_binance_client.assert_called_once_with("test_key", "test_secret", testnet=True)

@patch("bot.client.Client")
def test_place_market_order_success(mock_binance_client: MagicMock) -> None:
    """Verifies successful market order mapping."""
    mock_instance = MagicMock()
    mock_binance_client.return_value = mock_instance
    
    mock_instance.futures_create_order.return_value = {
        "orderId": 88888,
        "status": "FILLED",
        "executedQty": "0.005",
        "avgPrice": "62000.50",
        "symbol": "BTCUSDT",
        "side": "BUY"
    }

    with patch.dict(os.environ, {"BINANCE_API_KEY": "test_key", "BINANCE_API_SECRET": "test_secret"}):
        client = BinanceClient()
        response = place_market_order(client, "BTCUSDT", "BUY", 0.005)
        
        assert response["orderId"] == 88888
        assert response["status"] == "FILLED"
        assert response["executedQty"] == 0.005
        assert response["avgPrice"] == 62000.50
        
        mock_instance.futures_create_order.assert_called_once_with(
            symbol="BTCUSDT",
            side="BUY",
            type="MARKET",
            quantity=0.005
        )

@patch("bot.client.Client")
def test_place_limit_order_success(mock_binance_client: MagicMock) -> None:
    """Verifies successful limit order mapping and price setting."""
    mock_instance = MagicMock()
    mock_binance_client.return_value = mock_instance
    
    # Simulate return from limit order
    mock_instance.futures_create_order.return_value = {
        "orderId": 99999,
        "status": "NEW",
        "executedQty": "0.0",
        "avgPrice": "0.0",
        "price": "60000.00",
        "symbol": "BTCUSDT",
        "side": "SELL"
    }

    with patch.dict(os.environ, {"BINANCE_API_KEY": "test_key", "BINANCE_API_SECRET": "test_secret"}):
        client = BinanceClient()
        response = place_limit_order(client, "BTCUSDT", "SELL", 0.001, 60000.00)
        
        assert response["orderId"] == 99999
        assert response["status"] == "NEW"
        assert response["executedQty"] == 0.0
        assert response["avgPrice"] == 60000.00 # Fallback used from 'price' when avgPrice is 0.0
        
        mock_instance.futures_create_order.assert_called_once_with(
            symbol="BTCUSDT",
            side="SELL",
            type="LIMIT",
            quantity=0.001,
            price="60000.0",
            timeInForce="GTC"
        )

@patch("bot.client.Client")
def test_client_handles_sdk_exception(mock_binance_client: MagicMock) -> None:
    """Verifies that SDKBinanceAPIExceptions are translated to custom BinanceAPIExceptions."""
    mock_instance = MagicMock()
    mock_binance_client.return_value = mock_instance
    
    # Mock exception raising
    mock_response = MagicMock()
    mock_response.status_code = 400
    mock_response.text = '{"code":-1102,"msg":"Mandatory parameter quantity was not sent"}'
    
    mock_instance.futures_create_order.side_effect = SDKBinanceAPIException(
        response=mock_response,
        status_code=400,
        text='{"code":-1102,"msg":"Mandatory parameter quantity was not sent"}'
    )

    with patch.dict(os.environ, {"BINANCE_API_KEY": "test_key", "BINANCE_API_SECRET": "test_secret"}):
        client = BinanceClient()
        with pytest.raises(BinanceAPIException) as excinfo:
            place_market_order(client, "BTCUSDT", "BUY", 0.01)
        
        assert excinfo.value.code == -1102
        assert excinfo.value.status_code == 400
        assert "Mandatory parameter quantity" in str(excinfo.value)
