###################### YOU TRY IT ####################
# Write a function that meets this spec.
class Animal(object):
    def __init__(self, age):
        self.age = age
        self.name = None
    def __str__(self):
        return "animal:"+str(self.name)+":"+str(self.age)
    def get_age(self):
        return self.age
    def get_name(self):
        return self.name
    def set_age(self, newage):
        self.age = newage
    def set_name(self, newname=""):
        self.name = newname

def make_animals(L1, L2):
    """ L1 is a list of ints and L2 is a list of str
        L1 and L2 have the same length
    Creates a list of Animals the same length as L1 and L2.
    An animal object at index i has the age and name
    corresponding to the same index in L1 and L2, respectively. 
    """
    L = []
    for i in range(len(L1)):
        age = L1[i]
        name = L2[i]
        new_animal = Animal(age)
        new_animal.set_name(name)
        L.append(new_animal)
    return L

L1 = [2,5,1]
L2 = ["blobfish", "crazyant", "parafox"]
animals = make_animals(L1, L2)
print(animals)     # note this prints a list of animal objects
for i in animals:  # this prints the indivdual animals
    print(i)

""" Output:
[<__main__.Animal object at 0x7f76ee462990>, <__main__.Animal object at 0x7f76ee479a10>, <__main__.Animal object at 0x7f76ee491e10>]
animal:blobfish:2
animal:crazyant:5
animal:parafox:1
"""
#######################################################

################# YOU TRY IT #####################
class Animal(object):
    def __init__(self, age):
        self.age = age
        self.name = None
    def __str__(self):
        return "animal:"+str(self.name)+":"+str(self.age)
    def get_age(self):
        return self.age
    def get_name(self):
        return self.name
    def set_age(self, newage):
        self.age = newage
    def set_name(self, newname=""):
        self.name = newname


class Rabbit(Animal):
    """ A subclass of Animal 
    """
    def speak(self):
        """ prints the string meep to the console 
        """
        print("meep")

    def __str__(self):
        """ Repr as "rabbit", a colon, self's name, a colon, self's age 
        """
        return "rabbit: " + str(self.name) + ": " + str(self.age)
   
r = Rabbit(5)
print(r)
r.speak()
r.set_name('fluffy')
print(r)

""" Output:
rabbit: None: 5
meep
rabbit: fluffy: 5
"""

######################## YOU TRY IT #####################
# Write the function according to this spec
class Animal(object):
    def __init__(self, age):
        self.age = age
        self.name = None
    def __str__(self):
        return "animal:"+str(self.name)+":"+str(self.age)
    def get_age(self):
        return self.age
    def get_name(self):
        return self.name
    def set_age(self, newage):
        self.age = newage
    def set_name(self, newname=""):
        self.name = newname

class Cat(Animal):
    def speak(self):
        print("meow")
    def __str__(self):
        return "cat:"+str(self.name)+":"+str(self.age)

class Person(Animal):
    def __init__(self, name, age):
        Animal.__init__(self, age)
        self.set_name(name)
        self.friends = []
    def get_friends(self):
        return self.friends.copy()
    def add_friend(self, fname):
        if fname not in self.friends:
            self.friends.append(fname)
    def speak(self):
        print("hello")
    def age_diff(self, other):
        diff = self.age - other.age
        print(abs(diff), "year difference")
    def __str__(self):
        return "person:"+str(self.name)+":"+str(self.age)

def make_pets(d):
    """ d is a dict mapping a Person obj to a Cat obj
    Prints, on each line, the name of a person, 
    a colon, and the name of that person's cat 
    """
    for p, c in d.items():   
        print(f'{p.get_name()}:{c.get_name()}')


p1 = Person("ana", 86)
p2 = Person("james", 7)
c1 = Cat(1)
c1.set_name("furball")
c2 = Cat(1)
c2.set_name("fluffsphere")

d = {p1:c1, p2:c2}
make_pets(d)  

""" Output: 
ana:furball
james:fluffsphere
"""

##########################################################
##################################################
######### AT HOME ###############
##################################################
# Write the class Employee as a subclass of Person
class Animal(object):
    def __init__(self, age):
        self.age = age
        self.name = None
    def __str__(self):
        return "animal:"+str(self.name)+":"+str(self.age)
    def get_age(self):
        return self.age
    def get_name(self):
        return self.name
    def set_age(self, newage):
        self.age = newage
    def set_name(self, newname=""):
        self.name = newname

class Person(Animal):
    def __init__(self, name, age):
        Animal.__init__(self, age)
        self.set_name(name)
        self.friends = []
    def get_friends(self):
        return self.friends.copy()
    def add_friend(self, fname):
        if fname not in self.friends:
            self.friends.append(fname)
    def speak(self):
        print("hello")
    def age_diff(self, other):
        diff = self.age - other.age
        print(abs(diff), "year difference")
    def __str__(self):
        return "person:"+str(self.name)+":"+str(self.age)

class Employee(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.salary = 0
        self.past_salaries = [0]
        
    def get_salary(self):
        return self.salary

    def set_salary(self, s):
        self.salary = s
        self.past_salaries.append(self.salary)
        
    def salary_change(self, n):
        result = self.salary + n
        if result <= 0:
            self.salary = 0
        else:
            self.salary = result
        self.past_salaries.append(self.salary)

    def has_friends(self):
        super().get_friends()
        if self.friends == []:
            return False
        else:
            return True
            
    def past_salaries_list(self):
        return self.past_salaries.copy()
        
    def past_salary_freq(self):
        salary_dict = {}
        for s in self.past_salaries:
            if s in salary_dict:
                salary_dict[s] += 1
            else:
                salary_dict[s] = 1
        return salary_dict

# # For example:
e = Employee("ana", 35)
print(e.get_salary())   # Output: 0
e.set_salary(1000)
print(e.get_salary())   # Output: 1000
e.salary_change(2000)
print(e.get_salary())   # Output: 3000
e.salary_change(-50000)
print(e.get_salary())   # Output: 0
print(e.has_friends())  # Output: False
e.add_friend("bob")
print(e.has_friends())  # Output: True
print(e.past_salaries_list())  # Output: [0, 1000, 3000, 0]
print(e.past_salary_freq())  # Output: {0: 2, 1000: 1, 3000: 1}

# Write a function that meets this specification
def counts(L):
    """ L is a list of Employee and Person objects 
    Returns a tuple of a count of:
      * how many Person objects are in L
      * how many Employee objects are in L 
      * the number of unique names among Employee and Person objects 
      """
    person_count = 0
    employee_count = 0
    unique_names = []

    for obj in L:
        if type(obj) == Person:
            person_count += 1
        elif type(obj) == Employee:
            employee_count += 1
            
        name = obj.get_name()
        if name not in unique_names:
            unique_names.append(name)

    return (person_count, employee_count, len(unique_names))

L = []
L.append(Person('ana', 8))
L.append(Person('bob', 25))
L.append(Employee('ana', 35))
L.append(Employee('cara', 18))
L.append(Employee('dan', 53))

print(counts(L))    # Output: (2, 3, 4)



##################################################