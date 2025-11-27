from facemark_helper import FacemarkHelper
import cv2
from imutils import face_utils

# Initialize helper
helper = FacemarkHelper()

def detectFace(frame):
    """
    Input: It will receive a video frame, from the front camera
    Output: Returns the counts of faces (detect all the faces and localize them) detected by the dlib's face detector
    """
    #Converting 3-channel images to 1-channel image
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Resize frame for better face detection (dlib works better with larger frames)
    # If frame is too small, resize it
    height, width = gray.shape
    if width < 640:
        scale_percent = 640 / width
        new_width = int(width * scale_percent)
        new_height = int(height * scale_percent)
        gray = cv2.resize(gray, (new_width, new_height), interpolation=cv2.INTER_LINEAR)
        scale_back = True
    else:
        scale_back = False
        scale_percent = 1.0

    # Detect faces using helper with upsampling for better detection
    # upsample=1 makes it more likely to detect faces but slower
    faces = helper.detect_faces(gray, upsample_num=1)
    
    # Scale back face coordinates if we resized
    if scale_back and len(faces) > 0:
        faces = [(int(x/scale_percent), int(y/scale_percent), 
                  int(w/scale_percent), int(h/scale_percent)) 
                 for (x, y, w, h) in faces]

    #Count the number of the faces
    faceCount = len(faces)

    for face in faces:
        x, y, w, h = face
        
        # Draw fancy corners of the rectangle around the face
        # Top left corner
        cv2.line(frame, (x, y), (x + 20, y), (0, 255, 255), 2)
        cv2.line(frame, (x, y), (x, y + 20), (0, 255, 255), 2)

        # Top right corner
        cv2.line(frame, (x + w, y), (x + w - 20, y), (0, 255, 255), 2)
        cv2.line(frame, (x + w, y), (x + w, y + 20), (0, 255, 255), 2)

        # Bottom left corner
        cv2.line(frame, (x, y + h), (x + 20, y + h), (0, 255, 255), 2)
        cv2.line(frame, (x, y + h), (x, y + h - 20), (0, 255, 255), 2)
        
        # Bottom right corner
        cv2.line(frame, (x + w, y + h), (x + w - 20, y + h), (0, 255, 255), 2)
        cv2.line(frame, (x + w, y + h), (x + w, y + h - 20), (0, 255, 255), 2)

        #Determine the facial landmarks for the face region
        # Use original frame gray for landmarks
        frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        landmarks = helper.get_landmarks(frame_gray, face)

        if landmarks:
            for (a,b) in landmarks:
                #Draw the circle on the face
                cv2.circle(frame, (a, b), 2, (255, 255, 0), -1)

    return (faceCount, faces)