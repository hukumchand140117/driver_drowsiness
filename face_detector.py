import cv2
import mediapipe as mp

class FaceDetector:
    def __init__(self):
        self.cap = cv2.VideoCapture(0)

        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True
        )

    def get_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return None, None

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb)

        return frame, results

    def release(self):
        self.cap.release()
        cv2.destroyAllWindows()
