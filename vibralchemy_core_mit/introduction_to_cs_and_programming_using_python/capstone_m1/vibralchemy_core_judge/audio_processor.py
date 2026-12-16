def calculate_hourly_step(duration_hours):
    """ Translate the total duration of the video into how many decibels the fader has to drop per interval to
    reach 0.0 dB down to the biological floor of -30.0 dB right when the video ends and validates with an 
    assert duration_hours to avoid dividing by zero.

    Args:
        duration_hours (float): Duration of the video in hours.
    
    Returns:
        float: A positive `float` indicating how many decibels the volume drops per half-hour interval 
        to cover the total 30.0 dB drop over `duration_hours`.
        """
    assert duration_hours > 0, "Invalid Duration Error: Video duration must be greater than 0 hours to calculate attenuation step."
    step = 30.0 / (duration_hours * 2)
    return step

def generate_attenuation_curve(current_db, step_db, floor_db=-30):
    """ A function that incrementally lowers the volume step by step (e.g., subtracting 3.0 or 5.0 dB 
    per call), building a chain of stack frames in RAM until reaching the biological floor.

    Args:
        current_db (float): Current decibel level.
        step_db (float): Decay step calculated based on the video's duration in hours.
        floor_db (float): Biological volume floor by default.

    Returns:
        list[float]: A list with all the decibel points so it can pass it to matplotlib afterward and plot 
        the graph.
    """
    if current_db <= floor_db:
        return [round(current_db, 2)]
    else:
        return [round(current_db, 2)] + generate_attenuation_curve(current_db - step_db, step_db, floor_db)
    
def test_attenuation_curve():
    """ Simulate a 8.0-hour duration, calculate the step, run the recursive function, and print the resulting 
    list of decibels to the console.

    Returns:
        None: Prints the 30-minute step and decibel curve to the console.
    """
    sample_duration = 8.0
    step = calculate_hourly_step(sample_duration)
    curve = generate_attenuation_curve(0.0, step)
    print(f"Step per 30-min interval: {step} dB")
    print(f"Attenuation Curve: {curve}")

if __name__ == "__main__":
    test_attenuation_curve()
