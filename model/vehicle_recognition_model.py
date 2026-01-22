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
        self.names = self.model["detector"].names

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

    # ---------------- VEHICLE COLOR ----------------
    def detect_color(self, vehicle_img):
        if vehicle_img.size == 0:
            return "Unknown"

        vehicle_img = cv2.resize(vehicle_img, (50, 50))
        avg_color = np.mean(vehicle_img, axis=(0, 1))

        b, g, r = avg_color

        if r > g and r > b:
            return "Red"
        elif g > r and g > b:
            return "Green"
        elif b > r and b > g:
            return "Blue"
        elif r > 150 and g > 150 and b > 150:
            return "White"
        elif r < 80 and g < 80 and b < 80:
            return "Black"
        return "Other"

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
