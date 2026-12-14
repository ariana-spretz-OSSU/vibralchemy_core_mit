#############################################################################
# Problem 1:
# For each of the following expressions, what is the order of growth class 
# that best describes it?
# a) 8n   # Θ(n)
# b) 3n**2 + 7n**3 + 4   # Θ(n**3)
# c) 5log(n) + 5n   # Θ(n)
# d) 3**n + n**2   # Θ(3**n)
# e) 20n + nlog(n)   # Θ(nlog(n))
# f) 5 + 60   # Θ(1)
# g) log(n) + 4n   # Θ(n)


#############################################################################
# Problem 2:
# Rank the following functions by runtime complexity. Note some may have 
# the same runtime complexity.

# f(n) = n**2 + 4n + 2 # Θ(n²)
# g(n) = log(n**2) # Θ(log(n))
# h(n) = log2(n)  (i.e. read as log base 2 n) # Θ(log(n))
# j(n) = 3n**3 + 2 # Θ(n³)
# l(n) = n! # Θ(n!)
# k(n) = 2**n # Θ(2**n)

""" Answers:
g(n) = log(n**2) # Θ(log(n))
h(n) = log2(n)  (i.e. read as log base 2 n) # Θ(log(n))
f(n) = n**2 + 4n + 2 # Θ(n²)
j(n) = 3n**3 + 2 # Θ(n³)
k(n) = 2**n # Θ(2**n)
l(n) = n! # Θ(n!)   
"""


#############################################################################
# Problem 3:
# What is the time complexity for the following programs? 

def program1():
    my_list = [1,2,3,4,5,6,7,8] # Θ(1) * 8
    my_list_even= [] # Θ(1) + 4
    for i in range(len(my_list)): # Θ(n) * 8
        if i % 2 == 0: # Θ(1) * 4
            my_list_even.append(i) # Θ(1) * 4
    return my_list # Θ(1)
# Θ(1) + Θ(n) + Θ(1) + Θ(1) + Θ(1)
# Time Complexity: Θ(n)

def program2():
    my_list = [1,2,3,4,5,7] # Θ(1) * 7
    my_second_list = [1,2,3,4,5,7] # Θ(1) * 7
    
    output_list1 = [i for i in my_list] # Θ(n) * 7

    output_list2 = [] # Θ(1)
    for i in my_list: # Θ(n²) * 7
        for j in my_second_list: # Θ(n²) * 7
            output_list2 += [i,j] # Θ(1) * 3
    
    return (output_list1, output_list2) # Θ(1) * 2

# Θ(1) + Θ(1) + Θ(n) + Θ(1) + Θ(n²) + Θ(n²) + Θ(1) + Θ(1)
# Time Complexity: Θ(n²)

def program3(n):
    epsilon = 0.01 # Θ(1)
    low = 0 # Θ(1)
    high = n # Θ(1)
    ans = (high + low) / 2 # Θ(log n)
    
    while abs(ans**4 - n) >= epsilon: # Θ(n)
        if ans**4 > n: # Θ(1)
            high = ans # Θ(1)
        else: 
            low = ans # Θ(1)
        ans = (high + low) / 2 # Θ(log n)
    return ans # Θ(1)

# Θ(1) + Θ(1) + Θ(1) + Θ(log n) + Θ(n) + Θ(1) + Θ(1) + Θ(1) + Θ(log n) + Θ(1)
# Time Complexity: Θ(n)


#############################################################################
# Problem 4:
# Describe two ways to construct an algorithm to find the maximum number is a list. 
# One algorithm should have time complexity O(n), the other O(n**2). (Note the 
# O(n**2) algorithm is highly inefficient and we'd never actually use it 
# in practice).
"""
1. Θ(n) Algorithm — Linear pass with an auxiliary variable:
* Idea: Store the first element of the list in a variable called `max`. 
Then loop through the list once from the second element to the end; if you find a number greater than `max`, 
update `max` with that new value. When the loop finishes, return `max`.
* Why it is Θ(n): You visit each of the n elements once, performing a constant-time comparison at each step.


2. Θ(n²) Algorithm — All-pairs comparison:
* Idea: Take each element `x` from the list (outer loop) and, for each one, loop through the entire list again
comparing `x` against each element `y` (inner loop) to check whether `x` is greater than or equal 
to every other element. The first element that wins all comparisons is the maximum. 
(Another valid Θ(n²) variant is sorting the list using a slow algorithm such as Bubble Sort or Selection Sort 
and returning the last element.)
* Why it is Θ(n²): For each of the n elements, you perform n comparisons, taking n * n = n² steps.
"""
