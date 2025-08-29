# Activity 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        pass  # placeholder method

class Car(Vehicle):
    def move(self):
        print("Car is Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Plane is Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Boat is Sailing ⛵")

# Create objects
vehicles = [Car(), Plane(), Boat()]

# Loop through and call move() polymorphically
for v in vehicles:
    v.move()