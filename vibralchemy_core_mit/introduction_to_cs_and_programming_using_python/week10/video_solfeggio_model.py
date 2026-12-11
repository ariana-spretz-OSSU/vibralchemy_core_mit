"""
Write a master class called VideoSolfeggio. 
Initialize private attributes to protect __frequency and __duration. 
Program public methods (getters/setters) to ensure that no one can inject invalid data into the mixing hardware.
"""
class VideoSolfeggio(object):
    def __init__(self, title, frequency, duration):
        self.__frequency = frequency
        self.__duration = duration
        self.title = title
        
    def get_frequency(self):
        return self.__frequency
        
    def get_duration(self):
        return self.__duration
        
    def set_frequency(self, new_frequency):
        if new_frequency <= 0:
            raise ValueError('The frequency is out of range.')
        elif new_frequency > 20000:
            raise ValueError('The frequency is out of range.')
        else:
            self.__frequency = new_frequency
            return self.__frequency
            
    def set_duration(self, new_duration):
        if new_duration < 0:
            raise ValueError('The duration is out of range.')
        else:
            self.__duration = new_duration
            return self.__duration
            
    def __str__(self):
        return (
            f"Title: {self.title}\n"
            f"Frequency: {self.__frequency}\n"
            f"Duration: {self.__duration}"
        )


def run_oop_simulation():
    Video_01 = VideoSolfeggio("Miracle Tone", 888, 60)
    print(Video_01)
    Video_01.set_frequency(528)
    Video_01.get_frequency()
            
    try:
        Video_01.set_frequency(-444)
    except ValueError as err:
        print(f'Set frequency Error: {err}')
    finally:
        print(Video_01)       
run_oop_simulation()

"""
Title: Miracle Tone
Frequency: 888
Duration: 60
Title: Miracle Tone
Frequency: 528
Duration: 60
Set frequency Error: The frequency is out of range.
"""