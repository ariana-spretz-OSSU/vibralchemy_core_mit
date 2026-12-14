""" Write a script that empirically demonstrates Big O notation. 
Design a pure binary search algorithm for frequencies and time how its execution time curve stays nearly flat 
O(log n) on a list of 100,000 individual numbers.
"""
import random
import time

def generate_frequency_spectrum(sample_size):
    """ Generates a random frequency range within the audible spectrum (20 Hz to 20,000 Hz, from deep sub-bass
    to crystalline treble).

    Returns:
        list of floats: Random frequencies between 20.0 and 20000.0 sorted in ascending order.
    """
    random_freq = [random.uniform(20.0, 20000.0) for _ in range(sample_size)]
    sorted_frequencies = sorted(random_freq)
    return sorted_frequencies

def binary_search_frequencies(sorted_frequencies, target):
    """ Searches for a target frequency in a sorted list using binary search.
    Divides the search range in half on each iteration and records how many
    steps (loop iterations) it takes to find the element or confirm its absence.
    Time complexity: O(log n) in the worst case, where n is the length of
    ``sorted_frequencies``.
    Space complexity: O(1) auxiliary.

    Args:
        sorted_frequencies (list of floats): Ascending-sorted list of available frequencies.
        target (float): Frequency value to locate.

    Returns:
        tuple[int, int]: A tuple of index, steps where:
            - ``index`` is the index of ``target`` if found, or ``-1`` if it is
            not in the list.
            - ``steps`` is the total number of iterations executed in the
            ``while`` loop.
    """
    low = 0
    high = len(sorted_frequencies) - 1
    steps = 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if sorted_frequencies[mid] == target:
            return mid, steps
        elif sorted_frequencies[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return - 1, steps

def run_big_o_experiment():
    """ Prints a report showing measurements across different frequency list sizes.
    
    Returns:
        The report in the console.
    """
    print('------------------'.center(50, ' '))
    print('Report'.center(50, '-'))
    for size in [1000, 10000, 100000, 10000000]:
        spectrum = generate_frequency_spectrum(sample_size=size)
        target = spectrum[-1]
        start_time = time.perf_counter()
        found_index, steps = binary_search_frequencies(spectrum, target)
        end_time = time.perf_counter()
        elapsed_time = end_time - start_time
        report = f"""
=== Big O Empirical Benchmark: Binary Search O(log n) ===
Input size: {len(spectrum)} frequencies
Target found at index: {found_index}
Operations: {steps}
Time: {elapsed_time:.6f} seconds
"""
        print(report)
    
    print('Report Completed.')

run_big_o_experiment()

""" Output:
                ------------------
----------------------Report----------------------

=== Big O Empirical Benchmark: Binary Search O(log n) ===
Input size: 1000 frequencies
Target found at index: 999
Operations: 10
Time: 0.000004 seconds


=== Big O Empirical Benchmark: Binary Search O(log n) ===
Input size: 10000 frequencies
Target found at index: 9999
Operations: 14
Time: 0.000004 seconds


=== Big O Empirical Benchmark: Binary Search O(log n) ===
Input size: 100000 frequencies
Target found at index: 99999
Operations: 17
Time: 0.000009 seconds


=== Big O Empirical Benchmark: Binary Search O(log n) ===
Input size: 10000000 frequencies
Target found at index: 9999999
Operations: 24
Time: 0.000021 seconds

Report Completed.
"""

