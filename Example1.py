class Account:
    def __init__(self,balance):
        self.__balance = balance      #private

    def deposit(self,amount):
        self.__balance += amount

    def show_balance(self):
        print("Balance:",self.__balance)

#object creation
acc = Account(1000)
acc.deposit(500)
acc.show_balance()
