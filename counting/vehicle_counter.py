class VehicleCounter:

    def __init__(self):

        self.counted_ids = set()
        self.class_counts = {}

    def update(self, tracked_detections):

        for detection in tracked_detections:

            tracked_id = detection["track_id"]
            class_name = detection["class"]

            if tracked_id not in self.counted_ids:
                self.counted_ids.add(tracked_id)

                if class_name not in self.class_counts:
                    self.class_counts[class_name] = 0
                self.class_counts[class_name] += 1

    def get_total_count(self):
        return len(self.counted_ids)

    def get_class_counts(self):
        return self.class_counts.copy()
        