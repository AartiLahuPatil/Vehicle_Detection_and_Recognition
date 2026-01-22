# 🚗 Vehicle Recognition System (Real-Time)

## 📌 Overview
This project is a **real-time vehicle recognition system** built using **Computer Vision and Deep Learning**.  
It detects vehicles from images or live webcam feed, identifies the **vehicle type**, **vehicle color**, and **number plate**, and stores the information in a **Microsoft SQL Server (MSSQL) database**.

---

## ✨ Features
- Real-time vehicle detection using **YOLOv8**
- Vehicle type recognition (Car, Bus, Truck, Motorcycle, Bicycle)
- HSV-based vehicle color detection
- Number plate recognition using **EasyOCR**
- MSSQL database integration
- Image-based and webcam-based execution
- Modular and scalable project structure

---

## 🧠 Technologies Used
- **Python**
- **OpenCV**
- **YOLOv8 (Ultralytics)**
- **EasyOCR**
- **NumPy**
- **PyODBC**
- **Microsoft SQL Server**

---

## 🤖 Model Details
- **Model:** YOLOv8 (`yolov8n.pt`)
- **Type:** Object Detection
- **Dataset:** COCO
- **Purpose:** Detect vehicles in real time

---

## 📁 Project Structure
Vehicle/
├── model/
│ └── vehicle_recognition_model.py
├── database/
│ └── db.py
├── test_images/
│ ├── test1.jpeg
│ ├── test2.jpeg
│ ├── test3.jpeg
│ └── test4.jpeg
├── recognize_realtime.py
├── recognize_image.py
├── requirements.txt
└── README.md


---

## ⚙️ How It Works
1. Capture frame from webcam or image
2. Detect vehicles using YOLOv8
3. Crop vehicle regions
4. Detect vehicle color using HSV color space
5. Read number plate using EasyOCR
6. Store vehicle data in MSSQL database
7. Display results in real time

---

## 🎨 Vehicle Color Detection
- Converts vehicle image to HSV color space
- Uses dominant hue detection
- Handles lighting and shadows better than RGB

---

## 🔤 Number Plate Recognition
- Image preprocessing (grayscale, filtering)
- Text extraction using EasyOCR
- Displays detected plate or “Not Detected”

---

## 🗄️ Database (MSSQL)


## Output

- Bounding boxes around vehicles

- Vehicle type, color, and number plate displayed

- Data saved automatically in MSSQL database

## Future Enhancements

- Vehicle tracking with unique IDs

- ML-based color classification

- License plate validation

- Dashboard visualization