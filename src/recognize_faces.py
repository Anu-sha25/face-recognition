import cv2
import pickle
import face_recognition
import os
import numpy as np
from src.attendance import mark_attendance



# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENCODINGS_PATH = os.path.join(BASE_DIR, "encodings", "faces.pickle")

# Load trained encodings
with open(ENCODINGS_PATH, "rb") as f:
    data = pickle.load(f)

# Start camera
cap = cv2.VideoCapture(0)

print("🎥 Camera started. Press Q to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect faces and encodings
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    for encoding, location in zip(face_encodings, face_locations):

        # Compare faces using distance
        distances = face_recognition.face_distance(data["encodings"], encoding)
        best_match_index = np.argmin(distances)

        name = "Unknown"

        # Threshold for accuracy (lower = stricter)
        if distances[best_match_index] < 0.5:
            name = data["names"][best_match_index]
            mark_attendance(name)

        # Draw rectangle and name
        top, right, bottom, left = location
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(
            frame,
            name,
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Smart Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
