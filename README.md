# AI Air Pencil 🖌️ 

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.35+-green.svg)](https://google.github.io/mediapipe/)
[![OpenCV](https://img.shields.io/badge/OpenCV-latest-orange.svg)](https://opencv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

AI Air Pencil is a state-of-the-art computer vision application that enables users to paint, draw, and write in the air using simple, intuitive hand gestures. Powered by Google MediaPipe and OpenCV, it runs entirely on-device with sub-millisecond gesture stabilization, coordinate smoothing, and movement rejection.

---

## 🌟 Key Features

*   **Real-time Hand Tracking:** Smooth, high-fidelity skeletal tracking using MediaPipe Hand Landmarker.
*   **Intuitive Gesture Controls:** Switch modes (Drawing, Erasing, Color Selection, Idle) seamlessly.
*   **Intelligent Line Smoothing:** Custom Exponential Moving Average (EMA) filters hand tremors.
*   **Sudden Movement Rejection:** Auto-breaks drawing paths when hand is briefly lost or moves abruptly.
*   **Interactive Toolbar:** In-frame BGR color selector (Green, Blue, Red, Yellow).
*   **Failsafe Simulation Mode:** Automatically falls back to mouse-based drawing if no webcam is connected.
*   **Camera Switching:** Easy hotkey swapping between multiple video input devices.

---

## 🖐️ Gesture Control Map

Your gestures control the active state of the canvas:

| Gesture | State | Description |
| :--- | :--- | :--- |
| ☝️ **Index Up** | `DRAW` | Track the index fingertip cursor to draw on the canvas using the selected color. |
| ✌️ **Index + Middle Up** | `SELECT` | Hover the index fingertip over any color block in the top toolbar to switch colors. |
| 🖐️ **Four/Five Fingers Up** | `ERASE` | Shows the circular eraser cursor. Move the cursor over drawings to wipe them. |
| ✊ **Fist / Closed Hand** | `IDLE` | Drawing state freezes; allows repositioning your hand without drawing/erasing. |

---

## ⌨️ Keyboard Controls

*   `C` — Clear the entire canvas.
*   `V` — Switch to the next available camera index (0-3).
*   `Q` — Quit the application safely.

---

## 🚀 Quick Start

### 1. Prerequisites
Ensure you have Python (version 3.8 to 3.12 recommended) installed on your system.

### 2. Setup Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\activate.ps1
```

**macOS / Linux (Bash/Zsh):**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python main.py
```

*Note: If no camera is available, the application enters **Simulation Mode** (draw with Left Click, erase with Right Click).*

---

## 📂 Documentation Hub

Deepen your understanding of how the system works or how to customize it:

*   **[System Architecture & Data Flow](file:///Users/dakshkumar/Downloads/AIR-PENCIL-main/docs/architecture.md):** Learn how frames are processed, coordinates smoothed, and frames combined.
*   **[Codebase Module Guide](file:///Users/dakshkumar/Downloads/AIR-PENCIL-main/docs/modules.md):** Deep-dive into script files, components, and their classes.
*   **[Configuration & Troubleshooting Guide](file:///Users/dakshkumar/Downloads/AIR-PENCIL-main/docs/configuration.md):** Detailed guide to tuning brush size, smoothing parameters, and resolving webcam access errors.

---

## 📄 License
This project is open-source and licensed under the MIT License.
# Ai-Air-pencil-using-python-and-computer-vision
