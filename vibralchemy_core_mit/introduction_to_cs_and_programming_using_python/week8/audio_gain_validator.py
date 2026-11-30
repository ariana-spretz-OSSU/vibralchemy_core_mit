"""
Write a gain validator for your multimedia mixer. 
The program must catch corrupted terminal inputs by raising custom exceptions 
(such as ValueError) and use strict assertions to ensure no fader clips the system above 0 dB.
"""
def parse_gain_input():
    gain_db = float(input('Please enter a gain value in decibels: '))
    if gain_db < -60:
        raise ValueError('The gain value given is out of range.')
    return gain_db

def apply_gain_safely(gain_db):
    assert gain_db <= 0.0, 'Clipping Error: Gain cannot exceed 0.0 dB'
    return (f'Gain safely set to {gain_db} dB.')

def run_gain_validator():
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

"""
Output:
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