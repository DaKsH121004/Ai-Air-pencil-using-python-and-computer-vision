#the main file of project, it will run the whole program

import cv2
import numpy as np

from config import (
    CAMERA_INDEX,
    CURRENT_COLOR,
    TOOLBAR_HEIGHT
)

from hand_tracker import HandTracker

from gesture import (
    get_finger_states,
    detect_gesture,
    GestureStabilizer
)

from painter import Painter

from utils import CoordinateSmoother

from ui import (
    draw_toolbar,
    select_color,
    draw_mode,
    draw_cursor,
    draw_eraser_cursor,
    draw_coordinates
)


# Initialize Camera
current_camera_idx = CAMERA_INDEX
cap = cv2.VideoCapture(current_camera_idx)
simulation_mode = False

if not cap.isOpened():
    print("Warning: Could not open webcam. Entering Simulation Mode (use mouse to draw/erase!).")
    simulation_mode = True

# Initialize Components
if not simulation_mode:
    hand_tracker = HandTracker()
    gesture_stabilizer = GestureStabilizer()
    smoother = CoordinateSmoother()
else:
    hand_tracker = None
    gesture_stabilizer = None
    smoother = None

painter = Painter()


# Default color
current_color = CURRENT_COLOR

# Mouse callback variables for simulation mode
sim_mouse_x, sim_mouse_y = 320, 240
sim_drawing = False  # Left button down
sim_erasing = False  # Right button down

def mouse_callback(event, x, y, flags, param):
    global sim_mouse_x, sim_mouse_y, sim_drawing, sim_erasing
    sim_mouse_x, sim_mouse_y = x, y
    if event == cv2.EVENT_LBUTTONDOWN:
        sim_drawing = True
    elif event == cv2.EVENT_LBUTTONUP:
        sim_drawing = False
    elif event == cv2.EVENT_RBUTTONDOWN:
        sim_erasing = True
    elif event == cv2.EVENT_RBUTTONUP:
        sim_erasing = False

# Setup window and register mouse callback
cv2.namedWindow("AI Air Pencil")
if simulation_mode:
    cv2.setMouseCallback("AI Air Pencil", mouse_callback)


# Main Loop
while True:

    if not simulation_mode:
        success, frame = cap.read()

        if not success:
            print("Failed to read camera.")
            break

        # Resize to standard resolution
        frame = cv2.resize(frame, (640, 480))

        # Mirror webcam
        frame = cv2.flip(frame, 1)
    else:
        # Create a blank dark frame in simulation mode
        frame = np.ones((480, 640, 3), dtype=np.uint8) * 30
        success = True

    # Create Canvas
    painter.create_canvas(frame)

    # Draw Toolbar
    draw_toolbar(
        frame,
        current_color
    )

    if simulation_mode:
        # Check mouse state and simulate drawing
        stable_gesture = "IDLE"
        if sim_drawing:
            stable_gesture = "DRAW"
        elif sim_erasing:
            stable_gesture = "ERASE"
        elif sim_mouse_y <= TOOLBAR_HEIGHT:
            stable_gesture = "SELECT"

        current_point = (sim_mouse_x, sim_mouse_y)

        # Display Mode
        draw_mode(
            frame,
            stable_gesture
        )

        # Coordinates
        draw_coordinates(
            frame,
            current_point
        )

        # DRAW MODE
        if stable_gesture == "DRAW":
            draw_cursor(
                frame,
                current_point,
                current_color
            )
            # Don't draw over toolbar
            if sim_mouse_y > TOOLBAR_HEIGHT:
                painter.draw(
                    current_point,
                    current_color
                )
            else:
                painter.reset_previous()

        # SELECT MODE
        elif stable_gesture == "SELECT":
            painter.reset_previous()
            draw_cursor(
                frame,
                current_point,
                current_color
            )
            current_color = select_color(
                current_point,
                current_color
            )

        # ERASE MODE
        elif stable_gesture == "ERASE":
            painter.reset_previous()
            # Visible eraser
            draw_eraser_cursor(
                frame,
                current_point
            )
            # Don't erase toolbar
            if sim_mouse_y > TOOLBAR_HEIGHT:
                painter.erase(
                    current_point
                )
        
        # IDLE MODE
        else:
            painter.reset_previous()

        # Draw instructions on frame
        cv2.putText(
            frame,
            "Simulation Mode: Left Click & Drag to DRAW | Right Click & Drag to ERASE",
            (10, 470),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4,
            (200, 200, 200),
            1
        )

    else:
        # Detect Hand
        landmarks, hand_type = hand_tracker.detect(frame)

        # Hand Detected
        if landmarks is not None:
            # Finger States
            fingers = get_finger_states(
                landmarks,
                hand_type
            )
            print("Finger State:", fingers)

            # Raw Gesture
            raw_gesture = detect_gesture(
                fingers
            )

            # Stable Gesture
            stable_gesture = (
                gesture_stabilizer.update(
                    raw_gesture
                )
            )

            # Index Fingertip
            # Landmark 8
            raw_x, raw_y = landmarks[8]

            # Smooth Coordinates
            x, y = smoother.smooth(
                raw_x,
                raw_y
            )

            current_point = (x, y)

            # Display Mode
            draw_mode(
                frame,
                stable_gesture
            )

            # Coordinates
            draw_coordinates(
                frame,
                current_point
            )

            # DRAW MODE
            if stable_gesture == "DRAW":
                draw_cursor(
                    frame,
                    current_point,
                    current_color
                )

                # Don't draw over toolbar
                if y > TOOLBAR_HEIGHT:
                    painter.draw(
                        current_point,
                        current_color
                    )
                else:
                    painter.reset_previous()

            # SELECT MODE
            elif stable_gesture == "SELECT":
                painter.reset_previous()
                draw_cursor(
                    frame,
                    current_point,
                    current_color
                )
                current_color = select_color(
                    current_point,
                    current_color
                )

            # ERASE MODE
            elif stable_gesture == "ERASE":
                painter.reset_previous()

                # Visible eraser
                draw_eraser_cursor(
                    frame,
                    current_point
                )

                # Don't erase toolbar
                if y > TOOLBAR_HEIGHT:
                    painter.erase(
                        current_point
                    )

            # IDLE MODE
            else:
                painter.reset_previous()

        # No Hand
        else:
            painter.reset_previous()
            smoother.reset()

    # Draw Toolbar Again
    # This updates selected color highlight
    draw_toolbar(
        frame,
        current_color
    )

    # Combine Webcam + Canvas
    output = painter.combine(
        frame
    )

    # Display
    cv2.imshow(
        "AI Air Pencil",
        output
    )

    # Keyboard
    key = cv2.waitKey(1) & 0xFF

    # C -> Clear
    if key == ord('c'):
        painter.clear()

    # V -> Switch Camera
    elif key == ord('v'):
        if not simulation_mode:
            next_idx = (current_camera_idx + 1) % 4
            print(f"Attempting to switch camera to index: {next_idx}...")
            cap.release()
            
            temp_cap = cv2.VideoCapture(next_idx)
            if temp_cap.isOpened():
                cap = temp_cap
                current_camera_idx = next_idx
                print(f"Successfully switched to camera index: {current_camera_idx}")
            else:
                print(f"Failed to open camera index {next_idx}. Reverting to index {current_camera_idx}.")
                temp_cap.release()
                cap = cv2.VideoCapture(current_camera_idx)

    # Q -> Quit
    elif key == ord('q'):
        break


# Cleanup
cap.release()

if hand_tracker is not None:
    hand_tracker.close()

cv2.destroyAllWindows()