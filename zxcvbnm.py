# Stock Portfolio Tracker

# Hardcoded stock prices (you can add more if you like)
stock_prices = {
    "APPLE": 180,
    "TESLA": 250,
    "GOOGle": 140,
    "MSFT": 320
}

def stock_tracker():
    print("📈 Welcome to the Stock Portfolio Tracker 📉")
    total_investment = 0
    portfolio = {}

    while True:
        stock = input("Enter stock symbol (or type 'done' to finish): ").upper()

        if stock == "DONE":
            break
        elif stock in stock_prices:
            qty = int(input(f"Enter quantity of {stock}: "))
            investment = qty * stock_prices[stock]
            portfolio[stock] = portfolio.get(stock, 0) + investment
            total_investment += investment
            print(f"Added: {qty} shares of {stock} worth ${investment}")
        else:
            print("⚠️ Stock not found in price list.")

    print("\n--- Portfolio Summary ---")
    for stock, value in portfolio.items():
        print(f"{stock}: ${value}")
    print(f"Total Investment Value: ${total_investment}")

    # Optional: Save results to file
    save = input("Do you want to save the portfolio to a file? (yes/no): ").lower()
    if save == "yes":
        with open("portfolio.txt", "w") as f:
            f.write("--- Portfolio Summary ---\n")
            for stock, value in portfolio.items():
                f.write(f"{stock}: ${value}\n")
            f.write(f"Total Investment Value: ${total_investment}\n")
        print("✅ Portfolio saved to portfolio.txt")

# Run the tracker
stock_tracker()
