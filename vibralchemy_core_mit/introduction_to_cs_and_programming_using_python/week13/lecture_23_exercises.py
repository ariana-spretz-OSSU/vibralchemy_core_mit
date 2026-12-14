################## You Try It ####################
def all_digits(nums):
    """ nums is a list of numbers 
    """
    digits = [0,1,2,3,4,5,6,7,8,9] # Θ(1)
    for i in nums: # Θ(n)
        isin = False # Θ(1)
        for j in digits: # Θ(n)
            if i == j: # Θ(1)
                isin = True # Θ(1)
                break # Θ(1)
            if not isin: # Θ(1)
                return False # Θ(1)
            return True # Θ(1)
        
# Θ(1) * 8 + Θ(n) * Θ(n) = Θ(n²)
######################################

################## You Try It ####################
""" Asymptotic complexity of f? And if L1,L2,L3 are same length?
"""
def f(L1, L2, L3):
    for e1 in L1: # Θ(n)
        for e2 in L2: # Θ(n)
            if e1 in L3 and e2 in L3: # Θ(n) * 3 
                return True # Θ(1)
            return False # Θ(1)

# Θ(n) * Θ(n) + Θ(n) + Θ(1) + Θ(1) = Θ(n²)
######################################
