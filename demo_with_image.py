import cv2
import numpy as np
from gaze_tracking import GazeTracking

# Create a simple test image with a face-like pattern
def create_test_image():
    # Create a blank image
    img = np.zeros((480, 640, 3), dtype=np.uint8)
    img.fill(200)  # Light gray background
    
    # Draw a simple face
    cv2.circle(img, (320, 240), 100, (150, 150, 150), -1)  # Face
    cv2.circle(img, (290, 220), 15, (0, 0, 0), -1)  # Left eye
    cv2.circle(img, (350, 220), 15, (0, 0, 0), -1)  # Right eye
    cv2.ellipse(img, (320, 280), (30, 15), 0, 0, 180, (0, 0, 0), 2)  # Mouth
    
    return img

print("GazeTracking Demo - Using test image")
print("Press ESC to exit")

gaze = GazeTracking()
test_frame = create_test_image()

while True:
    # Use the test image as frame
    frame = test_frame.copy()
    
    # Send frame to GazeTracking
    gaze.refresh(frame)
    
    # Get annotated frame
    annotated_frame = gaze.annotated_frame()
    text = ""
    
    if gaze.is_blinking():
        text = "Blinking"
    elif gaze.is_right():
        text = "Looking right"
    elif gaze.is_left():
        text = "Looking left"
    elif gaze.is_center():
        text = "Looking center"
    else:
        text = "No face detected"
    
    cv2.putText(annotated_frame, text, (90, 60), cv2.FONT_HERSHEY_DUPLEX, 1.6, (147, 58, 31), 2)
    
    left_pupil = gaze.pupil_left_coords()
    right_pupil = gaze.pupil_right_coords()
    cv2.putText(annotated_frame, "Left pupil:  " + str(left_pupil), (90, 130), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)
    cv2.putText(annotated_frame, "Right pupil: " + str(right_pupil), (90, 165), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)
    
    cv2.imshow("GazeTracking Demo", annotated_frame)
    
    if cv2.waitKey(1) == 27:  # ESC key
        break

cv2.destroyAllWindows()
print("Demo completed")