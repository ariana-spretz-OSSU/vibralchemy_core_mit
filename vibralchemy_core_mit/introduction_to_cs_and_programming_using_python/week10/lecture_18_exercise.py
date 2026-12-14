############## YOU TRY IT #######################
# Add code to the init method to check that 
# * the type of center is a Coordinate obj and 
# * the type of radius is an int. 
# If either are not these types, raise a ValueError.
class Circle(object):
    def __init__(self, center, radius):        
        if isinstance(center, Coordinate) and isinstance(radius, int):
            self.center = center
            self.radius = radius
        else:
            raise ValueError("Center must be Coordinate and radius must be int.")
        

center = Coordinate(2, 2)
my_circle = Circle(center, 2)   # Output: no error

my_circle = Circle(2, 2)    # Output: raises ValueError
my_circle = Circle(center, 'two')  # Output: raises ValueError

########### YOU TRY IT ##################
# Implement the missing get_inverse and invert methods below
class SimpleFraction(object):
    """ A number represented as a fraction 
    """
    def __init__(self, num, denom):
        """ num and denom are integers 
        """
        self.num = num
        self.denom = denom
    def get_inverse(self):
        """ Returns a float representing 1/self 
        """
        return 1 / (self.num/self.denom)
        
    def invert(self):
        """ Sets self's numerator to its denominator and vice versa.
            Returns None. 
        """
        self.num = self.denom
        self.denom = self.num
        
        
f1 = SimpleFraction(3,4)
print(f1.num, f1.denom)   # Output: 3 4 
print(f1.get_inverse())   # Output: 1.33333333 (note this one returns value)
f1.invert()               # acts on data attributes internally, no return
print(f1.num, f1.denom)   # Output: 4 3 


#########################################
############## YOU TRY IT #####################
# Modify the str method to represent the Fraction as just the 
# numerator, when the denominator is 1. Otherwise its representation 
# is the numerator then a / then the denominator, as before
class Fraction(object):
    """ A number represented as a fraction """
    def __init__(self, num, denom):
        """ num and denom are integers """
        self.num = num
        self.denom = denom
    def __str__(self):
        """ Returns a string representation of self """
        if self.denom == 1:
            return str(self.num)
        else:
            return str(self.num) + "/" + str(self.denom)

 
a = Fraction(1,4)
b = Fraction(3,1)
print(a)     # Output: 1/4
print(b)     # Output: 3

#######################################################

################ YOU TRY IT ############################
class Fraction(object):
    def __init__(self, num, denom):
        """ num and denom are integers """
        self.num = num
        self.denom = denom
        
    def reduce(self):
        def gcd(n, d):
            while d != 0:
                (d, n) = (n % d, d)
            return n
            
        if self.denom == 0:
            return None
        elif self.denom == 1:
            return Fraction(self.num, self.denom)
        else:
            greatest_common_divisor = gcd(self.num, self.denom)
            top = int(self.num / greatest_common_divisor)
            bottom = int(self.denom / greatest_common_divisor)
            return Fraction(top, bottom)
            
    def __str__(self):
        """ Returns a string representation of self """
        return str(self.num) + "/" + str(self.denom)
    
f1 = Fraction(5, 1)
f1r = f1.reduce()
print(f1r)          # Output: 5/1
print(type(f1r))    # Output: <class '__main__.Fraction'>


####################################################

###########################################################
############### AT HOME ####################
###########################################################
#Question 1.
# Add a method to the Circle class that allows you to print a Circle object
# (you decide how to best represent it!)
class Circle(object):
    def __init__(self, center, radius):        
        if isinstance(center, Coordinate) and isinstance(radius, int):
            self.center = center
            self.radius = radius
        else:
            raise ValueError("Center must be Coordinate and radius must be int.")
        
    def __str__(self):
        """ A Circle's string representation is the radius """
        return str(self.radius)

#Question 2.
class Fraction(object):
    def __init__(self, num, denom):
        """ num and denom are integers """
        self.num = num
        self.denom = denom
        
    def reduce(self):
        def gcd(n, d):
            while d != 0:
                (d, n) = (n % d, d)
            return n
            
        if self.denom == 0:
            return None
        elif self.denom == 1:
            return Fraction(self.num, self.denom)
        else:
            greatest_common_divisor = gcd(self.num, self.denom)
            top = int(self.num / greatest_common_divisor)
            bottom = int(self.denom / greatest_common_divisor)
            return Fraction(top, bottom)
            
    def __str__(self):
        """ Returns a string representation of self """
        return str(self.num) + "/" + str(self.denom)
    def __pow__(self, other):
        """ other is a Fraction object
        Returns a new Fraction object representing self ** other """
        exponent = other.num / other.denom
        new_num = self.num ** exponent
        new_denom = self.denom ** exponent
        return Fraction(new_num, new_denom)

a = Fraction(4, 9)
b = Fraction(1, 2) 

print(a ** b)      # Output: 2.0/3.0
