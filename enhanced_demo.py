import cv2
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

print("Enhanced GazeTracking Demo")
print("Press ESC to exit")

gaze = EnhancedGazeTracking()
webcam = cv2.VideoCapture(0)

while True:
    _, frame = webcam.read()
    gaze.refresh(frame)
    
    new_frame = gaze.annotated_frame()
    direction = gaze.get_gaze_direction()
    
    # Display ratios for debugging
    h_ratio = gaze.horizontal_ratio() if gaze.pupils_located else None
    v_ratio = gaze.vertical_ratio() if gaze.pupils_located else None
    
    cv2.putText(new_frame, direction, (60, 60), cv2.FONT_HERSHEY_DUPLEX, 1.5, (0, 255, 0), 2)
    
    if h_ratio is not None and v_ratio is not None:
        cv2.putText(new_frame, f"H: {h_ratio:.2f}", (60, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(new_frame, f"V: {v_ratio:.2f}", (60, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    cv2.imshow("Enhanced Gaze Tracking", new_frame)
    
    if cv2.waitKey(1) == 27:
        break

webcam.release()
cv2.destroyAllWindows()