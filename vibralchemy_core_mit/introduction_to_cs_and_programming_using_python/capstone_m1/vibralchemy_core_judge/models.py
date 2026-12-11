class VideoSolfeggio(object):
    def __init__(self, video_id, theme, frequency_base_hz, duration_hours, nature_soundscape, seo_tags):
        self.__video_id = video_id
        self.__theme = theme
        self.set_frequency(frequency_base_hz)
        self.set_duration(duration_hours)
        self.__nature_soundscape = nature_soundscape
        self.__seo_tags = tuple(seo_tags)
    
    def get_video_id(self):
        return self.__video_id
    
    def get_theme(self):
        return self.__theme
      
    def get_frequency(self):
        return self.__frequency_base_hz
        
    def get_duration(self):
        return self.__duration_hours
    
    def get_nature_soundscape(self):
        return self.__nature_soundscape
    
    def get_seo_tags(self):
        return self.__seo_tags
        
    def set_frequency(self, new_hz):
        if not (0 < new_hz <= 20000):
            raise ValueError("Invalid Frequency Error: Base Hz must be strictly between 0 and 20,000 Hz.")
        else:
            self.__frequency_base_hz = new_hz
            return self.__frequency_base_hz
            
    def set_duration(self, new_hours):
        if new_hours <= 0:
            raise ValueError("Invalid Duration Error: Video duration must be strictly greater than 0 hours.")
        else:
            self.__duration_hours = new_hours
            return self.__duration_hours
            
    def __str__(self):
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
        Video_01 = VideoSolfeggio("01", "Miracle Tone", 888, 60, "Gentle Forest Rain", ("miracle tone", "cosmic healing" ,"theta waves"))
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


