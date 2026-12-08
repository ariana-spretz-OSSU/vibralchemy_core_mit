"""
Write a script that empirically demonstrates Big O notation. 
Design a pure binary search algorithm for frequencies and time how its execution time curve stays nearly flat 
O(log n) on a list of 100,000 individual numbers.
"""
import random
import time

def generate_frequency_spectrum(sample_size):
    random_freq = [random.uniform(20.0, 20000.0) for _ in range(sample_size)]
    sorted_frequencies = random_freq.sort()
    return sorted_frequencies

def binary_search_frequencies(sorted_frequencies, target):
    sorted_f = generate_frequency_spectrum()
    low = 0
    high = len(sorted_f) - 1
    steps = 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if sorted_f[mid] == target:
            return mid, steps
        elif sorted_f[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return - 1, steps

def run_big_o_experiment():
    start_time = time.perf_counter()
    binary_search_frequencies = binary_search_frequencies(1000)
    end_time = time.perf_counter()
    elapsed_time_1000 = end_time - start_time

    start_time = time.perf_counter()
    binary_search_frequencies = binary_search_frequencies(10000)
    end_time = time.perf_counter()
    elapsed_time_10000 = end_time - start_time

    start_time = time.perf_counter()
    binary_search_frequencies = binary_search_frequencies(100000)
    end_time = time.perf_counter()
    elapsed_time_100000 = end_time - start_time

    start_time = time.perf_counter()
    binary_search_frequencies = binary_search_frequencies(1000000)
    end_time = time.perf_counter()
    elapsed_time_1000000 = end_time - start_time

    start_time = time.perf_counter()
    binary_search_frequencies = binary_search_frequencies(-1)
    end_time = time.perf_counter()
    elapsed_time_1000000 = end_time - start_time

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

    