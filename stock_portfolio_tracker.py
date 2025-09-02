# Stock Portfolio Tracker

# Hardcoded stock prices 
stock_prices = {
    "APPLE": 180,
    "TESLA": 250,
    "GOOGLE": 135,
    "AMAZON": 145,
    "MICROSOFT": 320
}

portfolio = {}  # to store user-input stocks and quantities
total_investment = 0

print("Welcome to Stock Portfolio Tracker ")
print("Available stocks and prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nPlease, Enter 'done' when you finish entering stocks.\n")

# Take user input for stock and quantity
while True:
    stock_name = input("Enter stock symbol (APPLE, TESLA, etc.): ").upper()
    if stock_name == "DONE":
        break
    if stock_name not in stock_prices:
        print("Stock not available. Please choose from the list.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    except ValueError:
        print("Please enter a valid number for quantity.")

# Calculate total investment
print("\nPortfolio Summary ")
for stock, qty in portfolio.items():
    investment = stock_prices[stock] * qty
    total_investment += investment
    print(f"{stock} - Quantity: {qty}, Value: ${investment}")

print(f"\nTotal Investment Value: ${total_investment}")

# Ask user if they want to save results
save_choice = input("\nDo you want to save the result in a file? (y/n): ").lower()

if save_choice == "y":
    file_type = input("Save as (txt/csv): ").lower()
    if file_type == "txt":
        with open("portfolio.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock} - Quantity: {qty}, Value: ${stock_prices[stock]*qty}\n")
            f.write(f"\nTotal Investment Value: ${total_investment}")
        print("Portfolio saved in portfolio.txt")
    elif file_type == "csv":
        import csv
        with open("portfolio.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Value"])
            for stock, qty in portfolio.items():
                writer.writerow([stock, qty, stock_prices[stock]*qty])
            writer.writerow(["Total", "", total_investment])
        print("Portfolio saved in portfolio.csv")
    else:
        print("Invalid file type. Skipping save.")
