#Write the class according to the specifications below:
import math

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
     
    def set_radius(self, radius):
        """ radius is a number
        Changes the radius of self to radius 
        """
        self.radius = radius
     
    def get_area(self):
        """ Returns the area of self using pi = 3.14 
        """
        self.area = self.pi * (self.radius ** 2) 
        return self.area
     
    def equal(self, c):
        """ c is a Circle object
        Returns True if self and c have the same radius value 
        """
        return self.radius == c.radius
 
    def bigger(self, c):
        """ c is a Circle object
        Returns self or c, the Circle object with the bigger radius 
        """
        if self.radius > c.radius:
            return self
        else:
            return c

circle1 = Circle(5)
circle2 = Circle(10)

print("Initial Radio circle1:", circle1.get_radius()) # Output: Initial Radio circle1: 5
print("Área circle1:", circle1.get_area()) # Output: Área circle1: 78.5

circle1.set_radius(7)
print("New radius circle1:", circle1.get_radius()) # Output: New radius circle1: 7
print("New area circle1:", circle1.get_area()) # Output: New area circle1: 153.86

print("¿Are equals?:", circle1.equal(circle2)) # Output: ¿Are equals?: False

bigger = circle1.bigger(circle2)
print("The radius of the bigger circle is:", bigger.get_radius()) # Output: The radius of the bigger circle is: 10


