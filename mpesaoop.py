class MpesaAccount:
    def __init__(self,name,phone,balance):
        self.name=name
        self.phone=phone
        self.balance=balance

    def deposit(self,x):
        self.balance +=x
        print("Deposited",x)
        print(f"Your balance is {self.balance}")

    def withdrawal(self,x):
        if x <=self.balance:
            self.balance-=x 
            print(f"Withdrawn {x}") 
            print(f"New balance is {self.balance}")  
        else:
            print("Insufficient balance")    

    def check_balance(self):
        print(f"Balance is {self.balance}")    


user1=MpesaAccount("Jason",254740414722,5000)
user1.check_balance()
user1.deposit(12000)
user1.withdrawal(20000)
user1.check_balance()

user2=MpesaAccount("Emily",254720212722,20000)
user2.check_balance()
user2.deposit(7000)
user2.withdrawal(12000)
user2.check_balance()

user3=MpesaAccount("Bryan",254723964621,3000)
user3.check_balance()
user3.deposit(4000)
user3.withdrawal(13000)
user3.check_balance()

user4=MpesaAccount("Bin Laden",254730313711,12000)
user4.check_balance()
user4.deposit(2000)
user4.withdrawal(6000)
user4.check_balance()


class MpesaAccount2:
    def __init__(self,name,phone,balance):
        self.name=name
        self.phone=phone
        self.balance=balance



