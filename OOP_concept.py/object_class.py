class car:
    def __init__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=year
    def display_details(self):
        print(f"car:{self.brand} {self.model},Year:{self.year}")

my_car=car("Toyota","corolla",2020)
your_car=car("Honda","civic",2019)

my_car.display_details()
your_car.display_details()
