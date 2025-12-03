class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.odometer =100

    def describe_car(self):
        print( f"{self.year} {self.brand} {self.model}")

    def drive(self, km):
        self.odometer += km
        print(f"Driving {km} km... Odometer: {self.odometer}")


