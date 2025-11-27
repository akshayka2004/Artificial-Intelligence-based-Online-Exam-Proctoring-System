from facemark_helper import FacemarkHelper
import cv2
import numpy as np

# Initialize helper
helper = FacemarkHelper()

def createMask(frame):
    #Receives video frame and return black mask with the size of the window's frame
    height, width, channels = frame.shape
    mask = np.zeros((height, width), np.uint8)
    return mask

def extractEye(mask, region, frame):
    #Extract eyes i.e. iris, pupil, sclera

    #Put the polylines on the mask in the left and right eye region
    cv2.polylines(mask, [region], True, 255, 2)
    cv2.fillPoly(mask, [region], 255)

    #Eyes contains a masked frame for both the eyes
    eyes = cv2.bitwise_and(frame, frame, mask=mask)
    return eyes

def eyeSegmentationAndReturnWhite(img, side):
    height, width = img.shape

    if (side == 'left'):
        img = img[0:height, 0:int(width/2)]
        return cv2.countNonZero(img)
    else:
        img = img[0:height, int(width/2):width]
        return cv2.countNonZero(img)

def gazeDetection(faces, frame):
    TrialRation = 1.2
    result = ""
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    for face in faces:
        landmarks = helper.get_landmarks(gray, face)
        
        if landmarks and len(landmarks) >= 68:
            # helper.LEFT_EYE and helper.RIGHT_EYE are indices
            leftEyeIndices = helper.LEFT_EYE
            rightEyeIndices = helper.RIGHT_EYE
            
            leftEyeRegion = np.array([landmarks[i] for i in leftEyeIndices], np.int32)
            rightEyeRegion = np.array([landmarks[i] for i in rightEyeIndices], np.int32)

            #Now we have to track the replica of eye i.e. iris, pupil, sclera
            mask = createMask(frame)
            
            # Extract eyes needs list of regions if we want to do both, but extractEye function takes 'region'
            # The original code passed [leftEyeRegion, rightEyeRegion] but extractEye used 'region' in polylines
            # cv2.polylines expects a list of points, or list of lists of points?
            # cv2.polylines(img, pts, isClosed, color, thickness) where pts is array of polygons
            # Let's do one by one or combined
            
            # Combined mask for both eyes
            cv2.polylines(mask, [leftEyeRegion], True, 255, 2)
            cv2.fillPoly(mask, [leftEyeRegion], 255)
            cv2.polylines(mask, [rightEyeRegion], True, 255, 2)
            cv2.fillPoly(mask, [rightEyeRegion], 255)
            
            eyes = cv2.bitwise_and(frame, frame, mask=mask)

            #extracting the rectangular region covering whole of the eye and presenting it on a seperate region
            lmin_x = np.min(leftEyeRegion[:,0])
            lmax_x = np.max(leftEyeRegion[:,0])
            lmin_y = np.min(leftEyeRegion[:,1])
            lmax_y = np.max(leftEyeRegion[:,1])

            rmin_x = np.min(rightEyeRegion[:,0])
            rmax_x = np.max(rightEyeRegion[:,0])
            rmin_y = np.min(rightEyeRegion[:,1])
            rmax_y = np.max(rightEyeRegion[:,1])

            left = eyes[lmin_y:lmax_y, lmin_x:lmax_x]
            right = eyes[rmin_y:rmax_y, rmin_x:rmax_x]

            #converting normal image to grayscale
            if left.size == 0 or right.size == 0:
                continue
                
            leftGrayEye = cv2.cvtColor(left, cv2.COLOR_BGR2GRAY)
            rightGrayEye = cv2.cvtColor(right, cv2.COLOR_BGR2GRAY)

            #THRESHOLD APPLICATION
            #Adaptive threshold
            try:
                leftTh = cv2.adaptiveThreshold(leftGrayEye, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)
                rightTh = cv2.adaptiveThreshold(rightGrayEye, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)
            except:
                continue

            #leftTh = person's left eye
            leftSideOfLeftEye = eyeSegmentationAndReturnWhite(leftTh, 'right')
            rightSideOfLeftEye = eyeSegmentationAndReturnWhite(leftTh, 'left')

            #rightTh = person's right eye
            leftSideOfRightEye = eyeSegmentationAndReturnWhite(rightTh, 'right')
            rightSideOfRightEye = eyeSegmentationAndReturnWhite(rightTh, 'left')

            if (rightSideOfRightEye >= TrialRation * leftSideOfRightEye):
                result = 'left'
            elif (leftSideOfLeftEye >= TrialRation * rightSideOfLeftEye):
                result = 'right'
            else:
                result = 'center'
                
            return result
        
    return "No Face"
