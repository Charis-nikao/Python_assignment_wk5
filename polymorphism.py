# Parent class
class Vehicle:
    def move(self):
        print("This vehicle moves in its own way.")

# Child classes with different implementations of move()
class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing on the water 🚤")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling down the street 🚴")


# Creating objects
car = Car()
plane = Plane()
boat = Boat()
bicycle = Bicycle()

# Loop to demonstrate polymorphism
vehicles = [car, plane, boat, bicycle]

print("Vehicle Movements:\n")
for v in vehicles:
    v.move()
