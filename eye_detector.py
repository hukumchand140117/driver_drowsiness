import numpy as np

class EyeDetector:
    def __init__(self):
        # MediaPipe eye landmark indexes
        self.LEFT_EYE = [33, 160, 158, 133, 153, 144]
        self.RIGHT_EYE = [362, 385, 387, 263, 373, 380]

    def euclidean_distance(self, p1, p2):
        return np.linalg.norm(np.array(p1) - np.array(p2))

    def eye_aspect_ratio(self, eye_points):
        A = self.euclidean_distance(eye_points[1], eye_points[5])
        B = self.euclidean_distance(eye_points[2], eye_points[4])
        C = self.euclidean_distance(eye_points[0], eye_points[3])

        ear = (A + B) / (2.0 * C)
        return ear

    def calculate_ear(self, landmarks, frame_width, frame_height):
        left_eye = []
        right_eye = []

        for idx in self.LEFT_EYE:
            lm = landmarks[idx]
            left_eye.append((int(lm.x * frame_width), int(lm.y * frame_height)))

        for idx in self.RIGHT_EYE:
            lm = landmarks[idx]
            right_eye.append((int(lm.x * frame_width), int(lm.y * frame_height)))

        left_ear = self.eye_aspect_ratio(left_eye)
        right_ear = self.eye_aspect_ratio(right_eye)

        return (left_ear + right_ear) / 2
