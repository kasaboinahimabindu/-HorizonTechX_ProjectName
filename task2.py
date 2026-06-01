# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300,
    "AMZN": 200
}

total_value = 0

# Number of stocks user wants to enter
n = int(input("Enter number of stocks: "))

for i in range(n):
    stock = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock in stock_prices:
        investment = stock_prices[stock] * quantity
        total_value += investment
        print(f"{stock} Investment Value = {investment}")
    else:
        print("Stock not found!")

print("Total Investment Value =", total_value)

# Save result to file (optional)
file = open("portfolio.txt", "w")
file.write("Total Investment Value = " + str(total_value))
file.close()

print("Result saved in portfolio.txt")