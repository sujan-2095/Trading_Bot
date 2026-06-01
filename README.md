# Binance Futures Testnet Trading Bot

A production-quality Python 3 application to place MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M) using a clean architecture and a robust CLI interface.

## 🚀 Features

- Supports **MARKET** and **LIMIT** order execution.
- Supports **BUY** and **SELL** sides.
- Fully interactive **CLI mode** with rich text and colorized output (powered by `click`).
- Thorough **input validation** preventing invalid API requests.
- Strong **Exception Handling** capturing and logging errors beautifully.
- Complete test suite mimicking real API requests.
- Standardized file-based **Logging**.

## 📁 Folder Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Wrapper for Binance API interactions
│   ├── orders.py          # Helpers to place market/limit orders
│   ├── validators.py      # Input validation routines
│   ├── exceptions.py      # Custom business exceptions
│   └── logging_config.py  # Logger configuration
│
├── logs/
│   └── trading.log        # All transactions and errors are logged here
│
├── tests/
│   ├── test_validators.py # Unit tests for validators
│   └── test_client.py     # Mock tests for API client behavior
│
├── cli.py                 # Application entry point
├── README.md              # Project documentation
├── requirements.txt       # Project dependencies
├── .env.example           # Example environment file
└── .gitignore
```

## 🛠️ Installation Steps

1. **Clone or Download** the project to your local machine.
2. Ensure you have **Python 3.10+** installed.
3. Open a terminal in the `trading_bot` directory and create a virtual environment:
   ```bash
   python -m venv .venv
   ```
4. Activate the virtual environment:
   - On Windows: `.venv\Scripts\activate`
   - On Linux/Mac: `source .venv/bin/activate`
5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Environment Setup & Binance Testnet

1. Visit [Binance Futures Testnet](https://testnet.binancefuture.com).
2. Log in with a Binance account or GitHub account.
3. Scroll to the bottom and click on the **API Key** section to generate your Testnet keys.
4. Copy the `.env.example` file and create a `.env` file in the project root:
   ```env
   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_api_secret
   ```

## 💻 Running the Application

You can execute the application by providing CLI arguments or by entering interactive mode.

### Example 1: Full CLI Arguments (LIMIT Order)
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000
```

### Example 2: Partial Arguments (MARKET Order)
```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.05
```

### Example 3: Interactive Mode (Bonus UX Feature)
Simply run the script without arguments to trigger beautiful interactive prompts!
```bash
python cli.py
```
*Alternatively, force interactive mode by adding the `-i` flag.*

## 📋 Sample Output

```text
=== Interactive Order Placement Mode ===
Enter Trading Symbol (e.g., BTCUSDT): BTCUSDT
Enter Side (BUY/SELL): BUY
Enter Order Type (MARKET/LIMIT): MARKET
Enter Quantity: 0.001

==================================================
ORDER REQUEST
=============
Symbol      : BTCUSDT
Side        : BUY
Type        : MARKET
Quantity    : 0.001
===================

Submitting order...

==================================================
ORDER RESPONSE
==============
Order ID    : 12345678
Status      : FILLED
ExecutedQty : 0.001
Avg Price   : 59876.25
======================

SUCCESS: Order placed successfully.
```

## 📝 Logging Information

The application meticulously logs all requests, responses, and errors to `logs/trading.log`.

**Format of a Logged Request:**
```json
REQUEST:
{
  "symbol": "BTCUSDT",
  "side": "BUY",
  "type": "MARKET",
  "quantity": 0.001
}
```

**Format of a Logged Response:**
```json
RESPONSE:
{
  "orderId": 123456,
  "status": "FILLED",
  "executedQty": 0.001,
  "avgPrice": 59876.25
}
```

If an error occurs, the full traceback will be securely logged without exposing the user to messy console stacks.

## 🤔 Assumptions Made
* Order execution targets **USDT-M (USDT Margined) Futures Testnet** specifically.
* For LIMIT orders, `timeInForce` defaults to `GTC` (Good 'Til Cancelled).
* Since testnet credentials do not persist cross-platform like production, API keys are securely decoupled and read purely from the `.env` configuration file.
