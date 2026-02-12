class Account:
    def __init__(self, no, name, bal):
        self.no = no
        self.name = name
        self.bal = bal

    def deposit(self, amt):
        self.bal = self.bal + amt
        print("Deposited")

    def withdraw(self, amt):
        if amt <= self.bal:
            self.bal = self.bal - amt
            print("Withdrawn")
        else:
            print("Less balance")

    def show(self):
        print(self.no, self.name, self.bal)
