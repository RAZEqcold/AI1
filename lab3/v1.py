class BankAccount:
    accounts_quantity = 0
    MIN_BALANCE = 100
    def __init__(self, account_number, initial_balance):
        self.account_number = account_number
        self.balance = initial_balance
        BankAccount.accounts_quantity += 1
    def __del__(self, account_number, initial_balance):
         self.account_number = account_number
         BankAccount.accounts_quantity -= 1
    def __deposit(self, amount):
        self.balance += amount
        return True
    def __withdraw(self, amount):
        if self.balance - amount < BankAccount.MIN_BALANCE:
            print("Операция отклонена")
            return False
        self.balance -= amount
        return True
    def check_balance(self):
        return self.balance
account = BankAccount("12345", 500)
account.deposit(200)
print(account.check_balance())
account.withdraw(650)
print(account.check_balance())