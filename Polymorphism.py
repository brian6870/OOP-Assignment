# Base class for all animals
class Animal:
    def move(self):
        pass

# Derived animal classes
class Dog(Animal):
    def move(self):
        return "Running on four legs! 🐕"

class Snake(Animal):
    def move(self):
        return "Slithering on the ground! 🐍"

class Bird(Animal):
    def move(self):
        return "Flying through the air! 🦅"

# Base class for all vehicles
class Vehicle:
    def move(self):
        pass

# Derived vehicle classes
class Car(Vehicle):
    def move(self):
        return "Driving on the road! 🚗"

class Boat(Vehicle):
    def move(self):
        return "Sailing on water! ⛵"

class Airplane(Vehicle):
    def move(self):
        return "Flying through the sky! ✈️"

# Function that demonstrates polymorphism
def show_movement(objects):
    for obj in objects:
        print(obj.move())

# Create instances of different animals and vehicles
animals = [Dog(), Snake(), Bird()]
vehicles = [Car(), Boat(), Airplane()]

print("🐾 Animal Movements 🐾")
show_movement(animals)

print("\n🚦 Vehicle Movements �")
show_movement(vehicles)