import cv2
from qreader import QReader

detector = QReader(model_size='n') 

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera")
    exit()

print("Starting Real-time QReader... Press 'ESC' to exit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    decoded_text, detections = detector.detect_and_decode(image=frame, return_detections=True)

    if decoded_text and detections:
        for text, info in zip(decoded_text, detections):
            if text is not None: # output msg
                points = info['quad_xy'].astype(int)
                
                cv2.polylines(frame, [points], isClosed=True, color=(0, 255, 0), thickness=3)
                
                cv2.putText(frame, text, (points[0][0], points[0][1] - 10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                
                cx, cy = info['cxcy']
                print(f"Decoded: {text} | Center X: {cx:.2f} Y: {cy:.2f}")

    cv2.imshow("QReader Real-time", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()