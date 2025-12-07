import cv2
import numpy as np
from gaze_tracking import GazeTracking

class EnhancedGazeTracking(GazeTracking):
    def get_gaze_direction(self):
        """Returns detailed gaze direction including up/down"""
        if not self.pupils_located:
            return "No face detected"
        
        h_ratio = self.horizontal_ratio()
        v_ratio = self.vertical_ratio()
        
        if self.is_blinking():
            return "Blinking"
        
        # Define thresholds
        h_left_thresh = 0.65
        h_right_thresh = 0.35
        v_up_thresh = 0.35
        v_down_thresh = 0.65
        
        # Determine horizontal direction
        if h_ratio <= h_right_thresh:
            h_dir = "right"
        elif h_ratio >= h_left_thresh:
            h_dir = "left"
        else:
            h_dir = "center"
        
        # Determine vertical direction
        if v_ratio <= v_up_thresh:
            v_dir = "up"
        elif v_ratio >= v_down_thresh:
            v_dir = "down"
        else:
            v_dir = "center"
        
        # Combine directions
        if h_dir == "center" and v_dir == "center":
            return "Looking center"
        elif h_dir == "center":
            return f"Looking {v_dir}"
        elif v_dir == "center":
            return f"Looking {h_dir}"
        else:
            return f"Looking {v_dir}-{h_dir}"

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

gaze = EnhancedGazeTracking()
test_frame = create_test_image()

while True:
    # Use the test image as frame
    frame = test_frame.copy()
    
    # Send frame to GazeTracking
    gaze.refresh(frame)
    
    # Get annotated frame
    annotated_frame = gaze.annotated_frame()
    text = gaze.get_gaze_direction()
    
    cv2.putText(annotated_frame, text, (90, 60), cv2.FONT_HERSHEY_DUPLEX, 1.6, (147, 58, 31), 2)
    
    left_pupil = gaze.pupil_left_coords()
    right_pupil = gaze.pupil_right_coords()
    cv2.putText(annotated_frame, "Left pupil:  " + str(left_pupil), (90, 130), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)
    cv2.putText(annotated_frame, "Right pupil: " + str(right_pupil), (90, 165), cv2.FONT_HERSHEY_DUPLEX, 0.9, (147, 58, 31), 1)
    
    # Display ratios for debugging
    h_ratio = gaze.horizontal_ratio() if gaze.pupils_located else None
    v_ratio = gaze.vertical_ratio() if gaze.pupils_located else None
    
    if h_ratio is not None and v_ratio is not None:
        cv2.putText(annotated_frame, f"H: {h_ratio:.2f}", (90, 200), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(annotated_frame, f"V: {v_ratio:.2f}", (90, 230), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    cv2.imshow("GazeTracking Demo", annotated_frame)
    
    if cv2.waitKey(1) == 27:  # ESC key
        break

cv2.destroyAllWindows()
print("Demo completed")