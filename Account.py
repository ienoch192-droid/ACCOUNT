class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance


    def deposit(self, amount):
        """Base withdraw method can be overwitten by the subclasses"""
        if amount > 0:
            self.__balance += amount
            print(f"Deposit of {amount} successful. New balance: {self.__balance}")
        else:
            print("deposit amount must be positive")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"withdrawal of {amount} succesful.  New balance: {self.__balance}")
        else:
            print("invalid withdrawal amount or insufficient funds.")
    def get_balance(self):
        return self.__balance

