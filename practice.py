import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other_point):
        return math.sqrt((self.x - other_point.x)**2 + (self.y - other_point.y)**2)


# Example usage
p1 = Point(3, 4)
p2 = Point(7, 1)

print("Distance:", p1.distance(p2))
