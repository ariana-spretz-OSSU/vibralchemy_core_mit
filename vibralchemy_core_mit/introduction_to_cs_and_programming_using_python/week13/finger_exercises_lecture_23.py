"""
1) Question 1 of 3
Choose the worst case asymptotic order of growth (upper and lower bound) for the following function.
Assume n = a.
"""

def running_product(a):
    """ a is an int """
    product = 1  # Θ(1)
    for i in range(5,a+5):  # Θ(n)
        product *= i # Θ(1) * 2
    if product == a: # Θ(1)
        return True # Θ(1)
    return False # Θ(1)

# Θ(1) + Θ(n) * Θ(1) + Θ(1) + Θ(1) = Θ(n) 

"""
2) Question 2 of 3 Choose the worst case asymptotic order of growth (upper and lower bound) for the following function.
Assume n = len(L).
"""
 
def tricky_f(L, L2):
    """ L and L2 are lists of equal length """
    inL = False # Θ(1)
    for e1 in L: # Θ(n)
        if e1 in L2: # Θ(n)
            inL = True # Θ(1)
            inL2 = False # Θ(1)
    for e2 in L2: # Θ(n)
        if e2 in L: # Θ(n)
            inL2 =  True # Θ(1)
    return inL and inL2 # Θ(1)

# Θ(1) + Θ(n) * Θ(n) + Θ(1) + Θ(1) + Θ(n) * Θ(n) + Θ(1) = Θ(n²)

"""
3) Question 3 of 3
Choose the worst case asymptotic order of growth (upper and lower bound) for the following function.
"""

def sum_f(n):
    """ n > 0 """
    answer = 0 # Θ(1)
    while n > 0: # Θ(log(n))
        answer += n%10 # Θ(1)
        n = int(n/10) # Θ(1)
    return answer  # Θ(1)

# Θ(1) + Θ(log(n)) * (Θ(1) + Θ(1)) + Θ(1) = Θ(log(n))