""""
Write two functions that process a huge list of data: one using a simple linear loop and another with quadratic nested loops. 
Use the native time library to time them and count the exact operations in the console, demonstrating physical hardware degradation."
"""
import random
import time

sample_size = 15000
def generate_frequency_spectrum():
    return [random.uniform(20.0, 20000.0) for _ in range(sample_size)]

def process_linear_scan(generate_frequency_spectrum):
    operations = 0
    for freq in generate_frequency_spectrum:    
        new_freq = freq * 0.9818
        operations += 1
        result = f'New Frequency {new_freq:.2f} Hz'
        ops = f'{operations}'
    return result, ops
        
#print(process_linear_scan(generate_frequency_spectrum))    
    
def process_quadratic_pairs(generate_frequency_spectrum): 
    operations = 0
    for freq_a in generate_frequency_spectrum:
        for freq_b in generate_frequency_spectrum:
            diff_hz = abs(freq_a - freq_b)
            operations += 1
            result = f'Frequency Difference: {diff_hz:.2f} Hz'
            ops = f'{operations}'
    return result, ops

#print(process_quadratic_pairs(generate_frequency_spectrum))


def run_hardware_benchmark():
    spectrum = generate_frequency_spectrum()

    start_time = time.perf_counter()
    last_freq_linear, ops_linear = process_linear_scan(spectrum)    
    end_time = time.perf_counter()
    elapsed_linear = end_time - start_time

    start_time = time.perf_counter()
    last_freq_diff_quadratic, ops_quadratic = process_quadratic_pairs(spectrum)
    end_time = time.perf_counter()
    elapsed_quadratic = end_time - start_time
    report = f"""
          ___Report___
    --- Linear Scan O(n) ---
    Sample size: {sample_size} frequencies
    Total operations executed: {ops_linear}
    Physical execution time: {elapsed_linear:.6f} seconds

    --- Quadratic Harmonic Check O(n^2) ---
    Sample size: {sample_size} frequencies
    Total operations executed: {ops_quadratic}
    Physical execution time: {elapsed_quadratic:.6f} seconds
    Report Completed."""

    print(report)


run_hardware_benchmark()
    
"""
Output:
      ___Report___
    --- Linear Scan O(n) ---
    Sample size: 15000 frequencies
    Total operations executed: 15000
    Physical execution time: 0.004178 seconds

    --- Quadratic Harmonic Check O(n^2) ---
    Sample size: 15000 frequencies
    Total operations executed: 225000000
    Physical execution time: 68.086641 seconds
    Report Completed.
    """