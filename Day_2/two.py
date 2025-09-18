class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance")

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Balance: ₹{self.balance}")



acc1 = Bank("Pravh", 1000)
acc1.deposit(500)
acc1.withdraw(300)
acc1.display_info()
