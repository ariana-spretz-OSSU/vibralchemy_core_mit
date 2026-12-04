"""
Build the indexed technical database for Vibralchemy. 
Design a master dictionary where each key is a video's unique code (e.g., "Video_07") 
and its value is a record containing its frequency and SEO tags. Write a defensive function 
that gracefully catches a KeyError if the user requests a nonexistent code.
"""
def prompt_video_id():
    video_id = input('Enter Video ID to search (e.g., Video_01): ')
    video_id.strip()
    return video_id


def build_video_database():
    database = {
        "Video_01": {
            "theme": "Miracle Tone – Cosmic Healing Meditation",
            "solfeggio_base_hz": 528,
            "binaural_left_hz": 528,
            "binaural_right_hz": 534,
            "detunement_lfo_hz": "Theta (6 Hz)",
            "chord_notes": "C2, C3, G3, C4 (Root Note Do/C - Cosmic Tuning A=444Hz)",
            "nature_soundscape": "Gentle Forest Rain",
            "bowl_root_note": "C (Miraculous Frequency of Transformation)",
            "seo_tags": ("528Hz", "miracle tone", "cosmic healing", "theta waves")
        },
        "Video_02": {
            "theme": "Pure Harmony – Alpha Wave Meditation",
            "solfeggio_base_hz": 432,
            "binaural_left_hz": 432,
            "binaural_right_hz": 438,
            "detunement_lfo_hz": "Theta (6 Hz)",
            "chord_notes": "A1, A2, E3, A3 (Root Note La/A - Cosmic Tuning A=432Hz Standard)",
            "nature_soundscape": "Semi-Frozen Crystal River",
            "bowl_root_note": "A (Natural Pythagorean Tuning)",
            "seo_tags": ("432Hz", "pure harmony", "alpha wave", "pythagorean tuning")
        },
        "Video_03": {
            "theme": "The Frequency of Gods – Divine Harmony Meditation",
            "solfeggio_base_hz": 963,
            "binaural_left_hz": 963,
            "binaural_right_hz": 969,
            "detunement_lfo_hz": "Theta (6 Hz)",
            "chord_notes": "B1, B2, F#3, B3 (Root Note Si/B - Cosmic Tuning A=444Hz)",
            "nature_soundscape": "Slaley Forest Conifer Wind",
            "bowl_root_note": "B (Crown Frequency / Divine Connection)",
            "seo_tags": ("963Hz", "frequency of gods", "crown chakra", "divine harmony")
        },
        "Video_04": {
            "theme": "Dissolve Fear & Anxiety – Divine Grounding Meditation",
            "solfeggio_base_hz": 396,
            "binaural_left_hz": 396,
            "binaural_right_hz": 402,
            "detunement_lfo_hz": "Theta (6 Hz)",
            "chord_notes": "G1, G2, D3, G3 (Root Note Sol/G - Cosmic Tuning A=444Hz)",
            "nature_soundscape": "Crackling Night Campfire",
            "bowl_root_note": "G (Sol Natural)",
            "seo_tags": ("396Hz", "dissolve fear", "grounding meditation", "root chakra")
        },
        "Video_05": {
            "theme": "Harmonic Connections – Heart Chakra Harmonization",
            "solfeggio_base_hz": 639,
            "binaural_left_hz": 639,
            "binaural_right_hz": 645,
            "detunement_lfo_hz": "Theta (6 Hz)",
            "chord_notes": "F1, F2, C3, F3 (Root Note Fa/F - Cosmic Tuning A=444Hz)",
            "nature_soundscape": "Sequoyah Ancient River",
            "bowl_root_note": "F (Fa Natural)",
            "seo_tags": ("639Hz", "heart chakra", "harmonic connections", "solfeggio")
        }
    }
    return database

def fetch_video_metadata(database, video_id):
    try:
        video_data = database[video_id] 
        if video_data:
            print(f"=== {video_id} ===")
            for k, v in video_data.items():
                if isinstance(v, tuple):
                    formated_value = ", ".join(str(x) for x in v)
                    print(f"  {k}: {formated_value}")
                else:
                    print(f"  {k}: {v}")
        return video_data

    except KeyError:
        print(f'The ID: {video_id} was not found in the index.')


def run_database_lookup():
    vibralchemy_db = build_video_database()
    video_id = prompt_video_id()
    fetch_video_metadata(vibralchemy_db, video_id)

run_database_lookup()