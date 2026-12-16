""" Write a master class called VideoSolfeggio. 
Initialize private attributes to protect __frequency and __duration. 
Program public methods (getters/setters) to ensure that no one can inject invalid data into the mixing 
hardware.
"""
class VideoSolfeggio(object):
    """ A designed class to save information about a video.
    """
    def __init__(self, title, frequency, duration):
        """ Initialize self with title, frequency and duration.
        """
        self.__frequency = frequency
        self.__duration = duration
        self.title = title
        
    def get_frequency(self):
        """ Gets the frequency of self.
            
            Returns the frequency of self.
        """
        return self.__frequency
        
    def get_duration(self):
        """ Gets the duration of self.
        
            Returns the duration of self.
        """
        return self.__duration
        
    def set_frequency(self, new_frequency):
        """ Set new frequency.

        Args:
            new_frequency (float): It is the new frequency to set. 
        
        Returns:
            float | None: Changes the frequency of self if it's between 0 and 20000 hz. Otherwise returns 
            a ValueError.
        """
        if new_frequency <= 0:
            raise ValueError('The frequency is out of range.')
        elif new_frequency > 20000:
            raise ValueError('The frequency is out of range.')
        else:
            self.__frequency = new_frequency
            return self.__frequency
            
    def set_duration(self, new_duration):
        """ Set new duration.
        
        Args: 
            new_duration (float): It is the new duration to set. 

        Returns:
            float | None: Changes the duration of self if it's greater than 0. Otherwise returns a ValueError.
        """
        if new_duration < 0:
            raise ValueError('The duration is out of range.')
        else:
            self.__duration = new_duration
            return self.__duration
            
    def __str__(self):
        """ A VideoSolfeggio's string representation.
        """
        return (
            f"Title: {self.title}\n"
            f"Frequency: {self.__frequency}\n"
            f"Duration: {self.__duration}"
        )


def run_oop_simulation():
    """ Instantiates a valid VideoSolfeggio object (e.g., "Miracle Tone", 528, 60) and prints it using __str__.
    Modifies its frequency validly using the setter (set_frequency(432)) and verifies the change with the 
    getter.
    Attempts to inject corrupted data through the setter (e.g., set_frequency(-100)) inside a try / except 
    ValueError block to demonstrate in the console that the object rejects invalid data without crashing.
    
    Returns:
        None: A string representation of the object with the changes applied, or an error message, as applicable.
    """
    Video_01 = VideoSolfeggio("Miracle Tone", 888, 60)
    print(f"Original Video:\n{Video_01}")
    Video_01.set_frequency(528)
    Video_01.get_frequency()
    print("______________________________")
    print(f"Video with new frequency:\n{Video_01}")
    print("______________________________")

    try:
        Video_01.set_frequency(-444)
    except ValueError as err:
        print(f'Set frequency Error: {err}')
    finally:
        print(f"Actual Video:\n{Video_01}") 

run_oop_simulation()

""" Output:
Original Video:
Title: Miracle Tone
Frequency: 888
Duration: 60
______________________________
Video with new frequency:
Title: Miracle Tone
Frequency: 528
Duration: 60
______________________________
Set frequency Error: The frequency is out of range.
Actual Video:
Title: Miracle Tone
Frequency: 528
Duration: 60
"""

