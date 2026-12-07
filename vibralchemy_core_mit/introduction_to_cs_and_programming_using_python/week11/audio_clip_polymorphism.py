"""
Create a base class called `AudioClip`. Using strict MIT inheritance, create the subclasses `ClipCuenco` and `ClipNaturaleza`. 
Use polymorphism: program a method to calculate gain, making `ClipCuenco` subtract volume based on time and `ClipNaturaleza` 
keep the acoustic shield stable.
"""
class AudioClip(object):
    def __init__(self, name, base_gain_db):
        self.__name = name
        self.__base_gain_db = base_gain_db
    
    def get_name(self):
        return self.__name
        
    def get_base_gain_db(self):
        return self.__base_gain_db
    
    def calculate_gain(self):
        return self.get_base_gain()
    
class SingingBowlClip(AudioClip):
    def __init__(self, name, base_gain_db, decay_rate):
        super().__init__(name, base_gain_db)
        self.__decay_rate = decay_rate

    def calculate_gain(self, elapsed_minutes):
        calc_gain = self.get_base_gain_db() - (self.__decay_rate * elapsed_minutes)
        if calc_gain <= -60:
            raise ValueError
        else:
            return calc_gain 
                   
class NatureClip(AudioClip):
    def __init__(self, name, base_gain_db):
        super().__init__(name, base_gain_db)
    
    def calculate_gain(self, elapsed_minutes):
        return self.get_base_gain_db()

def run_mixer_polymorphism():
    bowl = SingingBowlClip('Bowl_528Hz', -6.0, 0.5)
    nature = NatureClip('Gentle_Rain', -12.0)
    mixer_tracks = [bowl, nature]
    for track in mixer_tracks:
        current_gain = track.calculate_gain(10)
        print(f'{track.get_name()} initial base gain: {track.get_base_gain_db()} dB, current gain: {current_gain} dB')

run_mixer_polymorphism()

"""
Output:
Bowl_528Hz initial base gain: -6.0 dB, current gain: -11.0 dB
Gentle_Rain initial base gain: -12.0 dB, current gain: -12.0 dB
"""