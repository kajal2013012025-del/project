class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def show(self):
        print(self.balance)


acc = BankAccount("Kajal", 10000)

acc.deposit(5000)

acc.show()