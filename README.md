# Binance Futures Testnet Trading Bot

## Setup
1. Create Binance Futures Testnet account.
2. Generate API keys.
3. Install dependencies:

pip install -r requirements.txt

## Run Examples

### Market Buy
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Sell
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000

## Notes
- Supports BUY/SELL
- Supports MARKET/LIMIT
- Logs saved in logs/app.log
