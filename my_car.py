from car  import Car
from electric import ElectricCar
from battery import Battery

my_car=Car("tesla","ev",2025)
print(my_car.brand)
print(my_car.model)
print(my_car.year)
print()
my_cars=ElectricCar("tesla","ev",2025)
my_cars.describe_car()
my_cars.drive(30)
my_cars.battery_size.describe_battery()




