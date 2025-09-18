class car:
    def __init__(self,make,model,year,color):
        self.make= make
        self.model= model
        self.year = year
        self.color = color

    def display_info(self):
        print(f"Car Information:")
        print(f"Make:{self.make}")
        print(f"Model:{self.model}")
        print(f"YEar:{self.year}")
        print(f"Color:{self.color}")

c1= car("Suzuki","Swift", 2023,"white")
c1.display_info()