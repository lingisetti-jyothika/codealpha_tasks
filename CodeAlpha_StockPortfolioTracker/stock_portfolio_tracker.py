# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 175,
    "MSFT": 420
}

portfolio = {}
total_investment = 0

print("Available stocks:")
print("AAPL: $180, TSLA: $250, GOOGL: $140, AMZN: $175, MSFT: $420")

# Loop to get user input
while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()
    
    if stock == "DONE":
        break
        
    # Check if stock exists
    if stock in stock_prices:
        qty = int(input("Enter quantity: "))
        
        # Add quantity to portfolio
        if stock in portfolio:
            portfolio[stock] = portfolio[stock] + qty
        else:
            portfolio[stock] = qty
    else:
        print("Invalid stock symbol. Please try again.")

print("\n--- PORTFOLIO SUMMARY ---")

# Calculate total cost
for stock in portfolio:
    qty = portfolio[stock]
    price = stock_prices[stock]
    cost = qty * price
    total_investment = total_investment + cost
    print(stock + ": " + str(qty) + " shares x $" + str(price) + " = $" + str(cost))

print("Total Investment Value: $" + str(total_investment))

# Save to file
save = input("\nDo you want to save to a text file? (yes/no): ").lower()

if save == "yes":
    file = open("portfolio.txt", "w")
    file.write("--- PORTFOLIO SUMMARY ---\n")
    for stock in portfolio:
        qty = portfolio[stock]
        price = stock_prices[stock]
        cost = qty * price
        file.write(stock + ": " + str(qty) + " shares x $" + str(price) + " = $" + str(cost) + "\n")
    file.write("Total Investment Value: $" + str(total_investment) + "\n")
    file.close()
    print("Saved to portfolio.txt!")
    