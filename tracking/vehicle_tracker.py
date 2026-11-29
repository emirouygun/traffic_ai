import math

class VehicleTracker:

    def __init__(self, max_distance=50, max_disappeared=5):

        self.next_id = 1
        self.max_distance = max_distance
        self.max_disappeared = max_disappeared

        self.tracked_objects = {}

    def calculate_center(self, bounding_box):

        x1, y1, x2, y2 = bounding_box

        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2

        return (center_x, center_y)

    def calculate_distance(self, center1, center2):

        return math.hypot(
            center1[0] - center2[0],
            center1[1] - center2[1]
        )

    def update(self, detections):

        tracked_detections = []

        current_centers = []

        for detection in detections:

            center = self.calculate_center(
                detection["bounding_box"]
            )

            current_centers.append(center)

        # 1. Olası eşleşmeleri bul
        candidates = []

        for detection_index, detection in enumerate(detections):

            for track_id, track in self.tracked_objects.items():

                if detection["class"] != track["class"]:
                    continue

                distance = self.calculate_distance(
                    current_centers[detection_index],
                    track["center"]
                )

                if distance <= self.max_distance:

                    candidates.append(
                        (distance, detection_index, track_id)
                    )

        # 2. En yakın eşleşmeleri sırayla seç
        candidates.sort(key=lambda item: item[0])

        matched_detections = set()
        matched_tracks = set()

        updated_objects = {}

        for distance, detection_index, track_id in candidates:

            if detection_index in matched_detections:
                continue

            if track_id in matched_tracks:
                continue

            matched_detections.add(detection_index)
            matched_tracks.add(track_id)

            updated_objects[track_id] = {
                "center": current_centers[detection_index],
                "class": detections[detection_index]["class"],
                "disappeared": 0
            }

        # 3. Eşleşmeyen yeni araçlara ID ver
        detection_ids = {}

        for detection_index in range(len(detections)):

            if detection_index in matched_detections:

                for distance, candidate_index, track_id in candidates:

                    if candidate_index == detection_index:
                        detection_ids[detection_index] = track_id
                        break

            else:

                track_id = self.next_id
                self.next_id += 1

                detection_ids[detection_index] = track_id

                updated_objects[track_id] = {
                    "center": current_centers[detection_index],
                    "class": detections[detection_index]["class"],
                    "disappeared": 0
                }

        # 4. Kaybolan araçların takibini sürdür
        for track_id, track in self.tracked_objects.items():

            if track_id in matched_tracks:
                continue

            track["disappeared"] += 1

            if track["disappeared"] <= self.max_disappeared:
                updated_objects[track_id] = track

        # 5. Detection sonuçlarına ID ekle
        for detection_index, detection in enumerate(detections):

            tracked_detection = detection.copy()

            tracked_detection["track_id"] = detection_ids[detection_index]

            tracked_detections.append(tracked_detection)

        self.tracked_objects = updated_objects

        return tracked_detections
