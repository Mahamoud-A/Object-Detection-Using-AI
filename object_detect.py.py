import cv2
from ultralytics import YOLO

# --- CONFIGURATION ---
# Challenge: "Download and integrate a trained model" 
# We load 'yolov8n.pt' (Nano version) which is small, fast, and highly accurate.
print("Loading AI Model...")
model = YOLO('yolov8n.pt') 

# --- REAL-TIME VIDEO CAPTURE ---
# Challenge: "Real-time video inference option" 
cap = cv2.VideoCapture(0) # '0' is usually the default webcam

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("Starting Camera... Press 'q' to quit.")

while True:
    # 1. Read a frame from the camera
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # 2. Let the AI 'look' at the frame
    # Challenge: "Label-based reporting" [cite: 45] (The model returns labels automatically)
    results = model(frame, verbose=False)

    # 3. Draw the bounding boxes on the frame
    # The plot() method handles the messy math of drawing boxes and writing text
    annotated_frame = results[0].plot()

    # 4. Show the result in a window
    cv2.imshow('Week 3 - Object Detection (YOLO)', annotated_frame)

    # 5. Quit if user presses 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()