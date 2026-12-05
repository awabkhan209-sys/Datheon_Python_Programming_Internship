"""
Investment Portfolio Tracker
A professional, menu-driven stock portfolio utility.

Features:
- Validates ticker symbols against ticker_data.csv
- Buy and sell transactions with average-cost accounting
- Optional live prices through yfinance
- Manual price entry when live data is unavailable
- Portfolio valuation, unrealized gain/loss and return percentage
- Persistent holdings in portfolio.json
- Automatic transaction and portfolio-summary CSV exports

Run: python portfolio.py
Optional live prices: pip install yfinance
"""
from __future__ import annotations

import csv
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TICKER_FILE = BASE_DIR / "ticker_data.csv"
HOLDINGS_FILE = BASE_DIR / "portfolio.json"
TRANSACTIONS_FILE = BASE_DIR / "transactions.csv"
SUMMARY_FILE = BASE_DIR / "portfolio_summary.csv"

APP_NAME = "INVESTMENT PORTFOLIO TRACKER"
CURRENCY = "USD"


def load_tickers() -> dict:
    """Load ticker metadata from the supplied S&P-style dataset."""
    if not TICKER_FILE.exists():
        return {}
    with TICKER_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        return {row["Symbol"].strip().upper(): row
                for row in csv.DictReader(file) if row.get("Symbol")}


