from account import Account

class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate = 0.05, withdrawal_limit = 100):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
        self.withdrawal_limit = withdrawal_limit
        self.__balance = balance
        
    def savingsbalance(self):
        return self.__balance

    
    def withdraw(self, amount):
        if 0 < amount <= self.withdrawal_limit :
            self.__balance -= amount
            print(f"${amount} has been withdrawn from your account, your balance is {self.__balance}")
        
        elif 0 < amount > self.__balance:
            print("Insufficient funds to be withdrawn from.")

        
        elif 0 < amount > self.withdrawal_limit: 
            print(f"${amount} is above your withdrawal limit, you cannot withdraw this amount.")

        else:
            print("Error during withdrawal.")

    def apply_interest(self):
        interest = self.savingsbalance() * self.interest_rate
        self.__balance += interest
        print(f"An interest of ${interest} has been deposited into your account, your new balance is {self.__balance}.")



        
      
            

        



print("--- Savings Account ---")
savings = SavingsAccount("Ayo",1000)
savings.apply_interest()
savings.withdraw(1000)
