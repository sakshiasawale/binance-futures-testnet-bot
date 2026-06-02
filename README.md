
# Binance Futures Testnet Trading Bot

## Features
- MARKET and LIMIT orders
- BUY and SELL support
- CLI validation
- Structured logging
- Error handling
- Binance Futures Testnet (USDT-M)

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Export credentials:

```bash
export BINANCE_API_KEY="your_key"
export BINANCE_API_SECRET="your_secret"
```

## Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

## Assumptions
- User has a Binance Futures Testnet account.
- API keys are provided through environment variables.
- Logs are written to logs/trading_bot.log.
- avgPrice may not be returned immediately for all order types.
