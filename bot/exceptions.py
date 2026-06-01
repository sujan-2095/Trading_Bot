"""
Custom exceptions for the Binance Futures Testnet Trading Bot.
"""

class TradingBotException(Exception):
    """Base exception class for all trading bot errors."""
    pass


class ValidationException(TradingBotException):
    """Exception raised when input parameter validation fails."""
    pass


class BinanceAPIException(TradingBotException):
    """Exception raised when calls to the Binance API fail or return error codes."""
    def __init__(self, message: str, code: int | str | None = None, status_code: int | None = None):
        super().__init__(message)
        self.code = code
        self.status_code = status_code
        self.message = message

    def __str__(self) -> str:
        code_str = f" (Code: {self.code})" if self.code is not None else ""
        status_str = f" [HTTP Status: {self.status_code}]" if self.status_code is not None else ""
        return f"{self.message}{code_str}{status_str}"
