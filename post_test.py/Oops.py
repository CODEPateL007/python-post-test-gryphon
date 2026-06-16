class BankAccount:
    def __init__(self):
        # Private variable balance
        self.__balance = 10000 

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: ${amount}. New Balance: ${self.__balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        elif amount > 0:
            self.__balance -= amount
            print(f"Withdrawn: ${amount}. New Balance: ${self.__balance}")
        else:
            print("Invalid withdrawal amount.")

    def get_balance(self):
        print(f"Current Balance: ${self.__balance}")

# Creating 2 objects
account1 = BankAccount()
account2 = BankAccount()

print("--- Account 1 ---")
account1.deposit(5000)
account1.withdraw(20000)
account1.withdraw(2000)
account1.get_balance()

print("\n--- Account 2 ---")
account2.deposit(1000)
account2.withdraw(500)
account2.get_balance()