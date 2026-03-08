import cv2
from ultralytics import YOLO

# Load AI model
model = YOLO("yolov8n.pt")

video = cv2.VideoCapture("videos/traffic.mp4")

while True:

    ret, frame = video.read()

    if not ret:
        break

    results = model(frame, verbose=False)

    vehicle_count = 0
    emergency_detected = False

    for r in results:
        for box in r.boxes:

            cls = int(box.cls)

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            label = model.names[cls]

            # Detect vehicles
            if label in ["car","motorcycle","bus","truck"]:
                vehicle_count += 1

                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

                cv2.putText(frame,label,(x1,y1-5),
                cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,255,0),2)

            # Detect ambulance (simulated using bus class)
            if label == "bus":
                emergency_detected = True

    # Signal Logic
    if emergency_detected:
        signal = "GREEN CORRIDOR ACTIVATED"
    else:
        if vehicle_count > 20:
            signal = "GREEN LONG"
        elif vehicle_count > 10:
            signal = "GREEN MEDIUM"
        else:
            signal = "GREEN SHORT"

    cv2.putText(frame,f"Vehicles: {vehicle_count}",
                (20,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2)

    cv2.putText(frame,f"Signal: {signal}",
                (20,100),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255,0,0),
                2)

    if emergency_detected:
        cv2.putText(frame,"EMERGENCY VEHICLE DETECTED",
                    (20,150),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,0,255),
                    3)

    cv2.imshow("AI Traffic System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

video.release()
cv2.destroyAllWindows()