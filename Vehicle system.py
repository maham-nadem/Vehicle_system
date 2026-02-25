# Parent Class
class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def start(self):
        print(f"{self.brand} vehicle is starting...")

    def stop(self):
        print(f"{self.brand} vehicle is stopping...")


# Child Class: Car
class Car(Vehicle):
    def __init__(self, brand, speed, fuel_type):
        super().__init__(brand, speed)
        self.fuel_type = fuel_type

    def show_fuel_type(self):
        print(f"{self.brand} car uses {self.fuel_type} fuel.")


# Child Class: Bike
class Bike(Vehicle):
    def __init__(self, brand, speed, engine_capacity):
        super().__init__(brand, speed)
        self.engine_capacity = engine_capacity

    def show_engine(self):
        print(f"{self.brand} bike engine capacity is {self.engine_capacity}cc.")


# Child Class: Truck
class Truck(Vehicle):
    def __init__(self, brand, speed, load_capacity):
        super().__init__(brand, speed)
        self.load_capacity = load_capacity

    def show_load_capacity(self):
        print(f"{self.brand} truck load capacity is {self.load_capacity} tons.")


# Creating Objects
car1 = Car("Toyota", 180, "Petrol")
bike1 = Bike("Honda", 120, 150)
truck1 = Truck("Volvo", 100, 20)

# Using Methods
car1.start()
car1.show_fuel_type()
car1.stop()

bike1.start()
bike1.show_engine()
bike1.stop()

truck1.start()
truck1.show_load_capacity()
truck1.stop()