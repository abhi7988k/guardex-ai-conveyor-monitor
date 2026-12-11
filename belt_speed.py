
import cv2
import numpy as np
import time


class BeltSpeedEstimator:

    def __init__(self, smoothing=0.35):

        self.previous_gray = None
        self.previous_time = None

        self.smoothing = smoothing
        self.current_speed = 0.0

        # Use a larger area of the conveyor belt
        self.roi = (70, 180, 900, 400)

    def update(self, frame):

        current_time = time.perf_counter()

        x1, y1, x2, y2 = self.roi

        belt_region = frame[y1:y2, x1:x2]

        gray = cv2.cvtColor(
            belt_region,
            cv2.COLOR_BGR2GRAY
        )

        hsv = cv2.cvtColor(
            belt_region,
            cv2.COLOR_BGR2HSV
        )

        # Ignore the orange boxes
        lower_orange = np.array([5, 80, 60])
        upper_orange = np.array([25, 255, 255])

        object_mask = cv2.inRange(
            hsv,
            lower_orange,
            upper_orange
        )

        belt_mask = cv2.bitwise_not(object_mask)

        if self.previous_gray is None:

            self.previous_gray = gray
            self.previous_time = current_time

            return 0.0

        elapsed_time = current_time - self.previous_time

        if elapsed_time <= 0:
            return self.current_speed

        # Calculate movement between consecutive frames
        flow = cv2.calcOpticalFlowFarneback(
            self.previous_gray,
            gray,
            None,
            0.5,
            3,
            21,
            3,
            5,
            1.2,
            0
        )

        horizontal_flow = flow[:, :, 0]

        vertical_flow = flow[:, :, 1]

        # Select pixels with useful horizontal movement
        valid_pixels = (
            (belt_mask > 0) &
            (np.abs(horizontal_flow) > 0.25) &
            (np.abs(vertical_flow) < 2.0)
        )

        if np.count_nonzero(valid_pixels) > 100:

            movement = np.median(
                horizontal_flow[valid_pixels]
            )

        else:

            movement = 0.0

        # Convert movement into pixels per second
        measured_speed = abs(movement) / elapsed_time

        # Ignore very small movements caused by noise
        if measured_speed < 5.0:
            measured_speed = 0.0

        # # Smooth the estimated speed
        # self.current_speed = (
        #     self.smoothing * measured_speed
        #     + (1 - self.smoothing) * self.current_speed
        # )

        # Use the first valid measurement immediately
        if self.current_speed == 0.0 and measured_speed > 0:
          self.current_speed = measured_speed
        else:
       # Smooth subsequent speed measurements
          self.current_speed = (
              self.smoothing * measured_speed
              + (1 - self.smoothing) * self.current_speed
        )

        self.previous_gray = gray
        self.previous_time = current_time

        return self.current_speed
