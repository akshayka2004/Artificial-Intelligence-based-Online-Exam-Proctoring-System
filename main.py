import cv2
import imutils
import time
import winsound
import threading
from facial_detections import detectFace
from blink_detection import isBlinking
from mouth_tracking import mouthTrack
from object_detection import detectObject
from eye_tracker import gazeDetection
from head_pose_estimation import head_pose_detection
from audio_detection import AudioDetector
from datetime import datetime

global data_record
data_record = []

running = True

#For Beeping
frequency = 2500
duration = 1000

#OpenCV videocapture for the webcam
cam = cv2.VideoCapture(0)

#If camera is already opened
if (cam.isOpened() == False):
    cam.open()

#Face Count If-else conditions
def faceCount_detection(faceCount):
    if faceCount > 1:
        remark = "Multiple faces has been detected."
    elif faceCount == 0:
        remark = "No face has been detected."
    else:
        remark = "Face detecting properly."
    return remark

global STATUS
STATUS = {"status": "OK", "message": ""}

# Global variables for threading
latest_frame = None
frame_lock = threading.Lock()
ai_running = True

def ai_processing_thread():
    global STATUS, latest_frame, ai_running, data_record
    
    # Start Audio Detection
    audio_detector = AudioDetector()
    audio_detector.start()
    
    last_violation_time = 0
    VIOLATION_HOLD_TIME = 3 # Seconds to hold the violation status (Sticky Alert)
    
    blinkCount = 0

    while ai_running:
        with frame_lock:
            if latest_frame is None:
                time.sleep(0.01)
                continue
            frame = latest_frame.copy()
        
        # AI Processing Logic
        record = []
        current_time = datetime.now().strftime("%H:%M:%S.%f")
        record.append(current_time)

        faceCount, faces = detectFace(frame)
        record.append(faceCount_detection(faceCount))
        
        current_status = {"status": "OK", "message": ""}
        
        # Check for violations
        if faceCount > 1:
            current_status = {"status": "VIOLATION", "message": "Multiple faces detected!"}
        elif faceCount == 0:
            current_status = {"status": "VIOLATION", "message": "No face detected!"}
        
        if faceCount == 1:
            # Blink Detection
            blinkStatus = isBlinking(faces, frame)
            if blinkStatus[2] == "Blink":
                blinkCount += 1
                record.append(blinkStatus[2] + " count: " + str(blinkCount))
            else:
                record.append(blinkStatus[2])

            # Gaze Detection
            eyeStatus = (gazeDetection(faces, frame))
            record.append(eyeStatus)

            # Mouth Position Detection
            mouthStatus = mouthTrack(faces, frame)
            record.append(mouthStatus)
            
            if mouthStatus == "Yawn":
                if current_status["status"] != "VIOLATION":
                    current_status = {"status": "WARNING", "message": "Mouth open / Speaking detected!"}

            # Object detection
            objectName = detectObject(frame)
            record.append(objectName)

            if len(objectName) > 1:
                current_status = {"status": "VIOLATION", "message": f"Object detected: {objectName}"}
                # winsound.Beep(frequency, duration)

            # Head Pose
            record.append(head_pose_detection(faces, frame))
            
            # Audio Detection
            if audio_detector.is_suspicious():
                print("Audio: Suspicious")
                record.append("Audio: Suspicious")
                if current_status["status"] != "VIOLATION":
                    current_status = {"status": "WARNING", "message": "Suspicious audio detected!"}
            else:
                record.append("Audio: Normal")
        
        data_record.append(record)
        
        # Sticky Alert Logic
        if current_status["status"] == "VIOLATION":
            STATUS = current_status
            last_violation_time = time.time()
        elif current_status["status"] == "WARNING":
            # Warnings are also sticky but less critical
            STATUS = current_status
            last_violation_time = time.time()
        elif time.time() - last_violation_time < VIOLATION_HOLD_TIME:
            # Keep the old violation/warning status
            pass 
        else:
            STATUS = {"status": "OK", "message": ""}
            
        # Sleep to limit AI CPU usage (approx 10 FPS for AI is enough)
        time.sleep(0.1)

    audio_detector.stop()

#Main function 
def proctoringAlgo():
    global latest_frame, ai_running
    
    # Start AI thread
    ai_thread = threading.Thread(target=ai_processing_thread)
    ai_thread.daemon = True
    ai_thread.start()

    while running:
        ret, frame = cam.read()
        if not ret:
            print("Error: Failed to read frame from camera")
            time.sleep(1)
            continue
        
        # Resize frame for faster processing
        frame = imutils.resize(frame, width=320)
        
        # Update shared frame
        with frame_lock:
            latest_frame = frame
            
        #Convert the frame to JPEG format
        _, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()
    
        yield (b'--frame\r\n'
           b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
        
        # Control frame rate of video feed (approx 30 FPS)
        time.sleep(0.03)

    ai_running = False
    ai_thread.join()
    cam.release()
    cv2.destroyAllWindows()



def main_app():

    # print(data_record)
    # Convert the list to a string with each element on a new line
    activityVal = "\n".join(map(str, data_record))
    # print(activityVal)

    with open('activity.txt', 'w') as file:
        file.write(str(activityVal))
