class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Funds")
        else:
            self.balance -= amount
            print(self.balance)

line = input().split()
initial_balance = int(line[0])
withdrawal_amount = int(line[1])

acc = Account("User", initial_balance)

acc.withdraw(withdrawal_amount)