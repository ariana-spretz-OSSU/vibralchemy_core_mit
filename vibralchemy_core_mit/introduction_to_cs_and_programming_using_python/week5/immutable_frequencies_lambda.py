""" Store the fixed Solfeggio frequencies of your channel in an immutable Tuple. 
Design a function using Lambda expressions that applies a floating-point multiplier factor to the elements, 
raising controlled exceptions if an attempt is made to mutate the base tuple.
"""
# A collection with the fixed frequencies of the channel
frequencies = (528.0, 432.0, 963.0, 396.0, 639.0, 417.0, 741.0, 852.0, 888.0, 174.0, 285.0, 936.0, 480.0, 444.0, 111.0, 221.2, 126.2, 333.0, 144.0, 421.3)

def apply_frequency_factor(frequencies, factor):
    """ A transforming function that takes the base tuple and a float (a multiplier factor, 
    for example 0.5 to drop an octave or 1.05 to slightly detune)
    
    Args:
        frequencies (tuple): The data tuple of decibels.
        factor (float): The multiplier factor.

    Returns:
        tuple: Return a new tuple with the results leaving the original tuple intact.
    """
    applied_factor = tuple(map(lambda x: x * factor, frequencies))
    return applied_factor

def validate_tuple_immutability(frequencies, index, new_value):
    """ An audit function that tries to modify a value in the original tuple inside a try/except, 
    showing in the terminal that the system catches the TypeError without crashing.
    
    Args:
        frequencies (tuple): The tuple to audit.
        index (int): The index of the tuple where the value modification is attempted.
        new_value (float): The value used to attempt to modify the tuple.

    Returns:
        Exception: A TypeError.
    """
    try:
        frequencies[index] = (new_value)
        return frequencies
    except TypeError:
        return ("Security Alert: Mutation attempt blocked. Base frequencies are immutable.")

def run_solfeggio_audit(frequencies, factor, index, new_value):
    """ Takes the constant, passes it to Function 1, prints the comparative results, 
    and then passes it to Function 2 to run the stress test.

    Args:
        frequencies (tuple): The tuple to audit.
        factor (float): The multiplier factor.
        index (int): The index of the tuple where the value modification is attempted.
        new_value (float): The value used to attempt to modify the tuple.

    Returns:
        Tuple: A new tuple with the scaled frequencies and a report status of TypeError.

    """
    scaled_frequencies = apply_frequency_factor(frequencies, factor)
    audit_status = validate_tuple_immutability(frequencies, index, new_value)
    return scaled_frequencies, audit_status

scaled_frequencies, audit_status = run_solfeggio_audit(frequencies, 2.0, 3, (888))
print(f"Scaled frequencies: {scaled_frequencies}\n{audit_status}")


""" Output: Scaled frequencies: (1056.0, 864.0, 1926.0, 792.0, 1278.0, 834.0, 1482.0, 1704.0, 1776.0, 348.0, 570.0, 1872.0, 960.0, 888.0, 222.0, 442.4, 252.4, 666.0, 288.0, 842.6)
Security Alert: Mutation attempt blocked. Base frequencies are immutable.
"""

