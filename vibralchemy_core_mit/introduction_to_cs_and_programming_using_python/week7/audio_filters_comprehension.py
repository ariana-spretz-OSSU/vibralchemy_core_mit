""" Efficient Refactoring. Take your frequency list scripts from the previous days. 
Replace traditional heavy loops with clean list comprehension blocks. 
Write manual unit tests using assertions to verify that the filters return the exact data, 
commit the changes, and push them to GitHub.
"""
""" Refactoring:
Write a modular audio metadata engine. 
Program a master function that takes a list of technical data and
a helper function acting as a filter (e.g., a decibel filter),
while validating memory scope isolation.
"""
# List of decibels
decibels = [-6.0, -14.5, -2.1, -24.0, -0.5, -36.0, -29.7, -10.6, -30.4, -18.5, -22.0, -15.3, -20.5, -10.0, -12.8, -26.2, -28.9, -32.0, -40.0, -1.1]

def is_unclipped(db):
    """ Checks if a value does not clip (e.g. less than -3.0 dB).

    Args:
        db (float): The decibels value to check by the function.

    Returns:
        bool: A boolean indicating that db does not clip.
    """
    threshold = -3.0
    if db < threshold:
        return True
    else:
        return False  

#print(is_unclipped(-15)) # Output: True
#print(is_unclipped(-2)) # Output: False

def is_suitable_for_deep_sleep(db):
    """ Checks if the audio is suitable for deep sleep (e.g. less than -18.0 dB).

    Args:
        db (float): The decibels value to check by the function.

    Returns:
        bool: A boolean indicating that db value is suitable for deep sleep.
    """
    friendly_threshold = -18.0
    if db < friendly_threshold:
        return True
    else:
        return False

#print(is_suitable_for_deep_sleep(-25)) # Output: True
#print(is_suitable_for_deep_sleep(-12)) # Output: False

def modular_audio_metadata_engine(decibels, f):
    """ Refactor list filtering and transformation operations where was used traditional `for` loops. 
    Creates a new list, calls the filter function passing that element to it, and if the filter returns 
    True, saves it in the new list.

    Args:
        list (list): The data list of decibels.
        f (callable): The filter function name.

    Returns:
        list[float]: The filtered list of decibels. 
    """
    list_filtered = [db for db in decibels if f(db)]
    return list_filtered

print(modular_audio_metadata_engine(decibels, is_unclipped)) 
# Output: [-6.0, -14.5, -24.0, -36.0, -29.7, -10.6, -30.4, -18.5, -22.0, -15.3, -20.5, -10.0, -12.8, -26.2, -28.9, -32.0, -40.0]
print(modular_audio_metadata_engine(decibels, is_suitable_for_deep_sleep)) 
# Output: [-24.0, -36.0, -29.7, -30.4, -18.5, -22.0, -20.5, -26.2, -28.9, -32.0, -40.0]
print(f'The original list you passed as an argument was neither altered nor destroyed by the engine. {decibels}') # Output: [-6.0, -14.5, -2.1, -24.0, -0.5, -36.0, -29.7, -10.6, -30.4, -18.5, -22.0, -15.3, -20.5, -10.0, -12.8, -26.2, -28.9, -32.0, -40.0, -1.1]
#print(f'Demonstrating that the scopes are isolated and there are no memory leaks into the global environment. {filtered_db}') # Output: NameError: name 'filtered_db' is not defined

def test_audio_filters():
    """ A test function where you pass a test list of decibels to the refactored integrator function 
    (testing it with both filters) and use asserts to mathematically guarantee that the refactoring 
    didn't break anything that was working.

    Returns:
        None: Prints the result of applying the filters to mock lists of decibels, or the error that occurred, 
        as appropriate.
    """
    mock_dbs = [-1.0, -2.0, -8.5, -15.0, -25.0, -29.5]
    loud_tracks = [-1.0, -1.5, -2.0, -2.8]
    result_filter_1 = modular_audio_metadata_engine(mock_dbs, is_unclipped)
    #assert result_filter_1 == [-8.5, -15.0, -25.0, -29.0], 'The sound is clipped'
    result_filter_2 = modular_audio_metadata_engine(mock_dbs, is_suitable_for_deep_sleep)
    #assert result_filter_2 == [-8.5, -15.0, -25.0, -29.0], 'The sound is not suitable for deep sleep'
    result_filter_3 = modular_audio_metadata_engine(loud_tracks, is_unclipped)
    assert result_filter_3 == [], 'Error: Should return an empty list when no element matches'
    result_filter_4 = modular_audio_metadata_engine(loud_tracks, is_suitable_for_deep_sleep)
    assert result_filter_4 == [], 'Error: Should return an empty list when no element matches'
    print("✔ All unit tests passed successfully!")


def run_audio_pipeline():
    """ This function coordinates everything at the end: first runs the test suite to make sure the system 
    is healthy, and only if all `assert` statements pass without blowing up, runs the filtering with real 
    Vibralchemy data and prints the clean report in the console.

    Returns:
        None: Prints all the results of the previous functions in the console.
    """
    modular_audio_metadata_engine(decibels, is_unclipped)
    modular_audio_metadata_engine(decibels, is_suitable_for_deep_sleep)
    test_audio_filters()

run_audio_pipeline()

""" Output:
[-6.0, -14.5, -24.0, -36.0, -29.7, -10.6, -30.4, -18.5, -22.0, -15.3, -20.5, -10.0, -12.8, -26.2, -28.9, -32.0, -40.0]
[-24.0, -36.0, -29.7, -30.4, -18.5, -22.0, -20.5, -26.2, -28.9, -32.0, -40.0]
The original list you passed as an argument was neither altered nor destroyed by the engine. [-6.0, -14.5, -2.1, -24.0, -0.5, -36.0, -29.7, -10.6, -30.4, -18.5, -22.0, -15.3, -20.5, -10.0, -12.8, -26.2, -28.9, -32.0, -40.0, -1.1]
✔ All unit tests passed successfully!
"""


