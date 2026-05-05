'''
Cinthya Calderon-Hernandez
CSMC 111
Spring 2026
Bank Account
'''

#Used ChatGPT
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError("Deposit must be greater than zero.")

            self.balance += amount
            print(f"Deposit successful. New balance: {self.balance}")

        except ValueError as error:
            print(f"Deposit error: {error}")

    def withdraw(self, amount):
        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError("Withdrawal must be greater than zero.")

            if amount > self.balance:
                print("Insufficient funds. Withdrawal denied.")
                return

            self.balance -= amount
            print(f"Withdrawal successful. New balance: {self.balance}")

        except ValueError as error:
            print(f"Withdrawal error: {error}")


# Create account
account = BankAccount("John Doe", 1000)

print(f"Account Holder: {account.account_holder}")

# Demonstrate transactions
account.deposit(200)
account.withdraw(300)

# Final balance
print(f"Final Balance: {account.balance}")