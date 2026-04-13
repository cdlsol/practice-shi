
class BankAccount:
    owner: str 
    balance: float = 0

    def __init__(self, owner, balance = 0) -> None:
        self.owner = owner
        self.balance = balance 

    def deposit(self, amount: float) -> float:
        self.balance += amount
        return self.balance
    
    def withdraw(self, amount: float) -> float:
        if amount == 0 or amount >= self.balance:
            raise ValueError()
        self.balance -= amount
        return self.balance

    def display_balance(self) -> None:
        print(self.balance)

    def display_account_owner(self) -> None:
        print(self.owner)    

if __name__ == "__main__":

    account = BankAccount("Carlos")
    account.display_account_owner()
    account.deposit(200)
    account.display_balance()
    account.withdraw(80)
    account.display_balance()

    account2 = BankAccount("Mike", 1000)
    account2.display_account_owner()
    account2.display_balance()
    account2.withdraw(700)
    account2.display_balance()
    account2.deposit(500)