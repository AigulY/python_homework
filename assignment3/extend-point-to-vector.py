# Task 5: Extending a Class
import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # methods for equality
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # methods for string representation
    def __str__(self):
        return f"Point({self.x}, {self.y})"

    # methods for Euclidian distance to another point.
    def distance_to(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)


class Vector(Point):
    # overrides the string representation
    def __str__(self):
        return f"Vector<{self.x}, {self.y}>"

    # Override the + operator 
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)


# Print results which demonstrate all of the classes and methods
p1 = Point(1, 2)
p2 = Point(4, 6)

print(p1)
print(p2)
print("Points equal:", p1 == p2)
print("Distance between points:", p1.distance_to(p2))

v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(v1)
print(v2)

v3 = v1 + v2
print("Vector addition result:", v3)
