import numpy as np
from facemark_helper import FacemarkHelper
import cv2
import math

# Initialize helper
helper = FacemarkHelper()

def head_pose_detection(faces, frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    for face in faces:
        landmarks = helper.get_landmarks(gray, face)
        
        if landmarks and len(landmarks) >= 68:
            # 2D image points. If you change the image, you need to change vector
            image_points = np.array([
                landmarks[30],     # Nose tip
                landmarks[8],      # Chin
                landmarks[36],     # Left eye left corner
                landmarks[45],     # Right eye right corner
                landmarks[48],     # Left Mouth corner
                landmarks[54]      # Right mouth corner
            ], dtype="double")
 
            # 3D model points.
            model_points = np.array([
                (0.0, 0.0, 0.0),             # Nose tip
                (0.0, -330.0, -65.0),        # Chin
                (-225.0, 170.0, -135.0),     # Left eye left corner
                (225.0, 170.0, -135.0),      # Right eye right corner
                (-150.0, -150.0, -125.0),    # Left Mouth corner
                (150.0, -150.0, -125.0)      # Right mouth corner
            ])
 
            # Camera internals
            size = frame.shape
            focal_length = size[1]
            center = (size[1]/2, size[0]/2)
            camera_matrix = np.array(
                [[focal_length, 0, center[0]],
                [0, focal_length, center[1]],
                [0, 0, 1]], dtype = "double"
            )
 
            dist_coeffs = np.zeros((4,1)) # Assuming no lens distortion
            (success, rotation_vector, translation_vector) = cv2.solvePnP(model_points, image_points, camera_matrix, dist_coeffs, flags=cv2.SOLVEPNP_ITERATIVE)
 
            (nose_end_point2D, jacobian) = cv2.projectPoints(np.array([(0.0, 0.0, 1000.0)]), rotation_vector, translation_vector, camera_matrix, dist_coeffs)
 
            rmat, jac = cv2.Rodrigues(rotation_vector)
            # cv2.RQDecomp3x3 returns a tuple. 
            # Standard OpenCV returns: retval, mtxR, mtxQ, Qx, Qy, Qz
            
            ret = cv2.RQDecomp3x3(rmat)
            
            # Handle different return signatures safely
            if len(ret) == 6:
                mtxR, mtxQ, Qx, Qy, Qz, angles = ret
            elif len(ret) == 7:
                angles, mtxR, mtxQ, Q, x, y, z = ret
            else:
                # Fallback if unknown format, just use placeholders to avoid crash
                # We only use 'angles' if it was returned as first arg in old versions
                # But actually we don't use 'angles' variable in the logic below!
                # We use rmat directly for x, y, z calculation.
                pass

            # Note: The original code unpacked 'angles' but didn't use it.
            # It calculated x, y, z from 'rmat' directly below.
            # So we just need to call RQDecomp3x3 to get the decomposition if needed,
            # or maybe we don't even need it if we use rmat?
            # The code below uses rmat[2,1] etc.
            # So the unpacking is just to satisfy the function call.


 
            x = np.arctan2(rmat[2,1], rmat[2,2])
            y = np.arctan2(-rmat[2,0], np.sqrt((rmat[2,1]**2) + (rmat[2,2]**2)))
            z = np.arctan2(rmat[1,0], rmat[0,0])
 
            if y < -0.4:
                return "Looking Left"
            elif y > 0.4:
                return "Looking Right"
            elif x < -0.4:
                return "Looking Down"
            elif x > 0.4:
                return "Looking Up"
            else:
                return "Forward"
                
    return "No Face"