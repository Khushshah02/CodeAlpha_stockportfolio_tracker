print("------------------------------Welcome to the stock portfolio tracker!------------------------------")
investment=[]
while True:
    print("1: View Portfolio")
    print("2: Invest in a Stock")
    print("3: Exit")
    choice=input("Enter your choice:\n")

    if choice=="2":
        stocks_price={
            "RELIANCE": "₹1,350.50",
            "TCS": "₹2,284.20",
            "HDFCBANK": "₹758.65",
            "BHARTIARTL": "₹1,852.20",
            "ICICIBANK": "₹1,272.70"
        }
        print("Here are some popular stocks and their current prices:")
        for stock,price in stocks_price.items():
            print(f"{stock}: {price}")
        
        stock_invest=input("Enter the name of the stock you want to invest in:").upper()
        stock_quantity=int(input("Enter the number of stocks you want to buy:"))
        calculate=float(stocks_price[stock_invest].replace("₹", "").replace(",", "")) * stock_quantity
        option=input(f"Are you sure you want to invest in {stock_invest} for {calculate} rupees?")
        
        if option.lower()=="yes":

            print("Congratulations! You have successfully invested in",stock_invest,"for",calculate,"rupees.")
            investment.append((stock_invest, stock_quantity, calculate))
        
        else:
            print("Investment cancelled. Please review your choices and try again.")
            pass
    
    elif choice=="3":
        print("Thank you for using the stock portfolio tracker. Goodbye!")
        break

    elif choice=="1":
        if not investment:
            print("Your portfolio is currently empty.")
        else:
            print("Your Portfolio:")
            for stock, quantity, total in investment:
                print(f"{stock}: {quantity} shares, Total Investment: ₹{total:.2f}")
    
    else:
        print("Invalid choice. Please try again.")