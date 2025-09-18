class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def after(self, discount):
        self.price -= self.price * (discount / 100)

    def display(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Price after discount: ₹{self.price}")



b1 = Book("Mind Control", "Pravh", 500)
b1.after(10) 
b1.display()
