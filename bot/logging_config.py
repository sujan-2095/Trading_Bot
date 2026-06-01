"""
Logging configuration for the Binance Futures Testnet Trading Bot.
"""

import os
import logging
from pathlib import Path

def setup_logging() -> logging.Logger:
    """
    Configures logging to write to logs/trading.log.
    Creates the logs directory if it does not exist.
    Returns the configured logger instance.
    """
    # Determine the project root directory
    project_root = Path(__file__).parent.parent
    logs_dir = project_root / "logs"
    
    # Create logs directory if it doesn't exist
    os.makedirs(logs_dir, exist_ok=True)
    
    log_file = logs_dir / "trading.log"
    
    # Configure root logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)
    
    # Avoid adding handlers multiple times if setup is called repeatedly
    if not logger.handlers:
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setLevel(logging.INFO)
        
        # Format layout
        formatter = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] (%(filename)s:%(lineno)d): %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        file_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        
    return logger

# Initialize logger
logger = setup_logging()
