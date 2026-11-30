"""Question 5 of 5 — OOP Integration Challenge
Let's combine multiple OOP concepts.

Create a class called BankAccount with:
1. A constructor accepting account_holder and balance.
2. Make balance private.
3. A deposit(amount) method.
4. A get_balance() method.
Then create a child class called SavingsAccount:
1. Inherit from BankAccount.
2. Add a minimum_balance attribute.
3. Override withdraw(amount).
4. Withdrawal should succeed only if the remaining balance is at least the minimum balance.
Test:"""

class BankAccount:
    def __init__(self, account_holder, balance):
        self.accound_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Invalid Deposit Amount")

    def get_balance(self):
        return self.__balance

    def withdraw(self, amount):
        self.__balance -= amount

    def _deduct_amount(self, amount):
        self.__balance -= amount


class SavingsAccount(BankAccount):

    def __init__(self, account_holder, balance, minimum_balance):
        super().__init__(account_holder, balance)
        self.minimum_balance = minimum_balance

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Withdrawl Amount")
        
        elif self.get_balance() - amount >= self.minimum_balance:
            self._deduct_amount(amount)
        
        else:
            print("Minimum balance requirement not maintained")
    
    # def get_balance(self):
    #     return self.get_balance()
    

account = SavingsAccount("Om", 20000, 5000)

account.deposit(5000)
account.withdraw(15000)

print(account.get_balance())