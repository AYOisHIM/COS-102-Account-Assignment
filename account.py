class Account:
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"${amount} has been deposited into your account")
        else:
            print(f"Amount to be deposited must be positive")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"${amount} has been withdrawn from your account, Your new balance is {self.__balance}.")
        else:
            print(f"Insufficient funds, go and get more money.")

    def get_balance(self):
        return self.__balance


