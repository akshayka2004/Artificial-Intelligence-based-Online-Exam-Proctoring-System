import cv2
import numpy as np
import os
import dlib

class FacemarkHelper:
    def __init__(self, model_path='shape_predictor_model/shape_predictor_68_face_landmarks.dat'):
        self.face_detector = dlib.get_frontal_face_detector()
        
        # Load Haar Cascade for fallback
        haar_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        self.haar_detector = cv2.CascadeClassifier(haar_path)
        
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Dlib model not found at {model_path}. Please download it.")
            
        self.predictor = dlib.shape_predictor(model_path)

    def detect_faces(self, gray_frame, upsample_num=1):
        # 1. Try dlib first (more accurate landmarks)
        rects = self.face_detector(gray_frame, upsample_num)
        
        if len(rects) > 0:
            faces = []
            for rect in rects:
                x = rect.left()
                y = rect.top()
                w = rect.right() - x
                h = rect.bottom() - y
                faces.append((x, y, w, h))
            return faces
            
        # 2. Fallback to Haar Cascade (more robust to lighting/angles)
        # scaleFactor=1.1, minNeighbors=5 are standard good values
        haar_faces = self.haar_detector.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))
        
        faces = []
        for (x, y, w, h) in haar_faces:
            faces.append((x, y, w, h))
            
        return faces

    def get_landmarks(self, gray_frame, face_rect):
        # face_rect is (x, y, w, h)
        # Convert back to dlib rectangle
        (x, y, w, h) = face_rect
        rect = dlib.rectangle(int(x), int(y), int(x + w), int(y + h))
        
        # Get landmarks
        shape = self.predictor(gray_frame, rect)
        
        # Convert to list of (x, y) tuples
        landmarks = []
        for i in range(68):
            p = shape.part(i)
            landmarks.append((p.x, p.y))
            
        return landmarks

    # Dlib 68-point indices
    LEFT_EYE = list(range(36, 42))
    RIGHT_EYE = list(range(42, 48))
    MOUTH = list(range(48, 68))
    NOSE = list(range(27, 36))
    JAW = list(range(0, 17))
