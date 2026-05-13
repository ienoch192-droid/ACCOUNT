from Account import Account

class Savings(Account):
    def _init__(self, owner, balance=0,interest_rate=0.02, withdrawal_limit = 100):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate  #  Example interest rate
        self.withdrawal_limit = withdrawal_limit


    def apply_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Interest of ${interest} applied. New balance: {self.get_balance()}")

    def withdraw(self, amount):
        if amount < self.withdrawal_imit:
            if 0 < amount <= self.get_balance():
                print(f"withdraw ${amount}. remaining balance is ${self.get_balance()}")
                self.set_balance(float(amount))
            else:
                print("insufficient funds")
        else:
            print("withdrawwal limit reached")


print("---savings Account---")
Savings = Savings("Bernard", 20000)
print(f"Initial balance:{Savings.get_balance()}")
Savings.deposit(500)
Savings.withdraw(2200)
Savings.apply_interest()