""" Create a base class called `AudioClip`. Using strict MIT inheritance, create the subclasses 
`SingingBowlClip` and `NatureClip`. 
Use polymorphism: program a method to calculate gain, making `SingingBowlClip` subtract volume based on time 
and `NatureClip` keep the acoustic shield stable.
"""
class AudioClip(object):
    """ It is the generic blueprint that centralizes the common attributes and behaviors of any Vibralchemy 
    audio track to avoid repeating code (DRY principle).
    """
    def __init__(self, name, base_gain_db):
        """ Initialize self with name and base gain db.
        """
        self.__name = name
        self.__base_gain_db = base_gain_db
    
    def get_name(self):
        """ Gets the name of self.
        
        Returns the name of self.
        """
        return self.__name
        
    def get_base_gain_db(self):
        """ Gets the base gain db of self.
        
        Returns the base gain db of self.
        """
        return self.__base_gain_db
    
    def calculate_gain(self):
        """ The Base Polymorphic Method.
        
        Returns: 
            float: The base gain intact.
        """
        return self.get_base_gain()
    
class SingingBowlClip(AudioClip):
    """ A subclass of AudioClip. Overrides the method calculate_gain.
    """
    def __init__(self, name, base_gain_db, decay_rate):
        """ Initialize self with the parent atributes and add decay rate.
        """
        super().__init__(name, base_gain_db)
        self.__decay_rate = decay_rate

    def calculate_gain(self, elapsed_minutes):
        """ Calculate a gain that decreases proportionally to the elapsed minutes.

        Args:
            elapsed_minutes (int): The amount of elapsed time that the singing bowl is playing.

        Returns:
            float | none: The gain that decreases proportionally to the elapsed minutes or raises 
            a ValueError.
        """
        calc_gain = self.get_base_gain_db() - (self.__decay_rate * elapsed_minutes)
        if calc_gain <= -60:
            raise ValueError
        else:
            return calc_gain 
                   
class NatureClip(AudioClip):
    """ A subclass of AudioClip. Overrides the method calculate_gain.
    """
    def __init__(self, name, base_gain_db):
        """ Initialize self with the parent atributes.
        """
        super().__init__(name, base_gain_db)
    
    def calculate_gain(self):
        """ It ignores time decay and always returns the stable base gain unchanged. 
            
            Returns:
                float: The base gain unchanged.
        """
        return self.get_base_gain_db()

def run_mixer_polymorphism():
    """ Instantiate a SingingBowlClip object and a NatureClip object, put both of them inside the same mix 
    list, iterates over the list (simulating that 10 minutes have passed).

    Returns:
        None: Print the initial base gain and current gain of both objects in the console.
    """
    bowl = SingingBowlClip('Bowl_528Hz', -6.0, 0.5)
    nature = NatureClip('Gentle_Rain', -12.0)
    mixer_tracks = [bowl, nature]
    for track in mixer_tracks:
        current_gain = track.calculate_gain(10)
        print(f'{track.get_name()} initial base gain: {track.get_base_gain_db()} dB, current gain: {current_gain} dB')

run_mixer_polymorphism()

""" Output:
Bowl_528Hz initial base gain: -6.0 dB, current gain: -11.0 dB
Gentle_Rain initial base gain: -12.0 dB, current gain: -12.0 dB
"""

