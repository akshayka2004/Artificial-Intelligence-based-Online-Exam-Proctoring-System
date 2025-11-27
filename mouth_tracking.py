from facemark_helper import FacemarkHelper
import cv2
from math import hypot

# Initialize helper
helper = FacemarkHelper()

def calcDistance(pointA, pointB):
    #calc the Eucledian distance between point A and B
    dist = hypot((pointA[0]-pointB[0]), (pointA[1]-pointB[1]))
    return dist

def mouthTrack(faces, frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    for face in faces:
        landmarks = helper.get_landmarks(gray, face)
        
        if landmarks and len(landmarks) >= 68:
            # Mouth points for 68-point model
            # Top lip center: 51 (index 51)
            # Bottom lip center: 57 (index 57)
            
            top_lip_center = landmarks[51]
            bottom_lip_center = landmarks[57]
            
            mouth_open_dist = calcDistance(top_lip_center, bottom_lip_center)
            
            if mouth_open_dist > 20:
                return "Yawn"
            else:
                return "Active"
                
    return "No Face"