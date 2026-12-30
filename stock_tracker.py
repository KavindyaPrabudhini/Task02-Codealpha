
# CodeAlpha - Stock Portfolio Tracker

import csv

# Step 1: Define stock prices using a dictionary

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 170,
    "AMZN": 190
}


# Step 2: Create an empty dictionary for the portfolio

portfolio = {}


# Step 3: Display available stocks

print("======================================")
print("       STOCK PORTFOLIO TRACKER")
print("======================================")

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")


# Step 4: Get stock information from the user

while True:

    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper().strip()

    # Stop entering stocks
    if stock == "DONE":
        break

    # Check whether the stock exists
    if stock not in stock_prices:
        print("Invalid stock symbol! Please try again.")
        continue

    # Get the quantity
    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid whole number.")
        continue

    # Add the quantity to the portfolio
    portfolio[stock] = portfolio.get(stock, 0) + quantity

    print(f"{quantity} shares of {stock} added successfully!")


# Step 5: Calculate the total investment

total_investment = 0

print("\n======================================")
print("          PORTFOLIO SUMMARY")
print("======================================")

print(f"{'Stock':<10}{'Quantity':<12}{'Price':<12}{'Total'}")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]

    investment = price * quantity

    total_investment += investment

    print(f"{stock:<10}{quantity:<12}${price:<11}${investment}")


# Step 6: Display the total investment

print("--------------------------------------")
print(f"Total Investment: ${total_investment}")


# Step 7: Save portfolio details in a CSV file

with open("portfolio.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["Stock", "Quantity", "Price", "Investment"])

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]

        investment = price * quantity

        writer.writerow([stock, quantity, price, investment])

    writer.writerow(["", "", "Total", total_investment])


print("\nPortfolio details saved successfully!")
print("File name: portfolio.csv")
print("\nThank you for using Stock Portfolio Tracker!")
