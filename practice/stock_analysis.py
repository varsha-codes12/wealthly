# company_name1 = "Infosys"
# previous_price1 = 1450
# current_price1 = 1500
# if previous_price1 < current_price1:
#     print(f"{company_name1} price increased")
# elif previous_price1 > current_price1: 
#     print(f"{company_name1} price decreased")
# else:
#     print(f"{company_name1} remained the same")  

# company_name2 = "TCS"
# previous_price2 = 3600
# current_price2 = 3500
# if previous_price2 < current_price2:
#     print(f"{company_name2} price increased")
# elif previous_price2 > current_price2: 
#     print(f"{company_name2} price decreased")
# else:
#     print(f"{company_name2} remained the same")  

# company_name3 = "Wipro"
# previous_price3 = 480
# current_price3 = 520
# if previous_price3 < current_price3:
#     print(f"{company_name3} price increased")
# elif previous_price3 > current_price3: 
#     print(f"{company_name3} price decreased")
# else:
#     print(f"{company_name3} remained the same")      

# def compare_stock_prices(company_name,previous_price,current_price):
#     price_difference = current_price - previous_price
#     if previous_price < current_price:
#         print("status : price increased")
#     elif previous_price > current_price:
#         print("status : price decreased")
#     else:
#         print("status : price remained the same")
     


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
            

