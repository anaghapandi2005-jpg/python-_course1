class Battery:
    def __init__(self, size=70):
        self.size = size

    def describe_battery(self):
        print(f"Battery size: {self.size}-kWh")

    def get_range(self,size):
        if self.size == 70:
            range_km = 350
        elif self.size == 85:
            range_km = 450
        print(f"This car can go about {range_km} km on a full charge.")