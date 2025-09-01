class Car:
    """Represents a car."""
    def move(self):
        print("Driving on the road!")

class Plane:
    """Represents a plane."""
    def move(self):
        print("Flying through the Cloud!")

class Boat:
    """Represents a boat."""
    def move(self):
        print("Sailing on the water!")

def make_it_move(vehicle):
    """A function that takes a vehicle object and calls its move() method."""
    vehicle.move()

# Create instances of the vehicles
my_car = Car()
my_plane = Plane()
my_boat = Boat()

# Call the function with each different object
make_it_move(my_car)
make_it_move(my_plane)
make_it_move(my_boat)