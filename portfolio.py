
import csv
from datetime import datetime




portfolio = {}

print("=" * 50)
print("       STOCK PORTFOLIO PERFORMANCE TRACKER")
print("=" * 50)

while True:
    symbol = input("\nEnter stock ticker (or 'done' to finish): ").strip().upper()

    if symbol == "DONE":
        break

    if not symbol:
        print("Please enter a valid ticker.")
        continue

    try:
        buy_price = float(input("Enter buying price per share: "))
        quantity = int(input("Enter number of shares: "))

        if buy_price <= 0 or quantity <= 0:
            print("Price and quantity must be positive.")
            continue

        portfolio[symbol] = {
            "buy_price": buy_price,
            "quantity": quantity
        }

    except ValueError:
        print("Please enter valid numeric values.")
        continue


if not portfolio:
    print("\nNo stocks were added. Exiting program.")
    raise SystemExit


print("\n" + "=" * 50)
print("             PORTFOLIO SUMMARY")
print("=" * 50)

total_investment = 0
total_market_value = 0
results = []

for symbol, details in portfolio.items():

    buy_price = details["buy_price"]
    quantity = details["quantity"]

    invested = buy_price * quantity

    print(f"\nEnter the latest available price for {symbol}.")
    current_price = float(input("Current market price: "))

    market_value = current_price * quantity
    gain_loss = market_value - invested
    percentage = (gain_loss / invested) * 100

    total_investment += invested
    total_market_value += market_value

    results.append({
        "Ticker": symbol,
        "Buy Price": round(buy_price, 2),
        "Current Price": round(current_price, 2),
        "Quantity": quantity,
        "Investment": round(invested, 2),
        "Market Value": round(market_value, 2),
        "Gain/Loss": round(gain_loss, 2),
        "Gain/Loss (%)": round(percentage, 2)
    })

    print(f"\nStock: {symbol}")
    print(f"Investment: {invested:.2f}")
    print(f"Current Value: {market_value:.2f}")
    print(f"Gain/Loss: {gain_loss:.2f}")
    print(f"Gain/Loss Percentage: {percentage:.2f}%")


total_gain_loss = total_market_value - total_investment

print("\n" + "=" * 50)
print("TOTAL PORTFOLIO PERFORMANCE")
print("=" * 50)

print(f"Total Investment: {total_investment:.2f}")
print(f"Total Market Value: {total_market_value:.2f}")
print(f"Total Gain/Loss: {total_gain_loss:.2f}")

if total_investment > 0:
    total_percentage = (total_gain_loss / total_investment) * 100
    print(f"Overall Return: {total_percentage:.2f}%")


# Save portfolio results to CSV
filename = "portfolio_summary.csv"

with open(filename, "w", newline="") as file:
    fieldnames = [
        "Ticker", "Buy Price", "Current Price", "Quantity",
        "Investment", "Market Value", "Gain/Loss",
        "Gain/Loss (%)"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print(f"\nPortfolio report saved to {filename}")
print("Report generated:", datetime.now().strftime("%d-%m-%Y %H:%M"))
print("\nThank you for using the Portfolio Tracker!")
