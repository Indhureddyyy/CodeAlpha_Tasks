import cv2
import numpy as np
from ultralytics import YOLO
from sort import Sort

model = YOLO("yolov8s.pt")
tracker = Sort()

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ ERROR: Camera not opened")
    exit()

while True:
    ret, frame = cap.read()

    if not ret or frame is None:
        print("❌ Frame not received")
        continue

    # Resize for stability
    frame = cv2.resize(frame, (640, 480))

    results = model(frame, stream=True)

    detections = []

    for r in results:
        for box in r.boxes:
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            if conf > 0.25:
                detections.append([x1, y1, x2, y2, conf])
                label = model.names[cls]
                cv2.putText(frame, f"{label} {conf:.2f}",
                            (x1, y1 - 5),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                            (0, 255, 0), 2)

    detections = np.array(detections)

    if len(detections) > 0:
        tracks = tracker.update(detections)
        for t in tracks:
            x1, y1, x2, y2, tid = map(int, t)
            cv2.rectangle(frame, (x1, y1), (x2, y2),
                          (0, 255, 0), 2)
            cv2.putText(frame, f"ID {tid}",
                        (x1, y2 + 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                        (0, 255, 0), 2)

    cv2.imshow("Object Detection & Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
