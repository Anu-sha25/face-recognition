import cv2
import os

name = input("Enter your name: ").strip()

dataset_dir = "dataset"
person_dir = os.path.join(dataset_dir, name)

os.makedirs(person_dir, exist_ok=True)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0)
count = 0

print("Camera starting... Look at the camera")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to access camera")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        face = frame[y:y+h, x:x+w]
        img_path = os.path.join(person_dir, f"{count}.jpg")
        cv2.imwrite(img_path, face)

        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.putText(frame, f"{count}", (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

    cv2.imshow("Capture Faces", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    if count >= 30:
        break

cap.release()
cv2.destroyAllWindows()

print(f"Captured {count} images for {name}")
