from facemark_helper import FacemarkHelper
from math import hypot
import cv2

# Initialize helper
helper = FacemarkHelper()

def midPoint(p1, p2):
    return int((p1[0] + p2[0])/2), int((p1[1] + p2[1])/2)

def get_blinking_ratio(eye_points, landmarks):
    # eye_points are indices for the eye landmarks
    # landmarks is a list of (x, y) tuples
    
    left_point = landmarks[eye_points[0]]
    right_point = landmarks[eye_points[3]]
    
    center_top = midPoint(landmarks[eye_points[1]], landmarks[eye_points[2]])
    center_bottom = midPoint(landmarks[eye_points[5]], landmarks[eye_points[4]])

    hor_line_lenght = hypot((left_point[0] - right_point[0]), (left_point[1] - right_point[1]))
    ver_line_lenght = hypot((center_top[0] - center_bottom[0]), (center_top[1] - center_bottom[1]))

    if ver_line_lenght == 0:
        return 100 # Avoid division by zero

    ratio = hor_line_lenght / ver_line_lenght
    return ratio

def isBlinking(faces, frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    for face in faces:
        landmarks = helper.get_landmarks(gray, face)
        
        if landmarks and len(landmarks) >= 68:
            # Calculate blinking ratio for both eyes
            # helper.LEFT_EYE and helper.RIGHT_EYE are indices for 68-point model
            left_eye_ratio = get_blinking_ratio(helper.LEFT_EYE, landmarks)
            right_eye_ratio = get_blinking_ratio(helper.RIGHT_EYE, landmarks)
            blinking_ratio = (left_eye_ratio + right_eye_ratio) / 2

            if blinking_ratio > 5.7:
                return [True, blinking_ratio, "Blink"]
            else:
                return [False, blinking_ratio, "Active"]
    
    return [False, 0, "No Face"]