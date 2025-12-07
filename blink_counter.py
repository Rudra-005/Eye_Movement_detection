import cv2
from gaze_tracking import GazeTracking

class BlinkCounter:
    def __init__(self):
        self.blink_count = 0
        self.was_blinking = False
    
    def update(self, is_blinking):
        if is_blinking and not self.was_blinking:
            self.blink_count += 1
        self.was_blinking = is_blinking
    
    def get_count(self):
        return self.blink_count
    
    def reset(self):
        self.blink_count = 0
        self.was_blinking = False

gaze = GazeTracking()
blink_counter = BlinkCounter()
webcam = cv2.VideoCapture(0)

if not webcam.isOpened():
    print("Error: Could not open camera")
    exit()

print("Blink Counter - Press 'r' to reset, ESC to exit")

while True:
    ret, frame = webcam.read()
    
    if not ret or frame is None:
        continue
    
    gaze.refresh(frame)
    
    # Update blink counter
    is_blinking = gaze.is_blinking()
    blink_counter.update(is_blinking)
    
    frame = gaze.annotated_frame()
    
    # Display blink count
    cv2.putText(frame, f"Blinks: {blink_counter.get_count()}", (50, 50), 
                cv2.FONT_HERSHEY_DUPLEX, 1.5, (0, 255, 0), 2)
    
    # Display current status
    status = "Blinking" if is_blinking else "Eyes Open"
    cv2.putText(frame, status, (50, 100), 
                cv2.FONT_HERSHEY_DUPLEX, 1, (255, 0, 0), 2)
    
    cv2.imshow("Blink Counter", frame)
    
    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC
        break
    elif key == ord('r'):  # Reset counter
        blink_counter.reset()
        print("Blink counter reset")

webcam.release()
cv2.destroyAllWindows()
print(f"Final blink count: {blink_counter.get_count()}")