def load_holdings() -> dict:
    if not HOLDINGS_FILE.exists():
        return {}
    try:
        data = json.loads(HOLDINGS_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        print("Warning: holdings file could not be read. Starting with an empty portfolio.")
        return {}


def save_holdings(holdings: dict) -> None:
    HOLDINGS_FILE.write_text(json.dumps(holdings, indent=4), encoding="utf-8")


def ensure_csv(path: Path, headers: list[str]) -> None:
    if not path.exists() or path.stat().st_size == 0:
        with path.open("w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow(headers)


def log_transaction(action: str, symbol: str, security: str, quantity: float,
                    price: float, total: float, remaining: float) -> None:
    headers = ["Timestamp", "Action", "Symbol", "Security", "Quantity",
               "Price_Per_Share", "Transaction_Total", "Remaining_Shares"]
    ensure_csv(TRANSACTIONS_FILE, headers)
    with TRANSACTIONS_FILE.open("a", newline="", encoding="utf-8") as file:
        csv.writer(file).writerow([
            datetime.now().isoformat(timespec="seconds"), action, symbol,
            security, f"{quantity:.4f}", f"{price:.2f}", f"{total:.2f}",
            f"{remaining:.4f}"
        ])


def get_current_price(symbol: str) -> float | None:
    """Try Yahoo Finance; return None if package/network/data is unavailable."""
    try:
        import yfinance as yf
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="5d", auto_adjust=True)
        if not hist.empty:
            price = float(hist["Close"].dropna().iloc[-1])
            if price > 0:
                return price
    except Exception:
        pass
    return None


def ask_number(prompt: str, minimum: float = 0.000001) -> float:
    while True:
        try:
            value = float(input(prompt).strip())
            if value < minimum:
                print(f"Enter a value greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid number. Please try again.")


def choose_price(symbol: str) -> float:
    live = get_current_price(symbol)
    if live is not None:
        print(f"Live/most recent market price for {symbol}: ${live:,.2f}")
        choice = input("Use this price? [Y/n]: ").strip().lower()
        if choice in ("", "y", "yes"):
            return live
    print("Live price unavailable or declined. Enter the current price manually.")
    return ask_number(f"Current price for {symbol} ({CURRENCY}): ")


def buy_stock(holdings: dict, tickers: dict) -> None:
    symbol = input("Ticker symbol: ").strip().upper()
    if symbol not in tickers:
        print("Ticker not found in ticker_data.csv. Check the symbol or update the dataset.")
        return
    quantity = ask_number("Number of shares to buy: ")
    price = ask_number("Purchase price per share (USD): ")
    security = tickers[symbol].get("Security", symbol)
    position = holdings.setdefault(symbol, {
        "security": security, "quantity": 0.0, "average_cost": 0.0
    })
    old_qty = float(position["quantity"])
    new_qty = old_qty + quantity
    position["average_cost"] = (
        old_qty * float(position["average_cost"]) + quantity * price
    ) / new_qty
    position["quantity"] = new_qty
    save_holdings(holdings)
    log_transaction("BUY", symbol, security, quantity, price,
                    quantity * price, new_qty)
    print(f"Successfully bought {quantity:g} share(s) of {security} ({symbol}).")


def sell_stock(holdings: dict) -> None:
    symbol = input("Ticker symbol to sell: ").strip().upper()
    if symbol not in holdings or float(holdings[symbol]["quantity"]) <= 0:
        print("No holding found for that ticker.")
        return
    position = holdings[symbol]
    available = float(position["quantity"])
    print(f"Available shares: {available:g}")
    quantity = ask_number("Number of shares to sell: ")
    if quantity > available:
        print("You cannot sell more shares than you currently own.")
        return
    price = ask_number("Selling price per share (USD): ")
    remaining = available - quantity
    position["quantity"] = remaining
    if remaining <= 1e-9:
        del holdings[symbol]
        remaining = 0.0
    save_holdings(holdings)
    log_transaction("SELL", symbol, position["security"], quantity, price,
                    quantity * price, remaining)
    print(f"Sale recorded. Realized proceeds: ${quantity * price:,.2f}")


def build_summary(holdings: dict, tickers: dict, interactive: bool = True) -> list[dict]:
    rows = []
    total_invested = total_market = 0.0
    for symbol, position in sorted(holdings.items()):
        qty = float(position["quantity"])
        if qty <= 0:
            continue
        avg = float(position["average_cost"])
        invested = qty * avg
        current = get_current_price(symbol)
        if current is None and interactive:
            current = ask_number(
                f"Current price for {symbol} unavailable. Enter manually (USD): "
            )
        elif current is None:
            current = avg
        market_value = qty * current
        gain = market_value - invested
        pct = (gain / invested * 100) if invested else 0.0
        meta = tickers.get(symbol, {})
        rows.append({
            "Symbol": symbol,
            "Security": position.get("security", meta.get("Security", symbol)),
            "Sector": meta.get("GICS Sector", "N/A"),
            "Shares": qty,
            "Average_Buy_Price": avg,
            "Current_Price": current,
            "Total_Invested": invested,
            "Market_Value": market_value,
            "Gain_Loss": gain,
            "Gain_Loss_Percent": pct,
        })
        total_invested += invested
        total_market += market_value

    total_gain = total_market - total_invested
    total_pct = total_gain / total_invested * 100 if total_invested else 0.0
    print("\n" + "=" * 92)
    print("PORTFOLIO VALUATION")
    print("=" * 92)
    if not rows:
        print("Your portfolio is currently empty.")
    else:
        print(f"{'SYMBOL':<9}{'SHARES':>10}{'AVG COST':>13}{'PRICE':>13}"
              f"{'MARKET VALUE':>17}{'GAIN / LOSS':>17}")
        print("-" * 92)
        for row in rows:
            print(f"{row['Symbol']:<9}{row['Shares']:>10.2f}"
                  f"{row['Average_Buy_Price']:>13.2f}{row['Current_Price']:>13.2f}"
                  f"{row['Market_Value']:>17.2f}{row['Gain_Loss']:>17.2f}")
        print("-" * 92)
        print(f"Total invested:       ${total_invested:,.2f}")
        print(f"Current market value: ${total_market:,.2f}")
        print(f"Overall gain/loss:    ${total_gain:,.2f} ({total_pct:+.2f}%)")
    export_summary(rows)
    print(f"\nSummary exported to: {SUMMARY_FILE.name}")
    return rows


def export_summary(rows: list[dict]) -> None:
    headers = ["Generated_At", "Symbol", "Security", "Sector", "Shares",
               "Average_Buy_Price", "Current_Price", "Total_Invested",
               "Market_Value", "Gain_Loss", "Gain_Loss_Percent"]
    with SUMMARY_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        timestamp = datetime.now().isoformat(timespec="seconds")
        for row in rows:
            writer.writerow({"Generated_At": timestamp, **row})


def show_ticker_info(tickers: dict) -> None:
    symbol = input("Enter ticker symbol: ").strip().upper()
    item = tickers.get(symbol)
    if not item:
        print("Ticker not found in the dataset.")
        return
    print("\nCOMPANY INFORMATION")
    for key, value in item.items():
        print(f"{key}: {value}")


def print_menu() -> None:
    print(f"""
{'=' * 54}
 {APP_NAME}
{'=' * 54}
  1. Buy shares
  2. Sell shares
  3. View portfolio & export summary
  4. Search company / ticker information
  5. View transaction log location
  0. Save and exit
{'=' * 54}""")


def main() -> None:
    tickers = load_tickers()
    holdings = load_holdings()
    if not tickers:
        print("ERROR: ticker_data.csv is missing or empty.")
        print("Place the supplied ticker dataset beside portfolio.py.")
        return
    print(f"Loaded {len(tickers)} ticker symbols.")
    while True:
        print_menu()
        choice = input("Select an option: ").strip()
        if choice == "1":
            buy_stock(holdings, tickers)
        elif choice == "2":
            sell_stock(holdings)
        elif choice == "3":
            build_summary(holdings, tickers)
        elif choice == "4":
            show_ticker_info(tickers)
        elif choice == "5":
            print(f"Transaction history: {TRANSACTIONS_FILE}")
        elif choice == "0":
            save_holdings(holdings)
            print("Portfolio saved. Thank you for using the tracker!")
            break
        else:
            print("Invalid option. Choose 0, 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()
