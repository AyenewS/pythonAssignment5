# Assignment 1: Class Design

# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Subclass inheriting from Device
class Smartphone(Device):
    def __init__(self, brand, model, os, price):
        # Initialize parent attributes
        super().__init__(brand, model)
        self.os = os
        self.price = price

    # Methods
    def make_call(self, number):
        print(f"Calling {number} from {self.device_info()}...")

    def install_app(self, app_name):
        print(f"Installing {app_name} on {self.device_info()}")

    def phone_info(self):
        return f"{self.device_info()} | OS: {self.os}, Price: ${self.price}"


# implementation
phone1 = Smartphone("Apple", "iPhone 11", "iOS", 999)
print(phone1.phone_info())
phone1.make_call("+251920647850")
phone1.install_app("WhatsApp")

# Activity 2: Polymorphism Challenge
# Define parent class
class Car:
    def move(self):
        print("Driving")

# Define child class to inherit the parent class
class Plane:
    def move(self):
        print("Flying")

# Define anoth subclass to inherit the parent class
class Boat:
    def move(self):
        print("Sailing")


# Inheritance structure
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # Each prints its own version

