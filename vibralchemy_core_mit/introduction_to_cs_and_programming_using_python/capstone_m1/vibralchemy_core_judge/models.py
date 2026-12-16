class VideoSolfeggio(object):
    """ A designed class to save information about a video.
    """
    def __init__(self, video_id, theme, frequency_base_hz, duration_hours, nature_soundscape, seo_tags):
        """Initialize a video solfeggio record and validate frequency and duration.

        Delegates frequency and duration assignment to their corresponding setters
        so validation runs immediately upon instantiation.

        Args:
            video_id (str): Unique video identifier.
            theme (str): Topic or intention of the video.
            frequency_base_hz (float): Base solfeggio frequency in hertz.
            duration_hours (float): Video duration in hours.
            nature_soundscape (str): Background nature soundscape description.
            seo_tags (list[str] | tuple[str, ...]): SEO keywords associated with the video.
        """
        self.__video_id = video_id
        self.__theme = theme
        self.set_frequency(frequency_base_hz)
        self.set_duration(duration_hours)
        self.__nature_soundscape = nature_soundscape
        self.__seo_tags = tuple(seo_tags)

    def get_video_id(self) -> str:
        """Return the video identifier.

        Returns:
            str: Unique video identifier.
        """
        return self.__video_id

    def get_theme(self) -> str:
        """Return the video theme.

        Returns:
            str: Topic or intention of the video.
        """
        return self.__theme

    def get_frequency(self) -> float:
        """Return the base frequency in hertz.

        Returns:
            float: Base frequency in Hz.
        """
        return self.__frequency_base_hz

    def get_duration(self) -> float:
        """Return the video duration in hours.

        Returns:
            float: Duration in hours.
        """
        return self.__duration_hours

    def get_nature_soundscape(self) -> str:
        """Return the nature soundscape description.

        Returns:
            str: Nature soundscape label or description.
        """
        return self.__nature_soundscape

    def get_seo_tags(self) -> tuple[str, ...]:
        """Return the stored SEO tags as an immutable tuple.

        Returns:
            tuple[str, ...]: Tuple of SEO tag strings.
        """
        return self.__seo_tags
        
    def set_frequency(self, new_hz):
        """ Updates the frequency if it is within the safe audible spectrum; otherwise, raises a ValueError 
        with a clear message.
        
        Args:
            new_hz (float): It is the new frequency to set. 
        
        Returns:
            float: Changes the frequency, or raises a ValueError if out of range.
        """
        if not (0 < new_hz <= 20000):
            raise ValueError("Invalid Frequency Error: Base Hz must be strictly between 0 and 20,000 Hz.")
        else:
            self.__frequency_base_hz = new_hz
            return self.__frequency_base_hz
            
    def set_duration(self, new_hours):
        """ Updates the duration if is strictly positive. If it is zero or negative, raises a ValueError.
        
        Args:
            new_hours (float): It is the new duration to set. 
        
        Returns:
            float: Changes the frequency, or raises a ValueError if out of range.
        """
        if new_hours <= 0:
            raise ValueError("Invalid Duration Error: Video duration must be strictly greater than 0 hours.")
        else:
            self.__duration_hours = new_hours
            return self.__duration_hours
            
    def __str__(self):
        """ A VideoSolfeggio's string representation.
        
        Returns:
            str: A multi-line string formatted in an executive style with the full technical sheet of the 
        video.
        """
        return (
            f"Video Id: {self.__video_id}\n"
            f"Theme: {self.__theme}\n"
            f"Frequency: {self.__frequency_base_hz} hz\n"
            f"Duration: {self.__duration_hours} hours\n"
            f"Nature Soundscape: {self.__nature_soundscape}\n"
            f"SEO Tags: {self.__seo_tags}"
        )

if __name__ == "__main__":

    def run_oop_simulation():
        """ Instantiates a valid VideoSolfeggio object (e.g., "01", "Miracle Tone", 888, 60, "Gentle Forest Rain",
        ("miracle tone", "cosmic healing" ,"theta waves")) and prints it using __str__.
        Modifies its frequency validly using the setter and verifies the change with the getter.
        Attempts to inject corrupted data through the setter inside a try / except ValueError block 
        to demonstrate in the console that the object rejects invalid data without crashing.
        
        Returns:
            None: A string representation of the object with the changes applied, or an error message, 
            as applicable.
        """
        Video_01 = VideoSolfeggio("01", "Miracle Tone", 888, 60, "Gentle Forest Rain", ("miracle tone", "cosmic healing" ,"theta waves"))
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


