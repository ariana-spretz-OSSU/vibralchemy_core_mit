from io_handler import load_video_catalog, lookup_video_by_id
from audio_processor import calculate_hourly_step, generate_attenuation_curve
from visualizer import render_attenuation_telemetry

def run_vibralchemy_core_judge():
    """ Orchestrate the interactive video audit and attenuation telemetry workflow.
    Loads the frequency catalog from CSV, prompts the user for a valid video ID,
    prints the video's technical summary, computes its decibel attenuation curve,
    and renders/exports the telemetry chart. Handles runtime errors gracefully and
    always prints a session-closed message on exit.

    Returns:
        None: Prints the video's technical summary or a runtime error message if applicable. And always prints
        a session-closed message on exit.
    """
    try:
        catalog = load_video_catalog("frequencies_chart.csv")

        if not catalog:
            print("")
            return
        else:
            print(list(catalog.keys()))
            video_id = input("Enter Video ID to audit (e.g., video_01): ").strip()
            video_id.strip()
            selected_video = lookup_video_by_id(catalog, video_id)
            if selected_video is None:
                print(f"Index Lookup Warning: Video ID '{video_id}' does not exist in the catalog.")
                return
            print(selected_video)
            selected_video.get_duration()
            step = calculate_hourly_step(selected_video.get_duration())
            curve = generate_attenuation_curve(0.0, step)
            render_attenuation_telemetry(selected_video, curve)
    except Exception as err:
        print(f"Critical System Error: Unexpected failure during execution -> {err}")
    finally:
        print("Vibralchemy Core Judge v1.0 session closed.")

if __name__ == "__main__":
    run_vibralchemy_core_judge()


