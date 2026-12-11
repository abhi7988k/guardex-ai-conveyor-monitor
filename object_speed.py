
import time
import math


class ObjectSpeedEstimator:

    def __init__(self, smoothing=0.3):

        self.previous_positions = {}
        self.smoothing = smoothing

    def update(self, tracked_objects):

        current_time = time.perf_counter()

        object_speeds = {}

        # Calculate the speed of every tracked object
        for obj in tracked_objects:

            track_id = obj["id"]
            cx, cy = obj["center"]

            if track_id in self.previous_positions:

                previous = self.previous_positions[track_id]

                old_x, old_y = previous["center"]
                old_time = previous["time"]

                elapsed_time = current_time - old_time

                if elapsed_time > 0:

                    distance = math.sqrt(
                        (cx - old_x) ** 2 +
                        (cy - old_y) ** 2
                    )

                    current_speed = distance / elapsed_time

                    # Smooth sudden changes in speed
                    speed = (
                        self.smoothing * current_speed
                        + (1 - self.smoothing) * previous["speed"]
                    )

                else:
                    speed = previous["speed"]

            else:
                speed = 0.0

            # Save the latest position and speed
            self.previous_positions[track_id] = {
                "center": (cx, cy),
                "time": current_time,
                "speed": speed
            }

            object_speeds[track_id] = speed

        # Remove objects that are no longer being tracked
        active_ids = {
            obj["id"] for obj in tracked_objects
        }

        for track_id in list(self.previous_positions.keys()):

            if track_id not in active_ids:
                del self.previous_positions[track_id]

        return object_speeds
