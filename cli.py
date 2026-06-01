"""
Binance Futures Testnet Trading Bot Command Line Interface.
"""

import sys
from pathlib import Path
import click
from colorama import init
from dotenv import load_dotenv

# Initialize colorama for Windows support
init(autoreset=True)

# Load environment variables from .env relative to cli.py location
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

from bot.client import BinanceClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)
from bot.exceptions import ValidationException, BinanceAPIException

@click.command(context_settings=dict(help_option_names=["-h", "--help"]))
@click.option("--symbol", "-s", type=str, help="Trading symbol (e.g., BTCUSDT).")
@click.option(
    "--side",
    "-d",
    type=click.Choice(["BUY", "SELL", "buy", "sell"], case_sensitive=False),
    help="Order side (BUY/SELL).",
)
@click.option(
    "--type",
    "-t",
    "order_type",
    type=click.Choice(["MARKET", "LIMIT", "market", "limit"], case_sensitive=False),
    help="Order type (MARKET/LIMIT).",
)
@click.option("--quantity", "-q", type=float, help="Order quantity.")
@click.option("--price", "-p", type=float, help="Order price (mandatory for LIMIT orders).")
@click.option("--interactive", "-i", is_flag=True, help="Force interactive mode prompting.")
def main(
    symbol: str | None,
    side: str | None,
    order_type: str | None,
    quantity: float | None,
    price: float | None,
    interactive: bool,
) -> None:
    """
    Binance Futures Testnet (USDT-M) Trading Bot.

    Places MARKET and LIMIT orders. Supports CLI parameters and interactive fallback.
    """
    # Check if any main parameter is missing, or interactive flag is set, to run interactively
    is_interactive = interactive or not (symbol and side and order_type and quantity is not None)

    if is_interactive:
        click.secho("=== Interactive Order Placement Mode ===", fg="cyan", bold=True)
        
        if not symbol:
            symbol = click.prompt("Enter Trading Symbol (e.g., BTCUSDT)", type=str)
        if not side:
            side = click.prompt(
                "Enter Side (BUY/SELL)",
                type=click.Choice(["BUY", "SELL"], case_sensitive=False),
            )
        if not order_type:
            order_type = click.prompt(
                "Enter Order Type (MARKET/LIMIT)",
                type=click.Choice(["MARKET", "LIMIT"], case_sensitive=False),
            )
        if quantity is None:
            quantity = click.prompt("Enter Quantity", type=float)
            
        if order_type.strip().upper() == "LIMIT" and price is None:
            price = click.prompt("Enter Limit Price", type=float)
        elif order_type.strip().upper() == "MARKET":
            price = None

    # Perform rigorous business validations
    try:
        validated_symbol = validate_symbol(symbol)
        validated_side = validate_side(side)
        validated_type = validate_order_type(order_type)
        validated_qty = validate_quantity(quantity)
        validated_price = validate_price(price, validated_type)
    except ValidationException as e:
        click.secho(f"\nVALIDATION ERROR: {str(e)}", fg="red", bold=True)
        sys.exit(1)

    # 1. Print Order Request Summary
    click.echo()
    click.secho("=" * 50, fg="cyan")
    click.secho("ORDER REQUEST", fg="cyan", bold=True)
    click.secho("=============", fg="cyan")
    click.echo(f"Symbol      : {validated_symbol}")
    click.echo(f"Side        : {validated_side}")
    click.echo(f"Type        : {validated_type}")
    click.echo(f"Quantity    : {validated_qty}")
    if validated_price is not None:
        click.echo(f"Price       : {validated_price}")
    click.secho("===================", fg="cyan")
    click.echo()

    click.secho("Submitting order...", fg="yellow")
    click.echo()

    # 2. Execute Order
    try:
        client = BinanceClient()
        if validated_type == "MARKET":
            response = place_market_order(client, validated_symbol, validated_side, validated_qty)
        else:
            response = place_limit_order(
                client, validated_symbol, validated_side, validated_qty, validated_price
            )

        # 3. Print Order Response Summary
        click.secho("=" * 50, fg="green")
        click.secho("ORDER RESPONSE", fg="green", bold=True)
        click.secho("==============", fg="green")
        click.echo(f"Order ID    : {response['orderId']}")
        click.echo(f"Status      : {response['status']}")
        click.echo(f"ExecutedQty : {response['executedQty']}")
        click.echo(f"Avg Price   : {response['avgPrice']}")
        click.secho("======================", fg="green")
        click.echo()
        click.secho("SUCCESS: Order placed successfully.", fg="green", bold=True)

    except (ValidationException, BinanceAPIException) as e:
        click.secho("=" * 50, fg="red")
        click.secho("FAILURE", fg="red", bold=True)
        click.secho("=======", fg="red")
        click.secho(f"Error: {str(e)}", fg="red")
        click.secho("======================", fg="red")
        sys.exit(1)
    except Exception as e:
        click.secho("=" * 50, fg="red")
        click.secho("UNEXPECTED FAILURE", fg="red", bold=True)
        click.secho("==================", fg="red")
        click.secho(f"An unexpected error occurred: {str(e)}", fg="red")
        sys.exit(1)

if __name__ == "__main__":
    main()
