################ You Try It ########################
""" What is the Theta complexity of this program? Careful to
describe in terms of input
(hint: what matters with a list, size of elems of length?)
"""
def f(L):
    Lnew = [] # Θ(1)
    for i in L: # Θ(n)
        Lnew.append(i**2) # Θ(1)
    return Lnew # Θ(1)

# Θ(1) * 3 + Θ(n) = Θ(n)
##################################################


################## You Try It ####################
""" What is the Theta complexity of this program?
"""
def f(L, L1, L2):
    """ L, L1, L2 are the same length 
    """
    inL1 = False # Θ(1)
    for i in range(len(L)): # Θ(n)
        if L[i] == L1[i]: # Θ(1)
            inL1 = True # Θ(1)
            inL2 = False # Θ(1)
    for i in range(len(L)): # Θ(n)
        if L[i] == L2[i]: # Θ(1)
            inL2 = True # Θ(1)
    return inL1 and inL2 # Θ(1)

# # Θ(1) * 7 + Θ(n) + Θ(n) = Θ(n)
############################################