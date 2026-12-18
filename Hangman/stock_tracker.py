import csv


STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 175,
    "AMZN": 190,
}


def collect_investments():
    investments = []

    while True:
        symbol = input("Enter a stock symbol (or press Enter to finish): ").strip().upper()
        if not symbol:
            break

        if symbol not in STOCK_PRICES:
            print("That stock is not in the price list. Try one of the listed symbols.")
            continue

        try:
            quantity = int(input(f"How many shares of {symbol}? "))
        except ValueError:
            print("Please enter a whole number of shares.")
            continue

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        investments.append((symbol, quantity, STOCK_PRICES[symbol]))

    return investments


def calculate_total(investments):
    return sum(quantity * price for _, quantity, price in investments)


def display_summary(investments, total):
    print("\nInvestment Summary")
    for symbol, quantity, price in investments:
        value = quantity * price
        print(f"{symbol}: {quantity} shares x ${price:.2f} = ${value:.2f}")
    print(f"Total investment: ${total:.2f}")


def save_summary(investments, total, filename="investment_summary.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Stock", "Quantity", "Price per share", "Investment value"])
        for symbol, quantity, price in investments:
            writer.writerow([symbol, quantity, f"{price:.2f}", f"{quantity * price:.2f}"])
        writer.writerow(["", "", "Total investment", f"{total:.2f}"])


def main():
    print("Stock Tracker")
    print("Available stocks:")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price:.2f} per share")

    investments = collect_investments()
    if not investments:
        print("No investments entered.")
        return

    total = calculate_total(investments)
    display_summary(investments, total)

    save_choice = input("Save this summary to investment_summary.csv? (y/n): ").strip().lower()
    if save_choice == "y":
        save_summary(investments, total)
        print("Summary saved to investment_summary.csv.")


if __name__ == "__main__":
    main()
