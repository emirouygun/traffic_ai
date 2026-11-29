class LineCrossingCounter:

    def __init__(self, line_y):

        self.line_y = line_y
        self.previous_positions = {}
        self.counted_ids = set()

        self.direction_counts = {
            "up": 0,
            "down": 0
        }

        self.class_counts = {}

    def update(self, tracked_detections):

        crossing_events = []

        for detection in tracked_detections:
            track_id = detection["track_id"]
            class_name = detection["class"]

            x1, y1, x2, y2 = detection["bounding_box"]

            center_x = (x1 + x2) / 2
            center_y = (y1 + y2) / 2

            previous_y = self.previous_positions.get(track_id)

            if previous_y is not None and track_id not in self.counted_ids:

                direction = None 

                if previous_y < self.line_y <= center_y:
                    direction = "down"

                elif previous_y > self.line_y >= center_y:
                    direction = "up"

                if direction is not None:
                    self.counted_ids.add(track_id)
                    self.direction_counts[direction] += 1
                    self.class_counts[class_name] = (self.class_counts.get(class_name, 0) + 1)
                    crossing_events.append({
                        "track_id": track_id,
                        "class": class_name,
                        "direction": direction
                    })

            self.previous_positions[track_id] = center_y

        return crossing_events

    def get_total_counts(self):
        return len(self.counted_ids)

    def get_direction_counts(self):
        return len(self.direction_counts.copy())

    def get_class_counts(self):
        return self.class_counts.copy()