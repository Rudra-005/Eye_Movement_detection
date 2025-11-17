import cv2

# Test camera access
webcam = cv2.VideoCapture(0)

if not webcam.isOpened():
    print("Error: Could not open webcam")
    exit()

print("Camera opened successfully. Press 'q' to quit.")

while True:
    ret, frame = webcam.read()
    
    if not ret:
        print("Error: Could not read frame from webcam")
        break
    
    cv2.imshow("Camera Test", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

webcam.release()
cv2.destroyAllWindows()