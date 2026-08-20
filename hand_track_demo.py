import cv2
from hand_tracker import HandTracker
from config import CAMERA_INDEX

# Initialize HandTracker
hand_tracker = HandTracker()

# Start Webcam
cap = cv2.VideoCapture(CAMERA_INDEX)
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:

    success, frame = cap.read()

    if not success:
        break

    # Mirror the webcam
    frame = cv2.flip(frame, 1)

    landmarks, hand_type = hand_tracker.detect(frame)

    mode = "No Hand"

    if landmarks is not None:
        # Determine finger states
        fingers = []

        # Thumb
        if hand_type == "Right":
            if landmarks[4][0] < landmarks[3][0]:
                fingers.append(1)
            else:
                fingers.append(0)
        else:  # Left
            if landmarks[4][0] > landmarks[3][0]:
                fingers.append(1)
            else:
                fingers.append(0)

        # Other Four Fingers
        tip_ids = [4, 8, 12, 16, 20]
        for tip in tip_ids[1:]:
            if landmarks[tip][1] < landmarks[tip - 2][1]:
                fingers.append(1)
            else:
                fingers.append(0)

        # Print hand + fingers
        print(hand_type, fingers)

        # Gesture Recognition (ignoring thumb)
        if fingers[1:] == [1, 0, 0, 0]:
            mode = "Drawing Mode"
        elif fingers[1:] == [1, 1, 0, 0]:
            mode = "Selection Mode"
        elif fingers[1:] == [1, 1, 1, 1]:
            mode = "Clear Mode"
        else:
            mode = "Unknown Gesture"

        # Display Left / Right hand
        cv2.putText(
            frame,
            hand_type + " Hand",
            (20, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 0),
            2
        )

    # Display Mode
    cv2.putText(
        frame,
        mode,
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Gesture Recognition", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord(' '):
        break

cap.release()
hand_tracker.close()
cv2.destroyAllWindows()