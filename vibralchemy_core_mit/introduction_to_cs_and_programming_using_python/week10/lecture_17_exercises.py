###########################################################
################ AT HOME #####################
###########################################################
# Question 1:
# Write a class definition for a vehicle. A vehicle is defined by attributes:
# Number of wheels
# Number of occupants
# Color 
# Decide the type of each data attribute and document this
class Vehicle(object):
    """ num_wheels is an int.
    num_occupants is an int-
    vcolor is represented as a str
    """
    def __init__(self, number_of_wheels, number_of_occupants, color):
        self.number_of_wheels = number_of_wheels
        self.number_of_occupants = number_of_occupants
        self.color = color

# Question 2:
# Create 2 vehicle instances using the class we wrote previously. 
# One red vehicle with 2 wheels, and 1 occupant
# One green vehicle with 18 wheels, and 3 occupants
# Print the first one's number of occupants
# Print the second one's color

vehicle1 = Vehicle(2, 1, 'red')
vehicle1.number_of_wheels = 2
vehicle1.number_of_occupants = 1
vehicle1.color = 'red'
print(vehicle1.number_of_occupants) # Output: 1

vehicle2 = Vehicle(18, 3, 'green')
vehicle2.number_of_wheels = 18
vehicle2.number_of_occupants = 3
vehicle2.color = 'green'
print(vehicle2.color) # Output: green

# Question 3:
# Add on to the code from above for class Vehicle.
# Create another method for the vehicle class named add_n_occupants, 
# which takes in an int n. When called, self's number of occupants 
# increases by n. It returns the total occupants after the increase. 

class Vehicle(object):
    def __init__(self, w, o, c):
        self.wheels = w
        self.occ = o
        self.color= c
    def add_n_occupants(self, occ):
        self.occ += occ
        
v1 = Vehicle(4, 2, 'blue')
print(v1.occ)   # prints 2
print(v1.add_n_occupants(3))   # prints 5
print(v1.occ)

# Question 4:
# Add another data attribute to the Vehicle class, called max_occupancy,
# which is always 5. This attribute is not passed in as a parameter, but 
# is defined in the init.
# Modify the add_n_occupants methods such that if adding the occupants 
# exceeds the max_occupancy allowed for that vehicle, 
#   * you do not perform the increase, and
#   * you raise a ValueError with an apprpriate message

class Vehicle(object):
    def __init__(self, w, o, c):
        self.wheels = w
        self.occ = o
        self.color= c
        self.max_occupancy= 5
    def add_n_occupants(self, occ):
        if self.occ + occ <= self.max_occupancy:
            self.occ += occ
            return self.occ
        else:
            raise ValueError('Max number of occupants allowed is 5.')

v1 = Vehicle(4, 2, 'blue')
print(v1.occ)   # Output: 2
print(v1.add_n_occupants(4))   # Output: ValueError: Max number of occupants allowed is 5.

#Question 5:
# Modify the Vehicle class __init__ such that if a vehicle is created
# without specifying a color then the color is set to "black".
# Hint: remember default parameters?

class Vehicle(object):
    def __init__(self, w, o, c='black'):
        self.wheels = w
        self.occ = o
        self.color= c
        self.max_occupancy= 5
    def add_n_occupants(self, occ):
        if self.occ + occ <= self.max_occupancy:
            self.occ += occ
            return self.occ
        else:
            raise ValueError('Max number of occupants allowed is 5.')
            
        
v1 = Vehicle(4, 2)
print(v1.color)   # Output: black