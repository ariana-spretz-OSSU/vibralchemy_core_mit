# Write the class according to the specifications below:
class Circle():
    def __init__(self, radius):
        """ Initializes self with radius 
        """
        self.radius = radius
        self.pi = 3.14

    def get_radius(self):
        """ Returns the radius of self 
        """
        return self.radius

    def __add__(self, c):
        """ c is a Circle object
        Returns a new Circle object whose radius is
        the sum of self and c's radius 
        """
        return Circle(c.radius + self.radius)

    def __str__(self):
        """ A Circle's string representation is the radius 
        """
        return str(self.radius)

c1 = Circle(4)
c2 = Circle(6)

print(c1)          # Output: 4

c3 = c1 + c2
print(c3)          # Output: 10
print(type(c3))    # Output: <class '__main__.Circle'>
