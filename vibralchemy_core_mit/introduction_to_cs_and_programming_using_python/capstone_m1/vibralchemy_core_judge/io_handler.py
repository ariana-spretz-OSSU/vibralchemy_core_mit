from models import VideoSolfeggio

def load_video_catalog(filepath):
    """ Loads a frequency catalog from a CSV file into a dictionary.
    Reads rows safely using a `try` / `except` / `finally` structure,
    instantiates `VideoSolfeggio` objects, and indexes them by `video_id`
    for O(1) lookup. Handles missing files and malformed rows without crashing,
    logs completion in `finally`, and returns the catalog dictionary.

    Args:
        filepath (str): Path to the CSV file (e.g., "frequencies_chart.csv").

    Returns:
        dict[str, VideoSolfeggio]: Dictionary mapping each `video_id` to its
        corresponding `VideoSolfeggio` instance.
    """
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
    """ Look up a video record in the catalog by its identifier.

    Args:
        catalog (dict[str, VideoSolfeggio]): Mapping from video IDs to video records.
        video_id (str): Identifier code of the video to look up.

    Returns:
        VideoSolfeggio | None: The matching video record, or None if `video_id` is not found in `catalog`.
    """
    try:
        return catalog[video_id]
    except KeyError:
        return None

def run_io_test():
    """ Runs integration checks for catalog loading and ID lookup behavior.
    Verifies disk loading from `"frequencies_chart.csv"`, prints the number of
    loaded videos, checks an O(1) lookup for an existing ID (`"Video_01"`) by
    printing its technical sheet when found, and checks a missing ID
    (`"Video_99"`) to confirm it returns `None` without crashing.

    Returns:
        None: Prints the number of loaded videos, printing the video technical sheet when found or `None` 
        otherwise.
    """
    catalog = load_video_catalog("frequencies_chart.csv")
    len_catalog = len(catalog)
    print(f"The length of the catalog is: {len_catalog}")
    video = lookup_video_by_id(catalog, "video_02")
    if video is not None:
        print(video)
    else:
        missing = lookup_video_by_id(catalog, "video_99")
        print(missing)

if __name__ == "__main__":
    run_io_test()