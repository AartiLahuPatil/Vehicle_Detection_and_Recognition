import cv2
from model.vehicle_recognition_model import VehicleRecognitionModel
from database.db import save_vehicle

print("Loading vehicle recognition models...")
model = VehicleRecognitionModel()
print("Vehicle models loaded successfully")

cap = cv2.VideoCapture(0)
print("Camera started | Press Q to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to read frame")
        break

    results = model.detect_vehicles(frame)

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])

            # ✅ FIXED & WORKING
            label = model.names[cls]

            if label not in ["car", "truck", "bus", "motorbike"]:
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            vehicle = frame[y1:y2, x1:x2]

            color = model.detect_color(vehicle)
            plate = model.read_number_plate(vehicle)

            save_vehicle(label, color, plate)

            text = f"{label} | {color} | {plate}"
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
            cv2.putText(frame, text, (x1, y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

    cv2.imshow("Vehicle Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
