# Module Documentation

This document explains each Python module in the **AI Air Pencil** codebase, describing its core purpose, functions, and classes.

---

## 1. `main.py`
*   **Purpose:** The central orchestrator that runs the main execution loop, coordinates frame acquisition, runs tracker/gesture logic, and manages OpenCV UI displays.
*   **Key Operations:**
    *   Initializes the camera capture (`cv2.VideoCapture`).
    *   Implements **Simulation Mode**: If no camera is detected, it falls back to mouse tracking.
        *   *Left Click & Drag:* Draw
        *   *Right Click & Drag:* Erase
        *   *Hover Toolbar:* Select Color
    *   Runs the `while True:` capture loop.
    *   Mirrors the frame horizontally (`cv2.flip(frame, 1)`) for intuitive user interaction.
    *   Listens to keyboard inputs:
        *   `C` -> Clears canvas.
        *   `V` -> Toggles between webcam input device indices (0 to 3).
        *   `Q` -> Safely releases camera resources and exits.

---

## 2. `hand_tracker.py`
*   **Purpose:** Wraps MediaPipe's Task API to locate hand landmarks and classify hand chirality (left/right).
*   **Key Classes:**
    *   [`HandTracker`](file:///Users/dakshkumar/Downloads/AIR-PENCIL-main/hand_tracker.py#L31):
        *   `__init__()`: Loads the local `hand_landmarker.task` model file and sets up confidence thresholds.
        *   `detect(frame)`: Processes a BGR image frame, converts it to RGB, runs detection, draws skeleton lines/joints directly onto the frame, and returns normalized pixel coordinates of landmarks and hand chirality (`"Left"` / `"Right"`).
        *   `close()`: Cleans up the detector resources.

---

## 3. `gesture.py`
*   **Purpose:** Identifies gestures from hand landmark coordinates and stabilizes detection across frames.
*   **Key Functions & Classes:**
    *   `get_finger_states(landmarks, hand_type)`: Determines if each of the 5 fingers (Thumb, Index, Middle, Ring, Pinky) is extended (`1`) or closed (`0`). It handles thumb detection differently depending on hand chirality.
    *   `detect_gesture(fingers)`: Maps extended finger flags to high-level actions:
        *   ☝️ `[1, 0, 0, 0]` (Index only) -> `DRAW`
        *   ✌️ `[1, 1, 0, 0]` (Index + Middle) -> `SELECT`
        *   🖐️ `[1, 1, 1, 1]` (All fingers up) -> `ERASE`
        *   ✊ Otherwise -> `IDLE`
    *   [`GestureStabilizer`](file:///Users/dakshkumar/Downloads/AIR-PENCIL-main/gesture.py#L77):
        *   Maintains a frame counter. A gesture must persist for at least `GESTURE_FRAMES_REQUIRED` consecutive frames before it is committed as the new state. This eliminates flickering.

---

## 4. `painter.py`
*   **Purpose:** Manages drawing state on a separate canvas buffer.
*   **Key Classes:**
    *   [`Painter`](file:///Users/dakshkumar/Downloads/AIR-PENCIL-main/painter.py#L14):
        *   `canvas`: An image buffer of the same dimensions as the frame, initialized to black (`0` intensity).
        *   `draw(point, color)`: Connects the previous frame's point to the current point with a line. Implements jump rejection thresholding.
        *   `erase(point)`: Draws a black circle at the coordinates on the canvas.
        *   `combine(frame)`: Blends the canvas drawings on top of the webcam feed using bitwise masking (see [architecture.md](file:///Users/dakshkumar/Downloads/AIR-PENCIL-main/docs/architecture.md)).

---

## 5. `ui.py`
*   **Purpose:** Draws the visual interface components onto the screen.
*   **Key Functions:**
    *   `draw_toolbar(frame, current_color)`: Draws a dark bar at the top with four color buttons: Green, Blue, Red, Yellow. Highlighting boxes denote the active color.
    *   `select_color(point, current_color)`: Checks if the coordinates lie inside any of the toolbar boxes, returning the new selected BGR color.
    *   `draw_mode(frame, mode)`: Renders text showing current gesture state (e.g. `DRAW`, `SELECT`, `ERASE`, `IDLE`).
    *   `draw_cursor(frame, point, color)`: Draws a colored circle at the fingertip.
    *   `draw_eraser_cursor(frame, point)`: Draws a white ring outlining the eraser boundary.
    *   `draw_coordinates(frame, point)`: Renders coordinate text labels alongside the cursor.

---

## 6. `utils.py`
*   **Purpose:** Math calculations and helper structures.
*   **Key Components:**
    *   [`CoordinateSmoother`](file:///Users/dakshkumar/Downloads/AIR-PENCIL-main/utils.py#L7): Implements Exponential Moving Average smoothing to stabilize coordinate inputs.
    *   `point_distance(p1, p2)`: Calculates the Euclidean distance between two 2D points.

---

## 7. `config.py`
*   **Purpose:** Holds all tunable hyperparameters, configuration constants, and autodetects camera indices.
*   **Key Settings:**
    *   `CAMERA_INDEX`: Autodetected on macOS by running `system_profiler SPCameraDataType`, returning the index of the first physical camera.
    *   `MAX_HANDS`: Maximum hands to detect (`1`).
    *   `MIN_DETECTION_CONFIDENCE`, `MIN_TRACKING_CONFIDENCE`: MediaPipe parameters (`0.7`).
    *   `BRUSH_THICKNESS` (5 px), `ERASER_THICKNESS` (80 px).
    *   `SMOOTHING_ALPHA`: Smoothing weight factor (`0.4`).
    *   `GESTURE_FRAMES_REQUIRED`: Consecutive frames required for gesture state changes (`4`).
    *   `MAX_JUMP_DISTANCE`: Maximum allowable jump distance to avoid draw streak jumps (`80` px).
