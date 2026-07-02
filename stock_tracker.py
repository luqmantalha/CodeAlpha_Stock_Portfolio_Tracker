from datetime import datetime

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 195,
    "NVDA": 130
}
def display_available_stocks():
    print("\nAvailable Stocks")
    print("-" * 35)

    for stock, price in STOCK_PRICES.items():
        print(f"{stock:<10} : ${price}")
    print("-" * 35)

def get_portfolio():
    portfolio = {}

    while True:
        stock = input("\nEnter Stock Symbol (or 'done' to finish): ").upper().strip()
        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print("Invalid stock symbol. Please choose from the available list.")
            continue
        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

        except ValueError:
            print("Please enter a valid integer.")
            continue
        portfolio[stock] = portfolio.get(stock, 0) + quantity
    return portfolio

def calculate_total(portfolio):
    total = 0
    print("\nPortfolio Summary")
    print("-" * 55)
    print(f"{'Stock':<10}{'Qty':<10}{'Price':<12}{'Value'}")
    print("-" * 55)

    for stock, quantity in portfolio.items():
        price = STOCK_PRICES[stock]
        value = price * quantity
        total += value
        print(f"{stock:<10}{quantity:<10}${price:<11}${value}")
    print("-" * 55)
    print(f"Total Investment Value : ${total}")

    return total

def save_to_file(portfolio, total):

    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Report\n")
        file.write("=" * 40 + "\n")
        file.write(f"Generated : {datetime.now()}\n\n")

        file.write(f"{'Stock':<10}{'Qty':<10}{'Price':<12}{'Value'}\n")
        file.write("-" * 40 + "\n")

        for stock, quantity in portfolio.items():
            price = STOCK_PRICES[stock]
            value = price * quantity
            file.write(
                f"{stock:<10}{quantity:<10}${price:<11}${value}\n"
            )
        file.write("-" * 40 + "\n")
        file.write(f"Total Investment : ${total}\n")

    print("\nPortfolio successfully saved to 'portfolio.txt'")

def main():
    print("=" * 50)
    print("        STOCK PORTFOLIO TRACKER")
    print("=" * 50)

    display_available_stocks()
    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks entered.")
        return
    total = calculate_total(portfolio)
    choice = input("\nDo you want to save the report? (y/n): ").lower()

    if choice == "y":
        save_to_file(portfolio, total)

    print("\nThank you for using Stock Portfolio Tracker.")


if __name__ == "__main__":
    main()