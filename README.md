# Binance Futures Testnet Trading Bot

A Python CLI application to execute MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M), featuring rich terminal UI, robust validation, and separated architectural layers.

## Features
- **Clean Architecture:** Separated API client, validation logic, and CLI layers.
- **Rich UI:** Utilizes `Typer` and `Rich` for beautiful, intuitive terminal inputs and outputs.
- **Robust Error Handling & Logging:** Catches Binance API errors gracefully and logs all activity to `bot.log`.

## Setup Instructions

1. **Clone & Environment Setup:**
   ```bash
   git clone <your-repo-link>
   cd trading_bot
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   pip install -r requirements.txt