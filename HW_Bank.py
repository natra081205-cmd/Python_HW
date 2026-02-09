class Bank:
    #constructor
    def __init__(self,name):
        self.name = "Nat"
        self.__secret = "2005"
        self.__balance =500
    def displayBalance(self,name ,secret):
        if name == self.name and secret == self.__secret:
            print("Your remai baland is :",self.__balance)
        else:
            print("Invalid")
    def Deposit(self,name,secret,amount):
        if name == self.name and secret== self.__secret:
            self.__balance += amount
            print("Deposit successful")
            print("Remaing balance:",self.__balance)
        else:
            print("Invalide ")   
    def withdraw(self,name,secret,amount):
        if name == self.name and secret == self.__secret:
            if amount <= self.__balance:
                self.__balance -= amount
                print("Withdraw successful")
                print("Remaining balance:",self.__balance)
            else:
                print("Invalid")
    def transfer(self,name,secret,amount,to_user):
        if name == self.name and secret == self.__secret:
            if amount <= self.__balance:
                self.__balance -=amount
                print(f'Transferred{amount}to {to_user}')
                print("Remaining balance:",self.__balance)
            else:
                print("Insufficient balance")
        else:
            print("Invalid")
    def payment(self,name,secret,amount,service):
        if name == self.name and secret == self.__secret:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Payment to {service}successful")
                print("Remaining balance:",self.__balance)
            else:
                print("Insufficient balace")
        else:
            print("Invalid")
    def __del(self):
        print("Bank is Exiting")





my_bank = Bank("Nat")

my_bank.displayBalance("Nat","2005")
my_bank.Deposit("Nat","2005",500)
my_bank.withdraw("Nat","2005",10)
my_bank.transfer("Nat","2005",20,"Vitey")
my_bank.payment("Nat","2005",40,"Payment")