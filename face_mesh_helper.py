import mediapipe as mp
import cv2
import numpy as np

class FaceMeshHelper:
    def __init__(self, max_num_faces=1, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=max_num_faces,
            refine_landmarks=True,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )

    def process_frame(self, frame):
        # Convert the BGR image to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        return results

    def get_landmarks(self, frame, results):
        if not results.multi_face_landmarks:
            return None
        
        # We only take the first face for now
        face_landmarks = results.multi_face_landmarks[0]
        h, w, _ = frame.shape
        
        # Convert normalized landmarks to pixel coordinates
        landmarks = []
        for lm in face_landmarks.landmark:
            x, y = int(lm.x * w), int(lm.y * h)
            landmarks.append((x, y))
            
        return landmarks

    # Landmark indices for MediaPipe Face Mesh (approximate mapping to dlib 68 points)
    # Note: MediaPipe has 468 points, so we map specific regions.
    
    # Left Eye (33, 160, 158, 133, 153, 144)
    LEFT_EYE = [33, 160, 158, 133, 153, 144]
    
    # Right Eye (362, 385, 387, 263, 373, 380)
    RIGHT_EYE = [362, 385, 387, 263, 373, 380]
    
    # Lips (Outer) - used for mouth tracking
    # 61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185
    # Simplified 6 points for MAR: [61, 291, 39, 181, 17, 0] -> Top/Bottom, Left/Right
    # Using indices similar to dlib's 6-point mouth model for MAR:
    # P1: 61 (left corner), P4: 291 (right corner)
    # P2: 185 (top lip), P6: 17 (bottom lip)
    # P3: 39 (top lip), P5: 375 (bottom lip) - approximations
    MOUTH = [61, 185, 39, 291, 375, 17] 

    # Nose tip for head pose
    NOSE_TIP = 1
    CHIN = 152
    LEFT_EYE_CORNER = 33
    RIGHT_EYE_CORNER = 263
    LEFT_MOUTH_CORNER = 61
    RIGHT_MOUTH_CORNER = 291
