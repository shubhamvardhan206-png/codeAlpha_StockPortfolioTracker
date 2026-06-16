# ============================================================
#  CodeAlpha Internship — TASK 2: Stock Portfolio Tracker
#  Author  : Shubham Vardhan
#  GitHub  : CodeAlpha_StockPortfolioTracker
# ============================================================

import csv
import os
from datetime import datetime

# ── Hardcoded stock prices (USD) ─────────────────────────────
STOCK_PRICES = {
    "AAPL":  180.00,   # Apple
    "TSLA":  250.00,   # Tesla
    "GOOGL": 140.00,   # Google
    "AMZN":  178.00,   # Amazon
    "MSFT":  415.00,   # Microsoft
    "INFY":   19.00,   # Infosys
    "TCS":    40.00,   # TCS
    "RELIANCE": 30.00, # Reliance (approx USD)
}

portfolio: dict = {}   # { "AAPL": quantity }


def show_available_stocks():
    print("\n   📊 Available Stocks & Prices:")
    print("   " + "-" * 30)
    for ticker, price in STOCK_PRICES.items():
        print(f"   {ticker:<10}  ${price:>8.2f}")
    print("   " + "-" * 30)


def add_stock():
    show_available_stocks()
    ticker = input("\n   Enter stock ticker (e.g. AAPL): ").strip().upper()

    if ticker not in STOCK_PRICES:
        print(f"   ⚠  '{ticker}' not found in our price list.")
        return

    try:
        qty = int(input(f"   Enter quantity of {ticker} shares: ").strip())
        if qty <= 0:
            raise ValueError
    except ValueError:
        print("   ⚠  Please enter a valid positive integer quantity.")
        return

    if ticker in portfolio:
        portfolio[ticker] += qty
        print(f"   ✅ Added {qty} more shares of {ticker}. Total: {portfolio[ticker]}")
    else:
        portfolio[ticker] = qty
        print(f"   ✅ {qty} shares of {ticker} added to portfolio.")


def view_portfolio():
    if not portfolio:
        print("\n   ℹ  Your portfolio is empty. Add stocks first.")
        return

    total_value = 0.0
    print("\n   " + "=" * 50)
    print("   📁 YOUR STOCK PORTFOLIO")
    print("   " + "=" * 50)
    print(f"   {'Ticker':<10} {'Qty':>6} {'Price (USD)':>12} {'Value (USD)':>12}")
    print("   " + "-" * 50)

    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        value = price * qty
        total_value += value
        print(f"   {ticker:<10} {qty:>6} {price:>12.2f} {value:>12.2f}")

    print("   " + "-" * 50)
    print(f"   {'TOTAL INVESTMENT':>30}  ${total_value:>11.2f}")
    print("   " + "=" * 50)
    return total_value


def save_portfolio():
    if not portfolio:
        print("\n   ℹ  Nothing to save. Add stocks first.")
        return

    filename = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(os.getcwd(), filename)

    total_value = 0.0
    rows = []
    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        value = price * qty
        total_value += value
        rows.append([ticker, qty, price, round(value, 2)])

    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Ticker", "Quantity", "Price (USD)", "Value (USD)"])
        writer.writerows(rows)
        writer.writerow([])
        writer.writerow(["Total Investment", "", "", round(total_value, 2)])

    print(f"\n   💾 Portfolio saved to: {filename}")


def remove_stock():
    if not portfolio:
        print("\n   ℹ  Portfolio is empty.")
        return

    ticker = input("   Enter ticker to remove: ").strip().upper()
    if ticker in portfolio:
        del portfolio[ticker]
        print(f"   🗑  {ticker} removed from portfolio.")
    else:
        print(f"   ⚠  {ticker} not in your portfolio.")


def main():
    print("\n" + "=" * 50)
    print("   💹 CodeAlpha — Stock Portfolio Tracker")
    print("=" * 50)

    while True:
        print("\n   MENU:")
        print("   1️⃣  Add Stock")
        print("   2️⃣  View Portfolio & Total Value")
        print("   3️⃣  Remove a Stock")
        print("   4️⃣  Save Portfolio to CSV")
        print("   5️⃣  Exit")

        choice = input("\n   Choose an option (1-5): ").strip()

        if choice == "1":
            add_stock()
        elif choice == "2":
            view_portfolio()
        elif choice == "3":
            remove_stock()
        elif choice == "4":
            save_portfolio()
        elif choice == "5":
            print("\n   👋 Exiting Stock Tracker. Goodbye!\n")
            break
        else:
            print("   ⚠  Invalid choice. Please enter 1–5.")


if __name__ == "__main__":
    main()