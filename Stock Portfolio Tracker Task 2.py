# Stock Portfolio Tracker

# Dictionary for portfolio
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,   
    "MSFT": 300,
    "AMZN": 170
}

portfolio = {}

print("=== Stock Portfolio Tracker ===")
print("Enter your stocks and quantities. Type 'done' when finished.\n")

while True:
    stock = input("Enter stock ticker (e.g., AAPL): ").strip().upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print(f"Sorry, '{stock}' is not in the  list. Available: {', '.join(stock_prices.keys())}")
        continue
    
    try:
        quantity = int(input(f"Enter quantity for {stock}: "))
        if quantity <= 0:
            print("Quantity must be a positive integer.")
            continue
    except ValueError:
        print("Please enter a valid integer for quantity.")
        continue
    
    portfolio[stock] = portfolio.get(stock, 0) + quantity  # Allows adding more shares if entered twice
    print(f"Added {quantity} shares of {stock}.\n")

# Calculate and display results
if not portfolio:
    print("No stocks were entered. Exiting.")
else:
    total_value = 0
    print("\nYour Portfolio Summary:")
    print("-" * 50)
    print(f"{'Stock':<8} {'Quantity':<10} {'Price':<8} {'Value':<10}")
    print("-" * 50)
    
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = qty * price
        total_value += value
        print(f"{stock:<8} {qty:<10} ${price:<7} ${value:<10}")
    
    print("-" * 50)
    print(f"{'Total Investment Value':<26} ${total_value}")
    print("-" * 50)

    # Optional: Save to file
    save = input("\nDo you want to save the portfolio to a file? (yes/no): ").strip().lower()
    if save == "yes" or save == "y":
        filename = input("Enter filename (e.g., portfolio.txt or portfolio.csv): ").strip()
        if not filename:
            filename = "portfolio.txt"
        
        if filename.endswith(".csv"):
            with open(filename, "w") as f:
                f.write("Stock,Quantity,Price,Value\n")
                for stock, qty in portfolio.items():
                    price = stock_prices[stock]
                    value = qty * price
                    f.write(f"{stock},{qty},{price},{value}\n")
                f.write(f"Total,,,{total_value}\n")
            print(f"Portfolio saved to {filename} (CSV format).")
        else:
            with open(filename, "w") as f:
                f.write("Your Portfolio Summary:\n")
                f.write("-" * 50 + "\n")
                f.write(f"{'Stock':<8} {'Quantity':<10} {'Price':<8} {'Value':<10}\n")
                f.write("-" * 50 + "\n")
                for stock, qty in portfolio.items():
                    price = stock_prices[stock]
                    value = qty * price
                    f.write(f"{stock:<8} {qty:<10} ${price:<7} ${value:<10}\n")
                f.write("-" * 50 + "\n")
                f.write(f"{'Total Investment Value':<26} ${total_value}\n")
            print(f"Portfolio saved to {filename} (text format).")