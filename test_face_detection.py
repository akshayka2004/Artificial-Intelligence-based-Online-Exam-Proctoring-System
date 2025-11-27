import cv2
import dlib
import os

print("=== Testing Face Detection Components ===\n")

# Test 1: Check if dlib is properly imported
print("Test 1: Checking dlib import...")
try:
    detector = dlib.get_frontal_face_detector()
    print("✅ dlib imported successfully")
    print(f"   Detector type: {type(detector)}")
except Exception as e:
    print(f"❌ Error importing dlib: {e}")
    exit(1)

# Test 2: Check if the shape predictor model exists
print("\nTest 2: Checking shape predictor model...")
model_path = "shape_predictor_model/shape_predictor_68_face_landmarks.dat"
if os.path.exists(model_path):
    print(f"✅ Model file exists at {model_path}")
    try:
        predictor = dlib.shape_predictor(model_path)
        print("✅ Model loaded successfully")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        exit(1)
else:
    print(f"❌ Model file not found at {model_path}")
    exit(1)

# Test 3: Check camera access
print("\nTest 3: Checking camera access...")
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ Cannot open camera")
    exit(1)

ret, frame = cap.read()
if not ret:
    print("❌ Cannot read from camera")
    cap.release()
    exit(1)

print("✅ Camera accessible")
print(f"   Frame shape: {frame.shape}")

# Test 4: Try to detect a face
print("\nTest 4: Attempting face detection...")
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

# Try different upsampling values
for upsample in [0, 1, 2]:
    print(f"\n   Testing with upsample={upsample}...")
    faces = detector(gray, upsample)
    print(f"   Found {len(faces)} face(s)")
    
    if len(faces) > 0:
        for i, rect in enumerate(faces):
            print(f"   Face {i+1}: ({rect.left()}, {rect.top()}) to ({rect.right()}, {rect.bottom()})")

# Test 5: Save test image
cv2.imwrite("test_face_detection_frame.jpg", frame)
print("\n✅ Test frame saved as 'test_face_detection_frame.jpg'")

# Test 6: Try face detection with visualization
print("\nTest 6: Creating visualization...")
faces = detector(gray, 1)
for rect in faces:
    cv2.rectangle(frame, 
                  (rect.left(), rect.top()), 
                  (rect.right(), rect.bottom()), 
                  (0, 255, 0), 2)
    
    # Try to get landmarks
    try:
        shape = predictor(gray, rect)
        for i in range(68):
            p = shape.part(i)
            cv2.circle(frame, (p.x, p.y), 2, (0, 0, 255), -1)
        print("✅ Landmarks detected successfully")
    except Exception as e:
        print(f"❌ Error getting landmarks: {e}")

cv2.imwrite("test_face_detection_result.jpg", frame)
print("✅ Result saved as 'test_face_detection_result.jpg'")

cap.release()

print("\n=== Test Complete ===")
if len(faces) == 0:
    print("\n⚠️  WARNING: No faces detected in the test!")
    print("Possible issues:")
    print("  1. Poor lighting conditions")
    print("  2. Camera not pointed at face")
    print("  3. Face too small or too large in frame")
    print("  4. Face at extreme angle")
    print("\nTry:")
    print("  - Ensure good lighting")
    print("  - Position your face clearly in front of camera")
    print("  - Move closer or further from camera")
else:
    print(f"\n✅ SUCCESS: Detected {len(faces)} face(s)")
