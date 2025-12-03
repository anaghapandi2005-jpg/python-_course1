from car import Car
from battery import Battery
class ElectricCar(Car):
    def __init__(self, brand, model, year):
        super().__init__(brand, model, year)
        self.battery_size =Battery()
    def drive(self, km):  
        self.odometer += km
        print(f"Silent electric driving for {km} km... Odometer: {self.odometer}")
