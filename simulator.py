
import cv2
import numpy as np
import random
import time

WIDTH = 960
HEIGHT = 540
FPS = 30

# Conveyor test timing
RUN_DURATION = 15
STOP_DURATION = 5
BELT_SPEED = 4.0


class ConveyorSimulator:

    def __init__(self):

        self.frame_count = 0
        self.belt_speed = BELT_SPEED
        self.offset = 0

        self.objects = []
        self.next_id = 1

        self.last_spawn = time.time()
        self.spawn_interval = 2.5

        self.brightness = 1.0

        # Start the controlled test cycle
        self.cycle_start = time.monotonic()

        # Add a few boxes when the simulation starts
        for i in range(3):
            self.spawn_object(
                start_x=WIDTH + 100 + (i * 180)
            )

    def spawn_object(self, start_x=None):

        width = random.randint(65, 105)
        height = random.randint(45, 75)

        if start_x is not None:
            x = start_x

        elif self.objects:

            # Maintain a safe gap between boxes
            rightmost = max(
                obj["x"] + obj["w"]
                for obj in self.objects
            )

            gap = random.randint(35, 55)

            x = max(
                WIDTH + width,
                rightmost + gap
            )

        else:
            x = WIDTH + width

        self.objects.append({
            "id": self.next_id,
            "x": float(x),
            "y": random.randint(245, 275),
            "w": width,
            "h": height
        })

        self.next_id += 1

    def update_belt_speed(self):

        # Check how much time has passed in the current cycle
        elapsed = (
            time.monotonic() - self.cycle_start
        )

        cycle_duration = RUN_DURATION + STOP_DURATION

        cycle_time = elapsed % cycle_duration

        # Run for 15 seconds and stop for 5 seconds
        if cycle_time < RUN_DURATION:

            self.belt_speed = BELT_SPEED

        else:

            self.belt_speed = 0.0

    def update_lighting(self, frame):

        # Slightly change the lighting like a CCTV camera
        self.brightness = 1.0 + 0.15 * np.sin(
            self.frame_count / 100
        )

        

        frame = cv2.convertScaleAbs(
            frame,
            alpha=self.brightness,
            beta=0
        )

        return frame

    def generate_frame(self):

        self.frame_count += 1

        self.update_belt_speed()

        frame = np.zeros(
            (HEIGHT, WIDTH, 3),
            dtype=np.uint8
        )

        frame[:] = (65, 65, 65)

        # Draw the conveyor belt
        cv2.rectangle(
            frame,
            (50, 170),
            (910, 410),
            (55, 55, 55),
            -1
        )

        # Move the belt lines only when the conveyor is running
        self.offset = (
            self.offset + self.belt_speed
        ) % 50

        for x in range(-50, WIDTH, 50):

            pos = int(x - self.offset)

            cv2.line(
                frame,
                (pos, 170),
                (pos + 100, 410),
                (90, 90, 90),
                2
            )

        # Draw conveyor boundaries
        cv2.line(
            frame,
            (50, 170),
            (910, 170),
            (150, 150, 150),
            4
        )

        cv2.line(
            frame,
            (50, 410),
            (910, 410),
            (150, 150, 150),
            4
        )

        # Add new boxes at irregular intervals
        if time.time() - self.last_spawn > self.spawn_interval:

            self.spawn_object()

            self.last_spawn = time.time()

            self.spawn_interval = random.uniform(
                2.0, 3.0
            )

        # Move and draw all boxes
        for obj in self.objects:

            # Boxes remain stationary when the belt stops
            obj["x"] -= self.belt_speed

            x = int(obj["x"])
            y = int(obj["y"])

            w = obj["w"]
            h = obj["h"]

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (40, 110, 180),
                -1
            )

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (20, 20, 20),
                2
            )

            cv2.putText(
                frame,
                f"BOX {obj['id']}",
                (x + 5, y + 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 255, 255),
                1
            )

        # Remove boxes that have left the screen
        self.objects = [
            obj for obj in self.objects
            if obj["x"] + obj["w"] > 0
        ]

        # Apply changing lighting
        frame = self.update_lighting(frame)

        # Add a little camera noise
        noise = np.random.normal(
            0,
            3,
            frame.shape
        ).astype(np.int16)

        frame = np.clip(
            frame.astype(np.int16) + noise,
            0,
            255
        ).astype(np.uint8)

        # Display camera information
        cv2.putText(
            frame,
            "FACTORY CCTV - CAMERA 01",
            (25, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )


        return frame


if __name__ == "__main__":

    simulator = ConveyorSimulator()

    while True:

        frame = simulator.generate_frame()

        cv2.imshow(
            "Guardex AI - Simulated Conveyor CCTV",
            frame
        )

        if cv2.waitKey(33) & 0xFF == ord("q"):
            break

    cv2.destroyAllWindows()
