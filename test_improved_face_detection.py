import cv2
from facial_detections import detectFace
import time

print("=== Testing Improved Face Detection ===\n")

# Open camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ Cannot open camera")
    exit(1)

print("✅ Camera opened successfully")
print("ℹ️  Taking a snapshot in 2 seconds...")
print("   Please position your face clearly in front of the camera")
time.sleep(2)

# Read frame
ret, frame = cap.read()
if not ret:
    print("❌ Cannot read from camera")
    cap.release()
    exit(1)

print(f"✅ Frame captured: {frame.shape}")

# Test face detection
print("\nTesting face detection...")
faceCount, faces = detectFace(frame)

print(f"\n{'='*50}")
print(f"RESULT: Detected {faceCount} face(s)")
print(f"{'='*50}\n")

if faceCount > 0:
    print("✅ SUCCESS! Face detection is working!")
    for i, (x, y, w, h) in enumerate(faces):
        print(f"   Face {i+1}: Position ({x}, {y}), Size {w}x{h}")
else:
    print("❌ No faces detected")
    print("\nTroubleshooting tips:")
    print("  1. Ensure good lighting - turn on lights or move near a window")
    print("  2. Position your face directly facing the camera")
    print("  3. Move closer to the camera (within 1-3 feet)")
    print("  4. Ensure your entire face is visible (no partial occlusion)")
    print("  5. Look directly at the camera")

# Save the result
cv2.imwrite("improved_face_detection_result.jpg", frame)
print(f"\n📷 Result image saved as 'improved_face_detection_result.jpg'")

cap.release()
print("\n=== Test Complete ===")
