import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"

import cv2
import numpy as np
from ultralytics import YOLO
import easyocr


class VehicleRecognitionModel:

    def __init__(self):
        self.model = self.load_model()

    # ---------------- LOAD MODELS ----------------
    def load_model(self):
        print("Loading vehicle recognition models...")

        yolo_model = YOLO("yolov8n.pt")
        ocr_reader = easyocr.Reader(['en'], gpu=False)

        print("Vehicle models loaded successfully")

        return {
            "detector": yolo_model,
            "ocr": ocr_reader
        }

    # ---------------- VEHICLE DETECTION ----------------
    def detect_vehicles(self, frame):
        return self.model["detector"](frame)

    # ---------------- VEHICLE COLOR (HSV BASED) ----------------
    def detect_color(self, vehicle_img):
        if vehicle_img.size == 0:
            return "Unknown"

        # Resize for faster processing
        vehicle_img = cv2.resize(vehicle_img, (100, 100))

        # Convert to HSV
        hsv = cv2.cvtColor(vehicle_img, cv2.COLOR_BGR2HSV)

        h, s, v = cv2.split(hsv)

        # Remove very dark and very bright pixels
        mask = (v > 50) & (s > 40)

        if np.sum(mask) == 0:
            return "Unknown"

        mean_hue = np.mean(h[mask])

        # Hue-based color ranges
        if mean_hue < 10 or mean_hue > 160:
            return "Red"
        elif 10 <= mean_hue < 25:
            return "Orange"
        elif 25 <= mean_hue < 35:
            return "Yellow"
        elif 33 <= mean_hue < 90:
            return "Green"
        elif 85 <= mean_hue < 125:
            return "Blue"
        elif 125 <= mean_hue < 160:
            return "Purple"

        # Fallback for grayscale vehicles
        mean_v = np.mean(v)
        if mean_v > 180:
            return "White"
        elif mean_v < 60:
            return "Black"
        else:
            return "Gray"

    # ---------------- NUMBER PLATE OCR ----------------
    def read_number_plate(self, vehicle_img):
        if vehicle_img.size == 0:
            return "Not Detected"

        gray = cv2.cvtColor(vehicle_img, cv2.COLOR_BGR2GRAY)
        gray = cv2.bilateralFilter(gray, 11, 17, 17)
        edged = cv2.Canny(gray, 30, 200)

        result = self.model["ocr"].readtext(edged)

        if len(result) > 0:
            return result[0][1]

        return "Not Detected"
