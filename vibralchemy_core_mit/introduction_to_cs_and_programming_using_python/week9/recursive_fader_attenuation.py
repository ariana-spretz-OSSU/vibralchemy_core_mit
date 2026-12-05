"""
Write a pure recursive algorithm to calculate the progressive attenuation curve of a Solfeggio frequency. 
Set the base case to abruptly stop execution automatically upon reaching -30 dB (your biological descent ladder floor), 
printing the trace to the console.
"""
def calculate_attenuation_curve(current_db, step_db, min_db=-30):
    if current_db <= min_db:
        print("Target floor reached (-30.0 dB). Stopping attenuation.")
        return
    else:
        print(f"Attenuating signal: currently at {current_db} dB.")
        return calculate_attenuation_curve(current_db - step_db, step_db, min_db)

def validate_attenuation_params(current_db, step_db):
    assert current_db <= 0.0, "Hardware Protection Error: Initial volume cannot exceed 0.0 dB."
    assert step_db > 0.0, "Recursion Guard Error: Attenuation step_db must be strictly greater than 0 to prevent infinite recursion."
    
def run_attenuation_simulation(current_db, step_db, min_db=-30):
    validate_attenuation_params(current_db, step_db)
    calculate_attenuation_curve(current_db, step_db, min_db)

run_attenuation_simulation(0.0, 5.0)
run_attenuation_simulation(0.0, 7.0)
run_attenuation_simulation(-30.0, 5.0)
#run_attenuation_simulation(0.0, -5.0)


    