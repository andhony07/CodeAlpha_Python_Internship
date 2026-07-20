# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 320,
    "AMZN": 140
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found!")
        continue

    quantity = int(input("Enter quantity: "))

    investment = stock_prices[stock] * quantity
    total_investment += investment

    print(f"Investment in {stock}: ${investment}")

print("\nTotal Investment Value: $", total_investment)

# Optional: Save the result to a text file
file = open("portfolio.txt", "w")
file.write("Total Investment Value: $" + str(total_investment))
file.close()

print("Portfolio saved to portfolio.txt")