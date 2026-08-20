# AI Air Pencil - Architecture & Data Flow

This document details the high-level architecture, pipeline flow, and algorithms used in the **AI Air Pencil** project.

---

## 1. High-Level Data Flow

The application is structured around a real-time frame processing loop. Below is a flowchart illustrating how camera frames are processed to update the virtual canvas:

```mermaid
graph TD
    A[Webcam / Frame Capture] -->|BGR Frame| B[Flip Frame & Resize]
    B -->|Preprocessed Frame| C[Hand Tracker MediaPipe]
    C -->|No Hand Detected| D[Reset Painter History & Smoother]
    C -->|Landmarks Detected| E[Extract Index Fingertip Landmark 8]
    E --> F[Coordinate Smoother]
    F -->|Smoothed Coordinates| G[Gesture Detection]
    G --> H[Gesture Stabilizer]
    H -->|Stabilized Gesture| I[Action Dispatcher]
    
    I -->|DRAW| J[Draw Line on Canvas]
    I -->|SELECT| K[Select Color from Toolbar]
    I -->|ERASE| L[Apply Black Circle Eraser]
    I -->|IDLE| M[Reset Painter History]

    J & K & L & M --> N[Overlay Canvas on Camera Frame]
    N --> O[Draw UI Toolbar & Coordinates]
    O --> P[Display Final Frame cv2.imshow]
    P -->|Next Frame| A
```

---

## 2. Component Diagram

The project is modularized into dedicated components:

```mermaid
classDiagram
    class Main {
        +cap VideoCapture
        +painter Painter
        +smoother CoordinateSmoother
        +tracker HandTracker
        +stabilizer GestureStabilizer
        +run()
    }
    class HandTracker {
        +detector HandLandmarker
        +detect(frame) tuple
        +close()
    }
    class GestureStabilizer {
        +candidate str
        +count int
        +stable_gesture str
        +update(gesture) str
    }
    class Painter {
        +canvas ndarray
        +previous_point tuple
        +create_canvas(frame)
        +draw(point, color)
        +erase(point)
        +combine(frame) ndarray
        +clear()
    }
    class CoordinateSmoother {
        +x float
        +y float
        +smooth(raw_x, raw_y) tuple
        +reset()
    }
    class UI {
        +draw_toolbar(frame, color)
        +select_color(point, color)
        +draw_mode(frame, mode)
        +draw_cursor(frame, point, color)
        +draw_eraser_cursor(frame, point)
        +draw_coordinates(frame, point)
    }

    Main --> HandTracker : uses
    Main --> GestureStabilizer : uses
    Main --> Painter : uses
    Main --> CoordinateSmoother : uses
    Main --> UI : calls
```

---

## 3. Mathematical Algorithms

### Coordinate Smoothing (Exponential Moving Average)
To mitigate hand tremor and camera noise, the coordinates of the index fingertip are smoothed using an **Exponential Moving Average (EMA)**.

The smoothed coordinates $(S_t^x, S_t^y)$ at frame $t$ are computed using the raw landmarks $(R_t^x, R_t^y)$ and the previous smoothed coordinates $(S_{t-1}^x, S_{t-1}^y)$ as follows:

\[
S_t^x = \alpha \cdot R_t^x + (1 - \alpha) \cdot S_{t-1}^x
\]
\[
S_t^y = \alpha \cdot R_t^y + (1 - \alpha) \cdot S_{t-1}^y
\]

Where:
*   $\alpha \in (0, 1]$ is the smoothing factor (`SMOOTHING_ALPHA = 0.4` in config). A smaller $\alpha$ increases smoothness but introduces more latency; a larger $\alpha$ tracks faster but has more jitter.

---

### Jump Rejection (Sudden Movement Filtering)
To prevent accidental drawing streaks (e.g. when the hand is briefly lost and re-detected in a different area), a Euclidean distance check is performed. If the distance between the current point $P_t$ and the previous point $P_{t-1}$ exceeds a threshold, the stroke is broken:

\[
\text{Distance } d = \sqrt{(P_t^x - P_{t-1}^x)^2 + (P_t^y - P_{t-1}^y)^2}
\]

If $d > d_{\text{max}}$ (where `MAX_JUMP_DISTANCE = 80` pixels), the painter resets `previous_point` to $P_t$ instead of drawing a line.

---

## 4. Canvas Composition

Rather than drawing directly on the webcam feed, the drawing is made on a separate black background canvas (`self.canvas`). To overlay the drawing onto the webcam feed, the following mask operations are performed:

1.  **Binary Mask Generation:** Convert the RGB canvas to Grayscale, and apply a threshold to get a binary mask of active pixels.
2.  **Inverse Masking:** Invert the binary mask to find the "non-drawn" areas.
3.  **Background Masking:** Keep only the camera pixels where no drawing exists.
4.  **Foreground Masking:** Keep only the drawn pixels on the canvas.
5.  **Addition:** Sum the masked background and masked foreground to get the final output image.
