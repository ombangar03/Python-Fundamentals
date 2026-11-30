# Project: Bank Management System

"""1. What are we building?
Our system will support:
1. Creating a bank account.
2. Checking account balance.
3. Depositing money.
4. Withdrawing money.
5. Displaying account details."""


# Step 1 — Create the BankAccount class
# Requirements
# Create a class called BankAccount.

# The constructor should accept:
# - account_holder
# - account_number
# - balance

from abc import ABC, abstractmethod

class BankAccount(ABC):

    @abstractmethod
    def account_type(self):
        pass

    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.__account_number = account_number
        self.__balance = balance
        self.__transaction = []

    def display_details(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.__account_number)
        print("Balance:", self.__balance)


    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.__transaction.append(f"Deposited: {amount}")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount > 0:
            if self.__balance >= amount:
                self.__balance -= amount
                self.__transaction.append(f"Withdrawn: {amount}")      
                # return self.__balance
            
            else:
                print("Insufficient Balance.")
        
        else:
            print("Invalid withdrawal amount.")

    def get_balance(self):
        return self.__balance

    def show_transaction(self):
        for transaction in self.__transaction:
            print(transaction)

    def _deduct_amount(self, amount):
        self.__balance -= amount
        self.__transaction.append(f"Withdrawn: {amount}")


class SavingsAccount(BankAccount):

    def __init__(self, account_holder, account_number, balance, minimum_balance):
        super().__init__(account_holder, account_number, balance)
        self.minimum_balance = minimum_balance
    
    def  withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount")
        
        elif self.get_balance() - amount >= self.minimum_balance:
             self._deduct_amount(amount)

        else:
            print("Minimum balance requirement not maintained.")

    def account_type(self):
        print("Savings Account")



class CurrentAccount(BankAccount):
    def __init__(self, account_holder, account_number, balance):
        super().__init__(account_holder, account_number, balance)
        self.overdraft_limit = 10000

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")

        elif self.get_balance() - amount >= -self.overdraft_limit:
            self._deduct_amount(amount)
        else:
            print("Withdrawal limit exceeded")  

    def account_type(self):
        print("Current Account")    


savings = SavingsAccount("Om", 123456, 20000, 5000)
savings.deposit(2000)
savings.withdraw(18000)
savings.display_details()
savings.show_transaction()




current = CurrentAccount("Rahul", 789012, 10000)
current.withdraw(18000)
current.display_details()
# current.withdraw(35000)


# current.show_transaction()
# accounts = [savings, current]

# for account in accounts: 
#     account.account_type()
#     account.display_details()
#     account.show_transaction()
#     print("-------------------------------")
      #Same method name, different behaviour depending on the object. That's polymorphism.


"""Why did we use self._deduct_amount(amount) instead of 
directly writing self.__balance -= amount inside CurrentAccount?


We declared __balance as a private variable in BankAccount.

Because of name mangling, Python internally stores it as _BankAccount__balance. 
So directly accessing self.__balance inside CurrentAccount won't work as expected.
"""