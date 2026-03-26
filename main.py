import cv2
import time
from face_detector import FaceDetector
from eye_detector import EyeDetector
from alarm import Alarm
from logger import Logger

# Initialize modules
detector = FaceDetector()
eye_detector = EyeDetector()
alarm = Alarm()
logger = Logger()   # CSV logger

# Thresholds
EAR_THRESHOLD = 0.25
DROWSY_TIME_THRESHOLD = 1.5  # seconds

# Time tracking
EYE_CLOSED_START_TIME = None

while True:
    frame, results = detector.get_frame()

    if frame is None:
        break

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            h, w, _ = frame.shape 

            # Calculate Eye Aspect Ratio
            ear = eye_detector.calculate_ear(
                face_landmarks.landmark, w, h
            )

            # --------- DROWSINESS LOGIC (TIME-BASED) ----------
            if ear < EAR_THRESHOLD:
                if EYE_CLOSED_START_TIME is None:
                    EYE_CLOSED_START_TIME = time.time()

                elapsed_time = time.time() - EYE_CLOSED_START_TIME
                is_drowsy = elapsed_time >= DROWSY_TIME_THRESHOLD

                cv2.putText(frame, "EYES CLOSED", (30, 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 1,
                            (0, 0, 255), 2)

                cv2.putText(frame, f"Closed: {elapsed_time:.1f}s", (30, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9,
                            (0, 255, 255), 2)

                if is_drowsy:
                    cv2.putText(frame, "DROWSINESS ALERT!", (30, 150),
                                cv2.FONT_HERSHEY_SIMPLEX, 1.2,
                                (0, 0, 255), 3)
                    alarm.start()

                # Log data
                logger.log(ear, elapsed_time, is_drowsy)

            else:
                EYE_CLOSED_START_TIME = None
                alarm.stop()

                cv2.putText(frame, "EYES OPEN", (30, 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 1,
                            (0, 255, 0), 2)

                # Log normal state
                logger.log(ear, 0, False)

            cv2.putText(frame, f"EAR: {ear:.2f}", (30, 190),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9,
                        (255, 255, 0), 2)

    cv2.imshow("Driver Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

alarm.stop()
detector.release()
