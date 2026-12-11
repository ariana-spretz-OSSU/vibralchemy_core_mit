# Vibralchemy Core Judge v1.0

**Milestone 1 Capstone Project — MIT 6.0001 / 6.100L Computer Science Core**

An industrial data persistence, asymptotic performance analysis, and neuroacoustic telemetry system designed to validate, index, and model biological fader attenuation curves for Solfeggio and binaural audio tracks.

---

## System Architecture

The project follows **Clean Code** principles and **Separation of Concerns (SoC)**, structured into modular single-responsibility components:

* **`frequencies_chart.csv`**: Persistent physical catalog containing raw audio track metadata (`video_id`, `theme`, `frequency_base_hz`, `duration_hours`, `nature_soundscape`, `seo_tags`).
* **`models.py`**: Defines the `VideoSolfeggio` class using strict OOP encapsulation (`__` private attributes), controlled mutators (`set_frequency`, `set_duration`), immutable `tuple` storage for SEO tags, and custom `__str__` formatting.
* **`io_handler.py`**: Implements defensive disk I/O (`try / except / finally`) to parse the CSV file and map `VideoSolfeggio` instances into an $O(1)$ hash-indexed dictionary.
* **`audio_processor.py`**: Pure recursive engine (`generate_attenuation_curve`) that computes progressive decibel attenuation across playback hours, enforcing an inflexible base case at `-30.0 dB`.
* **`visualizer.py`**: Telemetry rendering module powered by `matplotlib` that plots and exports high-resolution (`300 DPI`) attenuation curves.
* **`main.py`**: Entry-point orchestrator coordinating user queries, defensive error handling, recursive processing, and live visual output.

---

## Object-Oriented Schema (`VideoSolfeggio`)

| Attribute / Method | Visibility | Type / Signature | Purpose |
| :--- | :--- | :--- | :--- |
| `__video_id` | Private | `str` | Unique identifier for $O(1)$ dictionary indexing |
| `__theme` | Private | `str` | Session title and acoustic theme |
| `__frequency_base_hz` | Private | `float` | Validated carrier frequency ($0 < \text{Hz} \leq 20,000$) |
| `__duration_hours` | Private | `float` | Validated playback duration ($\text{hours} > 0$) |
| `__nature_soundscape` | Private | `str` | Ambient environmental layer |
| `__seo_tags` | Private | `tuple[str, ...]` | Immutable metadata record protecting base tags |
| `set_frequency(new_hz)` | Public | `None` (raises `ValueError`) | Hardware guard preventing out-of-range frequencies |
| `set_duration(new_hours)` | Public | `None` (raises `ValueError`) | Contract guard preventing zero or negative durations |
| `__str__()` | Public | `str` | Formats human-readable technical specification sheets |

---

## Asymptotic Complexity Analysis (Big O)

1. **Catalog Loading (`load_video_catalog`) — Time: $O(N)$ | Space: $O(N)$**
   * Iterates sequentially through $N$ rows in `frequencies_chart.csv`, instantiating one object per record.
2. **Video ID Lookup (`lookup_video_by_id`) — Time: $O(1)$ average | Space: $O(1)$**
   * Uses Python's underlying hash table (`dict`) to retrieve any `VideoSolfeggio` instance in constant time regardless of catalog growth, avoiding $O(N)$ linear list scans.
3. **Recursive Attenuation (`generate_attenuation_curve`) — Time: $O(K)$ | Space: $O(K)$**
   * Where $K = \text{duration\_hours} \times 2$ (30-minute intervals). Each recursive call reduces `current_db` by a fixed step until hitting the `-30.0 dB` biological floor, occupying $K$ stack frames in memory.

---

## Neuroacoustic Telemetry Output

Sample attenuation curve generated for `video_02` (*Pure Harmony — 432.0 Hz*, 8-hour biological descent):

![Vibralchemy Telemetry](./introduction_to_cs_and_programming_using_python/capstone_m1/vibralchemy_core_judge/telemetry_video_02.png)


---

## Installation & Execution

1. **Install dependencies:**
   ```bash
   pip install matplotlib
   ```

2. **Navigate to the project directory and run the system:**
   ```bash
   cd vibralchemy_core_judge
   python main.py
   ```

3. **Follow the interactive prompt:**
   Enter any available Video ID (e.g., `video_01` through `video_05`) to inspect its technical sheet, compute its recursive attenuation curve, and render the live telemetry graph.


