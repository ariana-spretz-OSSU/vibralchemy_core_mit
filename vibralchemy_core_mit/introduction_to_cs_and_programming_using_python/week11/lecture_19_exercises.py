###################### YOU TRY IT ####################
# Write a function that meets this spec.
def make_animals(L1, L2):
    """ L1 is a list if ints and L2 is a list of str
        L1 and L2 have the same length
    Creates a list of Animals the same length as L1 and L2.
    An animal object at index i has the age and name
    corresponding to the same index in L1 and L2, respectively. """
    # your code here


L1 = [2,5,1]
L2 = ["blobfish", "crazyant", "parafox"]
# animals = make_animals(L1, L2)
# print(animals)     # note this prints a list of animal objects
# for i in animals:  # this prints the indivdual animals
#     print(i)

#######################################################

################# YOU TRY IT #####################
class Rabbit(Animal):
    """ A subclass of Animal """
    def speak(self):
        """ prints the string meep to the console """
        # your code here

    def __str__(self):
        """ Repr as "rabbit", a colon, self's name, a colon, self's age """
        # your code here
   
r = Rabbit(5)
# print(r)
# r.speak()
# r.set_name('fluffy')
# print(r)

######################## YOU TRY IT #####################
# Write the function according to this spec
def make_pets(d):
    """ d is a dict mapping a Person obj to a Cat obj
    Prints, on each line, the name of a person, 
    a colon, and the name of that person's cat """
    # your code here


p1 = Person("ana", 86)
p2 = Person("james", 7)
c1 = Cat(1)
c1.set_name("furball")
c2 = Cat(1)
c2.set_name("fluffsphere")

# d = {p1:c1, p2:c2}
# make_pets(d)  # prints ana:furball
       #        james:fluffsphere

##########################################################
##################################################
######### AT HOME ###############
##################################################
# Write the class Employee as a subclass of Person
class Employee(Person):
    """ An Employee contains an extra data attribute, salary as an int """
    def __init__(self, name, age):
        """ initializes self as a Person with a salary data attribute, initially 0 """
        pass
    def get_salary(self):
        """ returns self's salary """
        pass
    def set_salary(self, s):
        """ s is an int
        Sets self's salary data attribute to s """
        pass
    def salary_change(self, n):
        """ n is an int (positive or negative)
        Adds n to self's salary. If the result is negative, sets 
        self's salary to 0. Otherwise sets self's salary to the new value. """
        pass
    def has_friends(self):
        """ Returns True if self's friend list is empty and False otherwise """
        pass    
    def past_salaries_list(self):
        """ Keeps track of all salaries self has had in the order they've changed. 
        i.e. whenever the salary changes, keep track of it.
        Hint: you may need to add an additional data attribute to Employee.
        Returns a copy of the list of all salaries self has had, in order. """
        pass
    def past_salary_freq(self):
        """ Returns a dictionary where the key is a salary number and the 
        value is how many times self's salary has changed to that number. """
        pass

# # For example:
# e = Employee("ana", 35)
# print(e.get_salary())   # prints 0
# e.set_salary(1000)
# print(e.get_salary())   # prints 1000
# e.salary_change(2000)
# print(e.get_salary())   # prints 3000
# e.salary_change(-50000)
# print(e.get_salary())   # prints 0
# print(e.has_friends())  # prints False
# e.add_friend("bob")
# print(e.has_friends())  # prints True
# print(e.past_salaries_list())  # prints [0, 1000, 3000, 0]
# print(e.past_salary_freq())  # prints {0: 2, 1000: 1, 3000: 1}


# Write a function that meets this specification
def counts(L):
    """ L is a list of Employee and Person objects 
    Returns a tuple of a count of:
      * how many Person objects are in L
      * how many Employee objects are in L 
      * the number of unique names among Employee and Person objects """
    pass

# For example:
# make employees and people
# L = []
# L.append(Person('ana',8))
# L.append(Person('bob',25))
# L.append(Employee('ana',35))
# L.append(Employee('cara',18))
# L.append(Employee('dan',53))
# # call function
# print(counts(L))    # prints (2,3,4)


##################################################