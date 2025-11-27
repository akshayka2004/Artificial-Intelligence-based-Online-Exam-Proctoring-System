import os
import cv2
import sys

def check_file(path, description):
    if os.path.exists(path):
        print(f"[PASS] {description} found at {path}")
        return True
    else:
        print(f"[FAIL] {description} NOT found at {path}")
        return False

def check_camera():
    try:
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("[FAIL] Camera could not be opened.")
            return False
        ret, frame = cap.read()
        if not ret:
            print("[FAIL] Could not read frame from camera.")
            return False
        print("[PASS] Camera accessed successfully.")
        cap.release()
        return True
    except Exception as e:
        print(f"[FAIL] Camera check failed with error: {e}")
        return False

def check_dependencies():
    required = ['cv2', 'numpy', 'pyaudio', 'flask', 'imutils']
    missing = []
    for package in required:
        try:
            __import__(package)
            print(f"[PASS] Package '{package}' is installed.")
        except ImportError:
            print(f"[FAIL] Package '{package}' is MISSING.")
            missing.append(package)
    return len(missing) == 0

def main():
    print("=== System Health Check ===")
    
    # 1. Check Dependencies
    print("\n--- Checking Dependencies ---")
    deps_ok = check_dependencies()
    
    # 2. Check Models
    print("\n--- Checking Models ---")
    models_ok = True
    models_ok &= check_file("lbfmodel.yaml", "Facemark LBF Model")
    models_ok &= check_file("object_detection_model/weights/yolov3-tiny.weights", "YOLO Weights")
    models_ok &= check_file("object_detection_model/config/yolov3-tiny.cfg", "YOLO Config")
    models_ok &= check_file("object_detection_model/objectLabels/coco.names", "COCO Names")
    
    # 3. Check Hardware
    print("\n--- Checking Hardware ---")
    hw_ok = check_camera()
    
    print("\n=== Summary ===")
    if deps_ok and models_ok and hw_ok:
        print("System is HEALTHY. All checks passed.")
    else:
        print("System has ISSUES. Please resolve the failures above.")

if __name__ == "__main__":
    main()
