# Assignment 1: Design Your Own Class

# Parent class
class Superhero:
    def __init__(self, name, power, strength):
        self.name = name
        self.power = power
        self.strength = strength

    def display_info(self):
        print(f"Superhero: {self.name}")
        print(f"Power: {self.power}")
        print(f"Strength Level: {self.strength}")

    def use_power(self):
        print(f"{self.name} uses {self.power}!")

# Child class inheriting from Superhero
class FlyingHero(Superhero):
    def __init__(self, name, power, strength, flight_speed):
        super().__init__(name, power, strength)  # Call parent constructor
        self.flight_speed = flight_speed

    def display_info(self):
        super().display_info()
        print(f"Flight Speed: {self.flight_speed} km/h")

    def fly(self):
        print(f"{self.name} is flying at {self.flight_speed} km/h!")


# Creating objects
hero1 = Superhero("WonderFlash", "Super Speed", 95)
hero2 = FlyingHero("SkyStorm", "Lightning Control", 90, 500)

# Using methods
hero1.display_info()
hero1.use_power()

print("\n--- Inherited Class ---")
hero2.display_info()
hero2.use_power()
hero2.fly()

