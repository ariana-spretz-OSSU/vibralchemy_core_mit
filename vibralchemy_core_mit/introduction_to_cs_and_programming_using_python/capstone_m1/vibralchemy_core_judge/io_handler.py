from models import VideoSolfeggio

def load_video_catalog(filepath):
    try:
        with open(filepath, mode="r", encoding="utf-8") as file:
            catalog = {}
            next(file)
            for line in file:
                line.strip()
                if not line:
                    continue
                parts = line.split(",")
                video_id = parts[0].strip()
                theme = parts[1].strip()
                frequency = float(parts[2].strip())
                duration = float(parts[3].strip())
                soundscape = parts[4].strip()
                tags_tuple = tuple(parts[5].strip().split(";"))
                video_obj = VideoSolfeggio(video_id, theme, frequency, duration, soundscape, tags_tuple)
                catalog[video_id] = video_obj
    except FileNotFoundError:
        print(f"Critical I/O Error: The catalog file '{filepath}' was not found on disk.")
    except (ValueError, IndexError) as err:
        print(f"Data Parsing Error: Corrupted row or invalid audio metric detected in CSV -> {err}")
    finally:
        print("I/O Disk operation completed. Closing catalog loader.")
        return catalog
    
def lookup_video_by_id(catalog, video_id):
    try:
        return catalog[video_id]
    except KeyError:
        return None

def run_io_test():
    catalog = load_video_catalog("frequencies_chart.csv")
    print(len(catalog))
    video = lookup_video_by_id(catalog, "video_01")
    if video is not None:
        print(video)
    else:
        missing = lookup_video_by_id(catalog, "video_99")
        print(missing)

if __name__ == "__main__":
    run_io_test()