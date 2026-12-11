
import cv2
import numpy as np


class ObjectDetector:

    def __init__(self):
        # Orange box colour range in HSV
        self.lower_color = np.array([5, 80, 20])
        self.upper_color = np.array([25, 255, 255])

        self.min_area = 1200

    def detect(self, frame):

        hsv = cv2.cvtColor(
            frame, cv2.COLOR_BGR2HSV
        )

        # Detect orange objects
        mask = cv2.inRange(
            hsv,
            self.lower_color,
            self.upper_color
        )

        # Remove small noise
        kernel = np.ones((3, 3), np.uint8)

        mask = cv2.morphologyEx(
            mask,
            cv2.MORPH_OPEN,
            kernel
        )

        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        detections = []

        for contour in contours:

            area = cv2.contourArea(contour)

            if area < self.min_area:
                continue

            x, y, w, h = cv2.boundingRect(contour)

            cx = x + w // 2
            cy = y + h // 2

            detections.append({
                "bbox": (x, y, w, h),
                "center": (cx, cy),
                "area": area
            })

        return detections
