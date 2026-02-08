import os
import pickle
import face_recognition

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
ENCODINGS_DIR = os.path.join(BASE_DIR, "encodings")

os.makedirs(ENCODINGS_DIR, exist_ok=True)

known_encodings = []
known_names = []

for person_name in os.listdir(DATASET_DIR):
    person_path = os.path.join(DATASET_DIR, person_name)

    if not os.path.isdir(person_path):
        continue

    for image_name in os.listdir(person_path):
        image_path = os.path.join(person_path, image_name)

        image = face_recognition.load_image_file(image_path)
        encodings = face_recognition.face_encodings(image)

        if len(encodings) > 0:
            known_encodings.append(encodings[0])
            known_names.append(person_name)

data = {
    "encodings": known_encodings,
    "names": known_names
}

with open(os.path.join(ENCODINGS_DIR, "faces.pickle"), "wb") as f:
    pickle.dump(data, f)

print("✅ Training complete. Encodings saved.")
