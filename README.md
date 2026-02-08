# Smart Attendance System using Face Recognition

## 📌 Project Overview

This project is a **Smart Attendance System** that uses **Face Recognition** to automatically detect and mark attendance of students/employees in real time using a webcam. It eliminates manual attendance, reduces proxy issues, and improves accuracy.

The system captures face images, trains a face recognition model, recognizes faces through a live camera feed, and stores attendance records in a CSV (Excel‑style) file.

---

## 👥 Team Details

* **Team Size:** 2 Members
* **Member 1:** Face Recognition, Camera Integration, Attendance Logic
* **Member 2:** Dataset Management, Training, Report Viewing

---

## 🛠️ Technologies Used

* **Programming Language:** Python 3.11
* **IDE:** Visual Studio Code
* **Libraries:**

  * OpenCV (cv2)
  * face_recognition
  * dlib
  * numpy
  * pickle
  * pandas

---

## 📂 Project Structure

```
face-recognition/
│
├── dataset/              # Stored face images (person-wise folders)
├── encodings/            # Trained face encodings
│   └── faces.pickle
├── src/                  # Source code files
│   ├── capture_faces.py
│   ├── train_faces.py
│   ├── recognize_faces.py
│   ├── attendance.py
│   └── view_attendance.py
├── attendance.csv        # Attendance report (auto-generated)
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone / Download Project

```bash
git clone <repository-link>
cd face-recognition
```

### 2️⃣ Install Required Libraries

```bash
pip install opencv-python face-recognition numpy pandas
```

> ⚠️ Make sure **CMake** and **Visual C++ Build Tools** are installed for `dlib`.

---

## 🚀 How to Run the Project

### Step 1: Capture Face Images

```bash
python src/capture_faces.py
```

* Enter the person’s name
* Camera opens and captures face images
* Press **Q** to stop

---

### Step 2: Train Face Encodings

```bash
python src/train_faces.py
```

* Trains the model using captured images
* Saves encodings in `encodings/faces.pickle`

---

### Step 3: Recognize Faces & Mark Attendance

```bash
python -m src.recognize_faces
```

* Camera opens
* Recognizes known faces
* Marks attendance automatically in `attendance.csv`

---

### Step 4: View Attendance Report

```bash
python src/view_attendance.py
```

* Displays attendance in Excel‑style table format

---

## 📊 Output

* Real-time face recognition with name display
* Automatic attendance marking
* CSV attendance report compatible with Excel

---

## ✅ Features

* Real-time face detection
* Automatic attendance marking
* Prevents duplicate entries per day
* Simple & user-friendly
* Works with multiple users

---

## 🔮 Future Enhancements

* GUI using Tkinter
* Database integration (MySQL)
* Cloud storage
* Masked face detection
* Mobile app integration

---

## 🎓 Conclusion

This project demonstrates how **Computer Vision and Machine Learning** can be applied to build a real-world **Smart Attendance System**. It is efficient, scalable, and suitable for educational and organizational use.

---

## 📌 Author

Developed as an academic mini-project using Python & Face Recognition.
