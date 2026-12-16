""" Write a pure recursive algorithm to calculate the progressive attenuation curve of a Solfeggio frequency. 
Set the base case to abruptly stop execution automatically upon reaching -30 dB (your biological descent 
ladder floor), printing the trace to the console.
"""
def calculate_attenuation_curve(current_db, step_db, min_db=-30.0):
    """ A function that incrementally lowers the volume step by step (e.g., subtracting 3.0 or 5.0 dB 
    per call), building a chain of stack frames in RAM until reaching the biological floor.

    Args:
        current_db (float): Current decibel level.
        step_db (float): Decrease per step. 
        min_db (float): Biological volume floor by default.

    Returns:
        float | None: Logs the live trace and halts at -30.0 dB or the message of stopping attenuation 
        if applicable.
    """
    if current_db <= min_db:
        print("Target floor reached (-30.0 dB). Stopping attenuation.")
        return
    else:
        print(f"Attenuating signal: currently at {current_db} dB.")
        return calculate_attenuation_curve(current_db - step_db, step_db, min_db)

def validate_attenuation_params(current_db, step_db):
    """ A small defensive helper function that uses assert to check that the step drop (step_db) is a positive
    number greater than zero; because if someone passes 0 or a negative number, the volume would never 
    decrease and it would trigger an infinite recursive loop.

    Args:
        current_db (float): Current decibel level.
        step_db (float): Decrease per step. 

    Returns: 
        None: If current decibel level or decrease per step is out of range it will print an error message 
        in the console.
    """
    assert current_db <= 0.0, "Hardware Protection Error: Initial volume cannot exceed 0.0 dB."
    assert step_db > 0.0, "Recursion Guard Error: Attenuation step_db must be strictly greater than 0 to prevent infinite recursion."
    
def run_attenuation_simulation(current_db, step_db, min_db=-30):
    """ Orchestrator function that Validates the parameters and triggers the first recursive call.
    Args:
        current_db (float): Current decibel level.
        step_db (float): Decrease per step. 
        min_db (float): Biological volume floor by default.

    Returns:
        None: Prints the attenuation curve of decibels or an error message in the console.
    """
    validate_attenuation_params(current_db, step_db)
    calculate_attenuation_curve(current_db, step_db, min_db)

run_attenuation_simulation(0.0, 5.0)
""" Output: 
Attenuating signal: currently at 0.0 dB.
Attenuating signal: currently at -5.0 dB.
Attenuating signal: currently at -10.0 dB.
Attenuating signal: currently at -15.0 dB.
Attenuating signal: currently at -20.0 dB.
Attenuating signal: currently at -25.0 dB.
Target floor reached (-30.0 dB). Stopping attenuation.
"""
run_attenuation_simulation(0.0, 7.0)
""" Output:
Attenuating signal: currently at 0.0 dB.
Attenuating signal: currently at -7.0 dB.
Attenuating signal: currently at -14.0 dB.
Attenuating signal: currently at -21.0 dB.
Attenuating signal: currently at -28.0 dB.
Target floor reached (-30.0 dB). Stopping attenuation.
"""
run_attenuation_simulation(-30.0, 5.0)
""" Output:
Target floor reached (-30.0 dB). Stopping attenuation.
"""
#run_attenuation_simulation(0.0, -5.0)
""" Output:
AssertionError: Recursion Guard Error: Attenuation step_db must be strictly greater than 0 to prevent infinite
recursion.
"""


    