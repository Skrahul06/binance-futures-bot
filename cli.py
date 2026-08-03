import os
import typer
from rich.console import Console
from rich.table import Table
from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.validators import validate_order_input
from bot.logging_config import logger

# Load environment variables
load_dotenv()

app = typer.Typer(help="Binance Futures Testnet Trading CLI")
console = Console()

@app.command()
def trade(
    symbol: str = typer.Argument(..., help="Trading pair symbol, e.g., BTCUSDT"),
    side: str = typer.Argument(..., help="BUY or SELL"),
    order_type: str = typer.Argument(..., help="MARKET or LIMIT"),
    quantity: float = typer.Argument(..., help="Amount to trade"),
    price: float = typer.Option(None, "--price", "-p", help="Required if order_type is LIMIT")
):
    """
    Place an order on the Binance Futures Testnet.
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        console.print("[bold red]Error:[/bold red] API keys not found in .env file.")
        raise typer.Exit(code=1)

    try:
        # 1. Validate Input
        validate_order_input(order_type, price)

        # 2. Initialize Client
        trading_client = BinanceFuturesClient(api_key, api_secret)

        # 3. Place Order
        with console.status(f"[bold green]Placing {side} order for {symbol}...", spinner="dots"):
            response = trading_client.place_order(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price
            )

        # 4. Display Sexy UI Table Output
        table = Table(title="🎉 Order Executed Successfully", show_header=True, header_style="bold magenta")
        table.add_column("Order ID", style="cyan")
        table.add_column("Symbol", style="blue")
        table.add_column("Side", style="green" if side.upper() == "BUY" else "red")
        table.add_column("Type", style="yellow")
        table.add_column("Status", style="bold green")
        table.add_column("Qty", style="cyan")

        table.add_row(
            str(response.get("orderId")),
            response.get("symbol"),
            response.get("side"),
            response.get("type"),
            response.get("status"),
            str(response.get("origQty"))
        )
        
        console.print(table)

    except ValueError as ve:
        console.print(f"[bold red]Validation Error:[/bold red] {ve}")
    except Exception:
        console.print("[bold red]Order Failed.[/bold red] Check bot.log for details.")

if __name__ == "__main__":
    app()