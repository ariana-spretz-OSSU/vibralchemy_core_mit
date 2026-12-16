import matplotlib.pyplot as plt

def render_attenuation_telemetry(video_obj, attenuation_curve):
    """Plot the attenuation curve, save the PNG chart, and display it.

    Args:
        video_obj (VideoSolfeggio): Video metadata object providing theme, frequency, and identifier.
        attenuation_curve (list[float]): Decibel attenuation values sampled every 0.5 hours.

    Returns:
        None: Saves the chart image to disk and displays the plot.
    """
    hours = [i * 0.5 for i in range(len(attenuation_curve))]
    plt.plot(hours, attenuation_curve, marker="o", color="purple")
    plt.title(f"Vibralchemy Telemetry: {video_obj.get_theme()} ({video_obj.get_frequency()} Hz)")
    plt.xlabel("Playback Time (Hours)")
    plt.ylabel("Fader Attenuation (dB)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.savefig(f"telemetry_{video_obj.get_video_id()}.png", dpi=300)
    plt.show()

def run_visualizer_test():
    """ Imports `VideoSolfeggio` to verify that the chart window opens and exports the `.png`.

    Returns:
        None: Opens the chart window and exports the `png`.
    """
    from models import VideoSolfeggio
    sample_video = VideoSolfeggio("video_01", "Miracle Tone", 528.0, 8.0, "Gentle Forest Rain", ("528Hz", "theta waves"))
    sample_curve = [0.0, -7.5, -15.0, -22.5, -30.0]
    render_attenuation_telemetry(sample_video, sample_curve)

if __name__ == "__main__":
    run_visualizer_test()
