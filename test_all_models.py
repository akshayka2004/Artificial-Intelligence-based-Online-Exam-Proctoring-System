import cv2
import time
import numpy as np
from facial_detections import detectFace
from blink_detection import isBlinking
from mouth_tracking import mouthTrack
from object_detection import detectObject
from eye_tracker import gazeDetection
from head_pose_estimation import head_pose_detection
from facemark_helper import FacemarkHelper

def test_all_models():
    print("=== Starting Comprehensive Model Test ===")
    
    # Initialize camera
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Error: Could not open camera.")
        return

    # Warmup
    print("Camera warming up...")
    time.sleep(2)
    
    start_time = time.time()
    frame_count = 0
    
    print("Capturing frames... Press 'q' to quit (if running locally) or wait for 50 frames.")

    while frame_count < 50:
        ret, frame = cap.read()
        if not ret:
            print("❌ Error: Could not read frame.")
            break

        frame_count += 1
        display_frame = frame.copy()
        
        # 1. Face Detection
        face_start = time.time()
        faceCount, faces = detectFace(frame)
        face_time = (time.time() - face_start) * 1000
        
        info_text = [f"Frame: {frame_count}"]
        info_text.append(f"Faces: {faceCount} ({face_time:.1f}ms)")

        if faceCount > 0:
            # Draw faces is already done in detectFace but we want to use the 'faces' list for other models
            # detectFace modifies the frame passed to it, so 'frame' has lines on it now.
            # We'll use 'frame' for other detections to be consistent with main.py
            
            # 2. Blink Detection
            blink_start = time.time()
            blinkStatus = isBlinking(faces, frame)
            blink_time = (time.time() - blink_start) * 1000
            info_text.append(f"Blink: {blinkStatus[2]} ({blink_time:.1f}ms)")
            
            # 3. Gaze Detection
            gaze_start = time.time()
            gazeStatus = gazeDetection(faces, frame)
            gaze_time = (time.time() - gaze_start) * 1000
            info_text.append(f"Gaze: {gazeStatus} ({gaze_time:.1f}ms)")
            
            # 4. Mouth Tracking
            mouth_start = time.time()
            mouthStatus = mouthTrack(faces, frame)
            mouth_time = (time.time() - mouth_start) * 1000
            info_text.append(f"Mouth: {mouthStatus} ({mouth_time:.1f}ms)")
            
            # 5. Head Pose
            pose_start = time.time()
            poseStatus = head_pose_detection(faces, frame)
            pose_time = (time.time() - pose_start) * 1000
            info_text.append(f"Head: {poseStatus} ({pose_time:.1f}ms)")
        else:
            info_text.append("Skipping facial features (No Face)")

        # 6. Object Detection
        obj_start = time.time()
        objects = detectObject(frame)
        obj_time = (time.time() - obj_start) * 1000
        obj_str = ", ".join([label for label, conf in objects]) if objects else "None"
        info_text.append(f"Objects: {obj_str} ({obj_time:.1f}ms)")

        # Print status for this frame
        print(f"Frame {frame_count}: " + " | ".join(info_text))
        
        # Save the 10th, 30th, and 50th frame to verify visualization
        if frame_count in [10, 30, 50]:
            filename = f"debug_frame_{frame_count}.jpg"
            # Add info text to image
            y0, dy = 30, 25
            for i, line in enumerate(info_text):
                y = y0 + i * dy
                cv2.putText(frame, line, (10, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            cv2.imwrite(filename, frame)
            print(f"📸 Saved debug image: {filename}")

    cap.release()
    print("=== Test Complete ===")

if __name__ == "__main__":
    test_all_models()
