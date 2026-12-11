
import cv2

from simulator import ConveyorSimulator
from detector import ObjectDetector
from tracker import CentroidTracker
from object_speed import ObjectSpeedEstimator
from belt_speed import BeltSpeedEstimator


def main():

    simulator = ConveyorSimulator()
    detector = ObjectDetector()
    tracker = CentroidTracker()

    speed_estimator = ObjectSpeedEstimator()
    belt_estimator = BeltSpeedEstimator()

    while True:

        # Generate the conveyor video frame
        frame = simulator.generate_frame()

        # Estimate belt speed from video
        belt_speed = belt_estimator.update(frame)

        # Detect objects
        detections = detector.detect(frame)

        # Track detected objects
        tracked_objects = tracker.update(detections)

        # Calculate individual object speeds
        object_speeds = speed_estimator.update(
            tracked_objects
        )

        # Draw the counting line
        cv2.line(
            frame,
            (tracker.counting_line, 160),
            (tracker.counting_line, 420),
            (0, 0, 255),
            2
        )

        # Display each tracked object
        for obj in tracked_objects:

            x, y, w, h = obj["bbox"]
            cx, cy = obj["center"]

            track_id = obj["id"]
            speed = object_speeds[track_id]

            # Draw the object boundary
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            # Mark the centre of the object
            cv2.circle(
                frame,
                (cx, cy),
                4,
                (255, 0, 0),
                -1
            )

            # Draw a dark label background inside the box
            label_height = 42

            cv2.rectangle(
                frame,
                (x + 1, y + 1),
                (x + w - 1, min(y + label_height, y + h - 1)),
                (35, 35, 35),
                -1
            )

            # Display tracking ID
            cv2.putText(
                frame,
                f"ID: {track_id}",
                (x + 6, y + 17),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (0, 255, 255),
                1,
                cv2.LINE_AA
            )

            # Display individual object speed
            cv2.putText(
                frame,
                f"{speed:.1f} px/s",
                (x + 6, y + 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.4,
                (255, 255, 255),
                1,
                cv2.LINE_AA
            )

        # Display total objects passed
        cv2.putText(
            frame,
            f"Objects Passed: {tracker.total_count}",
            (650, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2,
            cv2.LINE_AA
        )

        # Display estimated belt speed
        cv2.putText(
            frame,
            f"Estimated Belt Speed: {belt_speed:.1f} px/s",
            (25, 475),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2,
            cv2.LINE_AA
        )

        # Check conveyor status
        status = (
            "STOPPED" if belt_speed < 8.0
            else "RUNNING"
        )

        # Display belt status
        cv2.putText(
            frame,
            f"Belt Status: {status}",
            (25, 510),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 255) if status == "STOPPED"
            else (0, 255, 0),
            2,
            cv2.LINE_AA
        )

        # Display the monitoring window
        cv2.imshow(
            "Guardex AI - Conveyor Monitoring",
            frame
        )

        # Press Q to close
        if cv2.waitKey(33) & 0xFF == ord("q"):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
