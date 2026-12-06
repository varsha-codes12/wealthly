class Stock:
    def __init__(self, company_name, stock_price, exchange):
        self.company_name = company_name
        self.stock_price = stock_price
        self.exchange = exchange
    def display(self):
        print(self.company_name, self.stock_price, self.exchange)
    def update_price(self,new_stock_price):
        self.stock_price = new_stock_price
        print("Updated price value : ",self.stock_price)
    def calculate_investment_value(self, quantity):
        investment_value = self.stock_price * quantity
        return investment_value
infosys = Stock("INFOSYS", 1500, "NSE")
tcs = Stock("TCS", 3500, "NSE")
wipro = Stock("WIPRO", 520, "NSE")
infosys.display()
tcs.display()
wipro.display()
print(" ")
infosys.update_price(1600)
print("investment value : ",tcs.calculate_investment_value(10))
print(" ")

class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
    def display_profile(self):   
        print(self.username, self.email)
        print(" ")
    def update_email(self, new_email):
        self.email = new_email 
        print("Updated email : ",self.email)   
details = User("varsha","abc345@gmail.com") 
details.display_profile() 
details.update_email("xyz987@gmail.com")
