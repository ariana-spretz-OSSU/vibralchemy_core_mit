""" Implement a manual bisection search algorithm to guess a decimal fader factor.
Encapsulate the logic into small functions between 0.0 and 1.0.
"""

def fader_input():
    """ Prompt the user for a fader value and return it as a float.
        
        Returns:
            float: The fader value.
    """
    fader = float(input("Enter a fader value between 0.0 and 1.0: "))
    return fader


def close_fader_value(mid, fader, epsilon):
    """ Return whether two fader values are within a given tolerance.
    Checks if the absolute difference between mid and fader is less
    than or equal to epsilon.

    Args:
        mid (float): Reference or midpoint fader value.
        fader (float): Current fader value to compare.
        epsilon (float): Maximum allowed absolute difference for the values to be
        considered close.

    Returns:
        bool: True if the difference is within epsilon, False
        otherwise.
    """
    return abs(mid - fader) <= epsilon


def calc_mid_point(low, high):
    """ Return the midpoint between two values.
    Calculates the arithmetic mean of low and high.

    Args:
        low (float): Lower bound value.
        high (float): Upper bound value.

    Returns:
        float: The midpoint between low and high.
    """
    return (low + high) / 2


def bisection_search_fader(is_close_fn, mid_point_fn, fader, epsilon):
    """ Find a fader value within a given tolerance using bisection search.
    Repeatedly narrows the search interval between 0.0 and 1.0 until the
    midpoint is within epsilon of the target fader value.

    Args:
        is_close_fn (callable): Function that takes (mid, fader, epsilon)
        and returns True if mid is within tolerance of fader.
        mid_point_fn (callable): Function that takes (low, high) and returns
        their midpoint.
        fader (float): Target fader value between 0.0 and 1.0 to approximate.
        epsilon (float): Maximum allowed absolute difference between the
        approximated value and fader.

    Returns:
        float: The approximated fader value within epsilon of the target. Raises ValueError: If fader 
        is outside the [0.0, 1.0] search range.
    """
    if not (0.0 <= fader <= 1.0):
        raise ValueError("Fader value must be between 0.0 and 1.0.")
    
    low = 0.0
    high = 1.0
    mid = mid_point_fn(low, high)
    while not is_close_fn(mid, fader, epsilon):
        if fader < mid:
            high = mid
        else:
            low = mid
        mid = mid_point_fn(low, high)
    return mid


def print_final_output(mid, fader):
    """ Format a message stating that the approximated value is close to the fader.

    Args:
        mid (float): Approximated fader value found by the search.
        fader (float): Target fader value to compare against.

    Returns:
        str: A formatted message indicating that mid is close to fader.
    """
    return f"{mid} is close to fader factor of {fader}"


def fader_factor():
    """ Run the fader search workflow and return the formatted result message.
    Prompts the user for a fader value, approximates it using bisection search
    with a fixed tolerance of 0.0001, and formats the final output string.

    Returns:
        str: Formatted message reporting the approximated value and target fader.
    """
    fader = fader_input()
    epsilon = 0.0001
    result_mid = bisection_search_fader(close_fader_value, calc_mid_point, fader, epsilon)
    return print_final_output(result_mid, fader)

print(fader_factor())

""" Output:
Enter a fader value between 0.0 and 1.0: 0.6
0.60009765625 is close to fader factor of 0.6
"""
    

