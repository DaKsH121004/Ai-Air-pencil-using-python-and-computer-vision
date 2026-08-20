#working of this file is to track the hand and return the landmarks and hand type (left or right) using mediapipe library

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.vision import RunningMode

from config import (
    MAX_HANDS,
    MIN_DETECTION_CONFIDENCE,
    MIN_TRACKING_CONFIDENCE
)

HAND_CONNECTIONS = [
    # Thumb
    (0, 1), (1, 2), (2, 3), (3, 4),
    # Index finger
    (5, 6), (6, 7), (7, 8),
    # Middle finger
    (9, 10), (10, 11), (11, 12),
    # Ring finger
    (13, 14), (14, 15), (15, 16),
    # Pinky
    (17, 18), (18, 19), (19, 20),
    # Palm connections
    (0, 5), (5, 9), (9, 13), (13, 17), (0, 17)
]


class HandTracker:

    def __init__(self):

        # Configure HandLandmarker
        base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=RunningMode.IMAGE,
            num_hands=MAX_HANDS,
            min_hand_detection_confidence=MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=MIN_TRACKING_CONFIDENCE
        )
        self.detector = vision.HandLandmarker.create_from_options(options)


    def detect(self, frame):

        # BGR -> RGB
        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Create MediaPipe Image
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

        # Perform detection
        result = self.detector.detect(mp_image)

        if not result.hand_landmarks:
            return None, None


        # Frame dimensions
        h, w, _ = frame.shape


        # Store landmarks
        landmarks = []

        for lm in result.hand_landmarks[0]:

            x = int(lm.x * w)
            y = int(lm.y * h)

            landmarks.append((x, y))


        # Draw skeleton
        for connection in HAND_CONNECTIONS:
            p1 = landmarks[connection[0]]
            p2 = landmarks[connection[1]]
            cv2.line(frame, p1, p2, (0, 255, 0), 2)

        for lm in landmarks:
            cv2.circle(frame, lm, 4, (0, 0, 255), -1)


        # Left / Right hand
        hand_type = result.handedness[0][0].category_name


        return landmarks, hand_type


    def close(self):

        self.detector.close()