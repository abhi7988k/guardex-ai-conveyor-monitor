
import math


class CentroidTracker:

    def __init__(self, max_distance=80, max_missed=8):

        self.next_id = 1
        self.tracks = {}

        self.max_distance = max_distance
        self.max_missed = max_missed

        self.total_count = 0
        self.counting_line = 480

    def update(self, detections):

        # Find the centre of each detected object
        centers = [
            detection["center"]
            for detection in detections
        ]

        matched_tracks = set()
        matched_detections = set()

        # Compare existing objects with new detections
        distances = []

        for track_id, track in self.tracks.items():

            old_x, old_y = track["center"]

            for index, center in enumerate(centers):

                new_x, new_y = center

                distance = math.sqrt(
                    (new_x - old_x) ** 2 +
                    (new_y - old_y) ** 2
                )

                if distance < self.max_distance:

                    distances.append(
                        (distance, track_id, index)
                    )

        # Match the closest available objects first
        distances.sort(key=lambda item: item[0])

        for distance, track_id, index in distances:

            if track_id in matched_tracks:
                continue

            if index in matched_detections:
                continue

            track = self.tracks[track_id]

            old_x = track["center"][0]
            new_x, new_y = centers[index]

            # Count an object when it crosses the line
            if (
                old_x > self.counting_line
                and new_x <= self.counting_line
                and not track["counted"]
            ):

                self.total_count += 1
                track["counted"] = True

            track["center"] = centers[index]
            track["bbox"] = detections[index]["bbox"]
            track["missed"] = 0

            matched_tracks.add(track_id)
            matched_detections.add(index)

        # Create new IDs for newly detected objects
        for index, detection in enumerate(detections):

            if index in matched_detections:
                continue

            track_id = self.next_id
            self.next_id += 1

            self.tracks[track_id] = {
                "center": detection["center"],
                "bbox": detection["bbox"],
                "missed": 0,
                "counted": False
            }

        # Keep track of objects that were temporarily missed
        for track_id in list(self.tracks.keys()):

            if track_id not in matched_tracks:

                # New tracks should not be marked missed immediately
                if track_id >= self.next_id - len([
                    i for i in range(len(detections))
                    if i not in matched_detections
                ]):
                    continue

                self.tracks[track_id]["missed"] += 1

            if (
                self.tracks[track_id]["missed"]
                > self.max_missed
            ):
                del self.tracks[track_id]

        # Return active tracked objects
        active_tracks = []

        for track_id, track in self.tracks.items():

            if track["missed"] == 0:

                active_tracks.append({
                    "id": track_id,
                    "center": track["center"],
                    "bbox": track["bbox"],
                    "counted": track["counted"]
                })

        return active_tracks
