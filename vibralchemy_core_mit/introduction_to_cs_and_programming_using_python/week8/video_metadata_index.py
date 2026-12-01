"""
Build the indexed technical database for Vibralchemy. 
Design a master dictionary where each key is a video's unique code (e.g., "Video_07") 
and its value is a record containing its frequency and SEO tags. Write a defensive function 
that gracefully catches a KeyError if the user requests a nonexistent code.
"""
def prompt_video_id():
    video_id = input('Enter Video ID to search (e.g., Video_07): ')
    video_id.strip()
    return video_id


def build_video_database():
    database = {
    {
    "video_number": 1,
    "theme": "Miracle Tone – Cosmic Healing Meditation",
    "solfeggio_base_hz": 528,
    "binaural_left_hz": 528,
    "binaural_right_hz": 534,
    "detunement_lfo_hz": "Theta (6 Hz)",
    "chord_notes": "C2, C3, G3, C4 (Root Note Do/C - Cosmic Tuning A=444Hz)",
    "nature_soundscape": "Gentle Forest Rain",
    "color_palette_hex": "#010218, #000041, #00ffef",
    "visual_style": "3D Particle Starfield & Cyan Nebula",
    "audacity_pad_bb_recipe": {
      "left_channel_l_100": {
        "pistas_mono": 4,
        "pista_1_hz": 65.4,
        "pista_1_amp": 0.12,
        "pista_2_hz": 130.8,
        "pista_2_amp": 0.10,
        "pista_3_hz": 196.0,
        "pista_3_amp": 0.08,
        "pista_4_hz": 261.6,
        "pista_4_amp": 0.06
      },
      "right_channel_r_100": {
        "pistas_mono": 4,
        "pista_1_hz": 71.4,
        "pista_1_amp": 0.12,
        "pista_2_hz": 136.8,
        "pista_2_amp": 0.10,
        "pista_3_hz": 202.0,
        "pista_3_amp": 0.08,
        "pista_4_hz": 267.6,
        "pista_4_amp": 0.06
      },
    },
    "audacity_bowl_recipe": {
      "root_note": "C (Miraculous Frequency of Transformation)",
      "track_1_base_hz": 528.0,
      "track_1_amplitude": 0.40,
      "track_2_fifth_harmonic_hz": 792.0,
      "track_2_amplitude": 0.15,
      "track_3_bowl_beating_hz": 1320.0,
      "track_3_amplitude": 0.05,
      "effects_applied": "Phaser (LFO 0.1Hz, Depth 70, Dry/Wet 64, Output -1.0dB)"
    }
  },

{
    "video_number": 2,
    "theme": "Pure Harmony – Alpha Wave Meditation",
    "solfeggio_base_hz": 432,
    "binaural_left_hz": 432,
    "binaural_right_hz": 438,
    "detunement_lfo_hz": "Theta (6 Hz)",
    "chord_notes": "A1, A2, E3, A3 (Root Note La/A - Cosmic Tuning A=432Hz Standard)",
    "nature_soundscape": "Semi-Frozen Crystal River",
    "color_palette_hex": "#010215, #d4af37, #000026",
    "visual_style": "Golden Cosmic Nebula & Slow Starfield",
    "audacity_pad_bb_recipe": {
      "left_channel_l_100": {
        "pistas_mono": 4,
        "pista_1_hz": 55.0,
        "pista_1_amp": 0.12,
        "pista_2_hz": 110.0,
        "pista_2_amp": 0.10,
        "pista_3_hz": 164.8,
        "pista_3_amp": 0.08,
        "pista_4_hz": 220.0,
        "pista_4_amp": 0.06
      },
      "right_channel_r_100": {
        "pistas_mono": 4,
        "pista_1_hz": 61.0,
        "pista_1_amp": 0.12,
        "pista_2_hz": 116.0,
        "pista_2_amp": 0.10,
        "pista_3_hz": 170.8,
        "pista_3_amp": 0.08,
        "pista_4_hz": 226.0,
        "pista_4_amp": 0.06
      },
    },
    "audacity_bowl_recipe": {
      "root_note": "A (Natural Pythagorean Tuning)",
      "track_1_base_hz": 432.0,
      "track_1_amplitude": 0.40,
      "track_2_fifth_harmonic_hz": 648.0,
      "track_2_amplitude": 0.15,
      "track_3_bowl_beating_hz": 1080.0,
      "track_3_amplitude": 0.05,
      "effects_applied": "Phaser (LFO 0.1Hz, Depth 70, Dry/Wet 64, Output -1.0dB)"
    }
  },
  {
    "video_number": 3,
    "theme": "The Frequency of Gods – Divine Harmony Meditation",
    "solfeggio_base_hz": 963,
    "binaural_left_hz": 963,
    "binaural_right_hz": 969,
    "detunement_lfo_hz": "Theta (6 Hz)",
    "chord_notes": "B1, B2, F#3, B3 (Root Note Si/B - Cosmic Tuning A=444Hz)",
    "nature_soundscape": "Slaley Forest Conifer Wind",
    "color_palette_hex": "#010215, #8a2be2, #000029",
    "visual_style": "Advanced 3D Purple Nebula (Speed 0.04)",
    "audacity_pad_bb_recipe": {
      "left_channel_l_100": {
        "pistas_mono": 4,
        "pista_1_hz": 61.7,
        "pista_1_amp": 0.12,
        "pista_2_hz": 123.5,
        "pista_2_amp": 0.10,
        "pista_3_hz": 185.0,
        "pista_3_amp": 0.08,
        "pista_4_hz": 246.9,
        "pista_4_amp": 0.06
      },
      "right_channel_r_100": {
        "pistas_mono": 4,
        "pista_1_hz": 67.7,
        "pista_1_amp": 0.12,
        "pista_2_hz": 129.5,
        "pista_2_amp": 0.10,
        "pista_3_hz": 191.0,
        "pista_3_amp": 0.08,
        "pista_4_hz": 252.9,
        "pista_4_amp": 0.06
      },
    },
    "audacity_bowl_recipe": {
      "root_note": "B (Crown Frequency / Divine Connection)",
      "track_1_base_hz": 963.0,
      "track_1_amplitude": 0.40,
      "track_2_fifth_harmonic_hz": 1444.5,
      "track_2_amplitude": 0.15,
      "track_3_bowl_beating_hz": 2407.5,
      "track_3_amplitude": 0.05,
      "effects_applied": "Phaser (LFO 0.1Hz, Depth 70, Dry/Wet 64, Output -1.0dB)"
    }
  },
  {
    "video_number": 4,
    "theme": "Dissolve Fear & Anxiety – Divine Grounding Meditation",
    "solfeggio_base_hz": 396,
    "binaural_left_hz": 396,
    "binaural_right_hz": 402,
    "detunement_lfo_hz": "Theta (6 Hz)",
    "chord_notes": "G1, G2, D3, G3 (Root Note Sol/G - Cosmic Tuning A=444Hz)",
    "nature_soundscape": "Crackling Night Campfire",
    "color_palette_hex": "#010210, #3e1a00, #ff4500",
    "visual_style": "3D Cinematic Floating Embers & Dark Warm Nebula",
    "audacity_pad_bb_recipe": {
      "left_channel_l_100": {
        "pistas_mono": 4,
        "pista_1_hz": 49.0,
        "pista_1_amp": 0.12,
        "pista_2_hz": 98.0,
        "pista_2_amp": 0.10,
        "pista_3_hz": 146.8,
        "pista_3_amp": 0.08,
        "pista_4_hz": 196.0,
        "pista_4_amp": 0.06
      },
      "right_channel_r_100": {
        "pistas_mono": 4,
        "pista_1_hz": 55.0,
        "pista_1_amp": 0.12,
        "pista_2_hz": 104.0,
        "pista_2_amp": 0.10,
        "pista_3_hz": 152.8,
        "pista_3_amp": 0.08,
        "pista_4_hz": 202.0,
        "pista_4_amp": 0.06
      },
    },
    "audacity_bowl_recipe": {
      "root_note": "G (Sol Natural)",
      "track_1_base_hz": 396.0,
      "track_1_amplitude": 0.40,
      "track_2_fifth_harmonic_hz": 594.0,
      "track_2_amplitude": 0.15,
      "track_3_bowl_beating_hz": 990.0,
      "track_3_amplitude": 0.05,
      "effects_applied": "Phaser (LFO 0.1Hz, Depth 70, Dry/Wet 64, Output -1.0dB)"
    }
  },
  {
    "video_number": 5,
    "theme": "Harmonic Connections – Heart Chakra Harmonization",
    "solfeggio_base_hz": 639,
    "binaural_left_hz": 639,
    "binaural_right_hz": 645,
    "detunement_lfo_hz": "Theta (6 Hz)",
    "chord_notes": "F1, F2, C3, F3 (Root Note Fa/F - Cosmic Tuning A=444Hz)",
    "nature_soundscape": "Sequoyah Ancient River",
    "color_palette_hex": "#010215, #00ff87, #ffb6c1",
    "visual_style": "3D Fluid Geometry Pink Particles & Deep Emerald Nebula",
    "audacity_pad_bb_recipe": {
      "left_channel_l_100": {
        "pistas_mono": 4,
        "pista_1_hz": 43.6,
        "pista_1_amp": 0.12,
        "pista_2_hz": 87.3,
        "pista_2_amp": 0.10,
        "pista_3_hz": 130.8,
        "pista_3_amp": 0.08,
        "pista_4_hz": 174.6,
        "pista_4_amp": 0.06
      },
      "right_channel_r_100": {
        "pistas_mono": 4,
        "pista_1_hz": 49.6,
        "pista_1_amp": 0.12,
        "pista_2_hz": 93.3,
        "pista_2_amp": 0.10,
        "pista_3_hz": 136.8,
        "pista_3_amp": 0.08,
        "pista_4_hz": 180.6,
        "pista_4_amp": 0.06
      },
    },
    "audacity_bowl_recipe": {
      "root_note": "F (Fa Natural)",
      "track_1_base_hz": 639.0,
      "track_1_amplitude": 0.40,
      "track_2_fifth_harmonic_hz": 958.5,
      "track_2_amplitude": 0.15,
      "track_3_bowl_beating_hz": 1597.5,
      "track_3_amplitude": 0.05,
      "effects_applied": "Phaser (LFO 0.1Hz, Depth 70, Dry/Wet 64, Output -1.0dB)"
    }
  },
    }


def fetch_video_metadata(database, video_id):
    try:
        video_data = database[video_id] 
        return video_data
    except KeyError:
        print(f'The ID: {video_id} was not found in the index.')


def run_database_lookup():
    prompt_video_id()
    build_video_database()
    fetch_video_metadata(database, video_id)

run_database_lookup()