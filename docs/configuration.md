# Configuration & Troubleshooting Guide

This guide describes how to configure, optimize, and troubleshoot the **AI Air Pencil** application.

---

## 1. Customizing Settings

All configurations are centralized in [`config.py`](file:///Users/dakshkumar/Downloads/AIR-PENCIL-main/config.py). You can adjust these variables to optimize performance for your workspace.

### Drawing Preferences
*   **Brush Thickness:**
    Modify `BRUSH_THICKNESS` (default: `5`) to change the width of the drawn line.
    ```python
    BRUSH_THICKNESS = 8  # Thicker lines
    ```
*   **Eraser Thickness:**
    Modify `ERASER_THICKNESS` (default: `80`) to change the size of the erasing cursor.
    ```python
    ERASER_THICKNESS = 120  # Larger erase area
    ```
*   **Custom Colors:**
    You can add or modify colors in the `COLOR_BUTTONS` list. Use BGR format:
    ```python
    PURPLE = (255, 0, 255)
    # Add to COLOR_BUTTONS list:
    # ("PURPLE", PURPLE, (x1, y1, x2, y2))
    ```

### Tracking & Stabilization
*   **Smoothing Factor (`SMOOTHING_ALPHA`):**
    Sets the weight of the latest coordinates. Default is `0.4`.
    *   *Lower value (e.g., `0.2`):* Smoother lines, less jitter, but more cursor lag.
    *   *Higher value (e.g., `0.8`):* Responsive cursor, but higher jitter.
*   **Gesture Delay (`GESTURE_FRAMES_REQUIRED`):**
    Number of frames a new gesture must persist before executing. Default is `4`.
    *   Increase this if your drawing flickers between DRAW and ERASE.
    *   Decrease this if you want instant responsiveness when changing gestures.
*   **Jump Distance Limit (`MAX_JUMP_DISTANCE`):**
    If the index finger moves faster than this pixel threshold in a single frame, the canvas breaks the line instead of connecting them. Default is `80`.

---

## 2. Troubleshooting

### Simulation Mode Triggered
*   **Symptoms:** Terminal displays: `"Warning: Could not open webcam. Entering Simulation Mode..."` and the screen remains dark/black.
*   **Cause:** The application was unable to find or access a physical webcam device.
*   **Solutions:**
    1.  Ensure your webcam is connected and not being used by other software (e.g., Zoom, Teams, OBS).
    2.  Check macOS camera permissions for your terminal or IDE (System Settings > Privacy & Security > Camera).
    3.  Manually override the `CAMERA_INDEX` in `config.py` (e.g., set `CAMERA_INDEX = 1` or `2` if you have external webcams).

### Hand Detection Latency / Low Frame Rates
*   **Cause:** MediaPipe hand detection is CPU-intensive.
*   **Solutions:**
    1.  Ensure you have activated your virtual environment (`venv`) and installed optimized binary packages (`pip install -r requirements.txt`).
    2.  Lower the video window resolution in `main.py` if running on older hardware.
    3.  Avoid running heavy background tasks while executing the pencil application.

### Jittery Drawing Lines
*   **Cause:** Hand jitter or unstable lighting causing MediaPipe landmarks to shift slightly.
*   **Solutions:**
    1.  Ensure your hand is well-lit and stands out from the background. Avoid strong backlighting.
    2.  Adjust `SMOOTHING_ALPHA` down to `0.3` or `0.25` in `config.py`.
    3.  Keep your hand relatively steady and move at a controlled pace.

### Gestures Flashing / Not Recognized
*   **Cause:** Hand is too close or too far from the camera, or fingers are angled away from the camera plane.
*   **Solutions:**
    1.  Hold your palm facing directly towards the camera.
    2.  Ensure your hand is fully within the video frame.
    3.  If chirality detection is wrong (left hand recognized as right), verify you are not using mirrored capture settings elsewhere.
