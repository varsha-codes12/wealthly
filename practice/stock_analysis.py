def compare_stock_prices(company_name,previous_price,current_price):
    price_difference = current_price-previous_price
    if previous_price < current_price:
        status = "price increased"
    elif previous_price > current_price:
        status = "price decreased"
    else:
        status = "price remained the same"
    return price_difference,status 
for i in range(1,4):
    if i == 1:
        difference , status = compare_stock_prices('Infosys',1450,1500) 
        print(" ")  
        print("company name : Infosys")
        print("Previous price : 1450")
        print("current price : 1500")
        print("price difference: ",difference) 
        print("status: ",status) 
    elif i == 2:    
        difference , status = compare_stock_prices('TCS',3600,3500)
        print(" ") 
        print("company name : TCS")
        print("Previous price : 3600")
        print("current price : 3500")
        print("price difference: ",difference) 
        print("status: ",status) 
    else:
        difference , status = compare_stock_prices('Wipro',480,520)
        print(" ") 
        print("company name : Wipro")
        print("Previous price : 480")
        print("current price : 520")
        print("price difference: ",difference) 
        print("status: ",status) 
            

