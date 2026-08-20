import subprocess
import re
import sys

def get_default_camera_index():
    default_idx = 0
    if sys.platform == "darwin":
        try:
            result = subprocess.run(
                ["system_profiler", "SPCameraDataType"],
                capture_output=True,
                text=True,
                timeout=2
            )
            if result.returncode == 0:
                cameras = []
                for line in result.stdout.splitlines():
                    match = re.match(r"^ {4}([^:].*):$", line)
                    if match:
                        cameras.append(match.group(1).strip())
                
                # Find the first camera that doesn't contain 'obs' or 'virtual'
                for idx, cam in enumerate(cameras):
                    cam_lower = cam.lower()
                    if "obs" not in cam_lower and "virtual" not in cam_lower:
                        return idx
        except Exception:
            pass
    return default_idx

CAMERA_INDEX = get_default_camera_index()


# MediaPipe
MAX_HANDS = 1

MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.7


# Drawing

BRUSH_THICKNESS = 5
ERASER_THICKNESS = 80


# OpenCV uses BGR
GREEN = (0, 255, 0)
BLUE = (255, 0, 0)
RED = (0, 0, 255)
YELLOW = (0, 255, 255)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

CURRENT_COLOR = GREEN

# Smoothing
SMOOTHING_ALPHA = 0.4

# Gesture Stabilization
GESTURE_FRAMES_REQUIRED = 4

# Jump Rejection
MAX_JUMP_DISTANCE = 80

# Toolbar
TOOLBAR_HEIGHT = 80


COLOR_BUTTONS = [

    ("GREEN", GREEN, (20, 10, 120, 65)),

    ("BLUE", BLUE, (140, 10, 240, 65)),

    ("RED", RED, (260, 10, 360, 65)),

    ("YELLOW", YELLOW, (380, 10, 500, 65))
]