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
    "pad_software": "Audacity Native Tone Generator",
    "chord_notes": "C2, C3, G3, C4 (Root Note Do/C - Cosmic Tuning A=444Hz)",
    "nature_soundscape": "Gentle Forest Rain (Lluvia fina de bosque)",
    "color_palette_hex": "#010218, #000041, #00ffef (Cian Eléctrico / Espacio Profundo)",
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
      "global_processing": "Mix and Render to Stereo, Reverb Room Size 90%, Fader Volume -12dB to -15dB"
    },
    "audacity_bowl_recipe": {
      "root_note": "C (Do Natural - Frecuencia Milagrosa de Transformación)",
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
    "pad_software": "Audacity Native Tone Generator",
    "chord_notes": "A1, A2, E3, A3 (Root Note La/A - Cosmic Tuning A=432Hz Standard)",
    "nature_soundscape": "Semi-Frozen Crystal River (Río semi-congelado de montaña)",
    "color_palette_hex": "#010215, #d4af37, #000026 (Oro Cósmico / Noche Sagrada)",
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
      "global_processing": "Mix and Render to Stereo, Reverb Room Size 90%, Fader Volume -12dB to -15dB"
    },
    "audacity_bowl_recipe": {
      "root_note": "A (La Natural - Afinación Pitagórica Natural)",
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
    "pad_software": "Audacity Native Tone Generator",
    "chord_notes": "B1, B2, F#3, B3 (Root Note Si/B - Cosmic Tuning A=444Hz)",
    "nature_soundscape": "Slaley Forest Conifer Wind (Viento tridimensional en pinos ORTF)",
    "color_palette_hex": "#010215, #8a2be2, #000029 (Aura Violeta / Amatista Mística)",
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
      "global_processing": "Mix and Render to Stereo, Reverb Room Size 90%, Fader Volume -12dB to -15dB"
    },
    "audacity_bowl_recipe": {
      "root_note": "B (Si Natural - Frecuencia de la Corona / Conexión Divina)",
      "track_1_base_hz": 963.0,
      "track_1_amplitude": 0.40,
      "track_2_fifth_harmonic_hz": 1444.5,
      "track_2_amplitude": 0.15,
      "track_3_bowl_beating_hz": 2407.5,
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