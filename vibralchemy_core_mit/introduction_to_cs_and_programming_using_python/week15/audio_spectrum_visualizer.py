""" Install the `matplotlib` visualization library with `pip install matplotlib`. 
Write a test script that loads a file with a partial numerical audio dataset, 
sorts it using manual logic, and invokes the plotting commands (`plt.plot()`, `plt.show()`) 
to interactively render Asset Activity on your screen. Sync it with Git.
"""
import matplotlib.pyplot as plt

def load_audio_data(filepath):
    """ Reads the .csv file.
    
    Args: 
        filepath (float): The content of the .csv file.
    
    Returns:
        list[float]: The unsorted list of floats.
    """
    with open(filepath, "r") as file:
        data = []
        for line in file:
            line_strip = line.strip()
            float_line = float(line_strip)
            data.append(float_line)
        return data
    
def manual_sort_ascending(data): 
    """ Sorts a copy of the list using Selection Sort algorithm.

    Args:
        data (float): The list of frequencies to be sorted.

    Returns:
        list[float]: The list sorted.
    """
    sorted_data = data[:]
    for i in range(len(sorted_data) - 1):
        min_index = i
        for j in range(i + 1, len(sorted_data)):
            if sorted_data[j] < sorted_data[min_index]:
                min_index = j
        sorted_data[i], sorted_data[min_index] = sorted_data[min_index], sorted_data[i]
    return sorted_data

def render_activity_chart(sorted_data):
    """ Configures and prepares the plot.
    
    Args:
        sorted_data (list): The list of values to be plotted.
    
    Returns: 
        None: Saves the chart image to disk and displays the plot.
    """
    plt.plot(sorted_data, marker="o", color="purple")
    plt.title("Vibralchemy - Sorted Audio Asset Activity")
    plt.xlabel("Sample Index")
    plt.ylabel("Peak Frequency (Hz)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.savefig("sorted_audio_activity.png", dpi=300)
    plt.show()

def run_visualizer_pipeline():
    """ Orchestrates the three previous functions and displays the plot.

    Returns:
        None: Shows the plot on screen and saves the resulting image.
    """
    filepath = "raw_audio_metrics.csv"
    loading = load_audio_data(filepath)
    process_data = manual_sort_ascending(loading)
    chart = render_activity_chart(process_data)
    return chart

run_visualizer_pipeline()
