""" Write a gain validator for your multimedia mixer. 
The program must catch corrupted terminal inputs by raising custom exceptions 
(such as ValueError) and use strict assertions to ensure no fader clips the system above 0 dB.
"""
def parse_gain_input():
    """ Ask the user via the console to enter a gain level in decibels (e.g., -6.5 dB). But a real user can 
    type anything: text ("high"), leave it blank, or enter weird symbols.
    The defense:
    When you try to convert that input to a floating-point number (`float(...)`), Python raises a `ValueError`
    if it isn't a valid number. That's why this function wraps that reading and conversion inside a 
    `try...except ValueError` block to catch the corrupted data without the program blowing up with a red 
    screen.

    Returns:
        float | None: If the user enter a valid floating point returns that value to be used after that. Else raises a 
        ValueError and prints a message.
    """
    gain_db = float(input('Please enter a gain value in decibels: '))
    if gain_db < -60:
        raise ValueError('The gain value given is out of range.')
    return gain_db

def apply_gain_safely(gain_db):
    """ Use strict assertions to ensure no fader saturates the system above 0 dB. In digital audio, going 
    past 0.0 dB causes clipping (destructive distortion).

    Args:
        gain_db (float): gain level in decibels.
    
    Returns:
        str: An informative message about the gain level in decibel.
    """
    assert gain_db <= 0.0, 'Clipping Error: Gain cannot exceed 0.0 dB'
    return f'Gain safely set to {gain_db} dB.'

def run_gain_validator():
    """ Orchestrator function that wraps the entire flow in a `try / except (ValueError, AssertionError) / 
    finally` block to catch any raised error, display a clean log in the console, and safely close 
    the process in the `finally` block.

    Returns:
        float | None: The validated input as a float, or None if invalid (prints an error message).
    """
    try:
        gain_given = parse_gain_input()
        confirm_msg = apply_gain_safely(gain_given)
        print(confirm_msg)
    except ValueError as err:
        print(f'Input Validation Error: {err}')
    except AssertionError as err:
        print(f'Hardware Protection Triggered: {err}')
    finally:
        print(f'Audio mixer channel check completed. System standing by.')

run_gain_validator()

""" Output:
Please enter a gain value in decibels: abc
ValueError: could not convert string to float: 'abc'

Please enter a gain value in decibels: -90
ValueError: The gain value given is out of range.

Please enter a gain value in decibels: 5.0
AssertionError: Clipping Error: Gain cannot exceed 0.0 dB

Please enter a gain value in decibels: -6.0
Gain safely set to -6.0 dB.
Audio mixer channel check completed. System standing by.
"""
