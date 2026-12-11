def calculate_hourly_step(duration_hours):
    assert duration_hours > 0, "Invalid Duration Error: Video duration must be greater than 0 hours to calculate attenuation step."
    step = 30.0 / (duration_hours * 2)
    return step

def generate_attenuation_curve(current_db, step_db, floor_db=-30):
    if current_db <= floor_db:
        return [round(current_db, 2)]
    else:
        return [round(current_db, 2)] + generate_attenuation_curve(current_db - step_db, step_db, floor_db)
    
def test_attenuation_curve():
    sample_duration = 8.0
    step = calculate_hourly_step(sample_duration)
    curve = generate_attenuation_curve(0.0, step)
    print(f"Step per 30-min interval: {step} dB")
    print(f"Attenuation Curve: {curve}")

if __name__ == "__main__":
    test_attenuation_curve()
