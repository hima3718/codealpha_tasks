def stock_portfolio_tracker():
    """
    A simple command-line tool to track the value of a stock portfolio.
    """
    # --- 1. Setup: Predefined Stock Prices ---
    # In a real application, this data would come from an API.
    stock_prices = {
        "AAPL": 180.50,
        "GOOGL": 175.70,
        "TSLA": 250.25,
        "MSFT": 450.90,
        "AMZN": 185.00,
        "NVDA": 130.15
    }
    
    # Dictionary to store the user's portfolio {ticker: quantity}.
    portfolio = {}
    total_investment_value = 0.0

    print("--- Stock Portfolio Tracker ---")
    print("Available stocks:", ", ".join(stock_prices.keys()))
    print("Type 'done' when you are finished entering stocks.")

    # --- 2. User Input Loop ---
    while True:
        # Get stock ticker from the user.
        ticker = input("\nEnter a stock ticker: ").upper()
        
        if ticker == 'DONE':
            break # Exit the loop if the user is finished.
        
        # Validate if the ticker exists in our price list.
        if ticker not in stock_prices:
            print(f"⚠️ Error: Stock ticker '{ticker}' not found. Please choose from the available list.")
            continue
            
        # Get the quantity from the user.
        try:
            quantity_str = input(f"Enter quantity for {ticker}: ")
            quantity = int(quantity_str)
            if quantity <= 0:
                print("⚠️ Error: Please enter a positive number for the quantity.")
                continue
        except ValueError:
            print("⚠️ Error: Invalid input. Please enter a whole number for the quantity.")
            continue
        
        # Add or update the stock in the user's portfolio.
        if ticker in portfolio:
            portfolio[ticker] += quantity
        else:
            portfolio[ticker] = quantity
            
        print(f"✅ Added {quantity} share(s) of {ticker} to your portfolio.")

    # --- 3. Calculation and Display ---
    if not portfolio:
        print("\nYour portfolio is empty. Exiting.")
        return

    print("\n" + "="*40)
    print("           Your Portfolio Summary")
    print("="*40)
    print(f"{'Ticker':<10}{'Quantity':>10}{'Price':>10}{'Value':>10}")
    print("-"*40)

    # Iterate through the user's portfolio to calculate values.
    for ticker, quantity in portfolio.items():
        price = stock_prices[ticker]
        value = quantity * price
        total_investment_value += value
        print(f"{ticker:<10}{quantity:>10}{price:>10.2f}{value:>10.2f}")

    print("-"*40)
    print(f"TOTAL PORTFOLIO VALUE: ${total_investment_value:,.2f}")
    print("="*40)

    # --- 4. Optional File Saving ---
    save_file = input("\nDo you want to save this summary to a file? (yes/no): ").lower()
    
    if save_file in ['yes', 'y']:
        try:
            with open("portfolio_summary.txt", "w") as file:
                file.write("--- Your Portfolio Summary ---\n")
                for ticker, quantity in portfolio.items():
                    price = stock_prices[ticker]
                    value = quantity * price
                    file.write(f"Stock: {ticker}, Quantity: {quantity}, Value: ${value:,.2f}\n")
                file.write("-" * 30 + "\n")
                file.write(f"TOTAL PORTFOLIO VALUE: ${total_investment_value:,.2f}\n")
            print("✅ Portfolio successfully saved to 'portfolio_summary.txt'")
        except IOError:
            print("❌ Error: Could not write to the file.")

# --- Run the main function ---
if __name__ == "__main__":
    stock_portfolio_tracker()
