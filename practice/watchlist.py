stock_watchlist = [ {"company_name" : "INFOSYS", "price_stock" : 1500, "exchange" : "NSE"}, {"company_name" : "TCS", "price_stock" : 3500, "exchange" : "NSE"}, {"company_name" : "WIPRO", "price_stock" : 500, "exchange" : "NSE"}]

while True: 
    print("1. ADD STOCK")
    print("2. REMOVE STOCK") 

    operation = input("enter the operation:").strip().upper()
    if operation not in ["ADD STOCK","REMOVE STOCK"]:
        print("invalid operation, please enter a valid operation")
        continue
        
    company_name = input("enter the company name:").strip().upper()
    if company_name == "EXIT":
        print("exiting wealthly watchlist")
        break

    found = False
    for i in range(len(stock_watchlist)):
        if stock_watchlist[i]["company_name"] == company_name:
            print(" ")
            print(stock_watchlist[i])
            found = True
            if operation == "REMOVE STOCK":
                stock_watchlist.remove(stock_watchlist[i])
                print("stock removed from wealthly watchlist")
                break
          
    if operation == "ADD STOCK":        
        if not found: 
            price_stock = int(input("enter the price stock:"))
            exchange = input("enter the exchange name:").strip().upper()
            stock_watchlist.append({"company_name" : company_name, "price_stock" : price_stock, "exchange" : exchange})
            print("stock added to watchlist")
        else:
            print("stock already exists in the watchlist")
    elif operation == "REMOVE STOCK":
        if not found:
            print("stock not found in the watchlist")           




