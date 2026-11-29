class SpeedEstimator:

    def __init__(self, fps, pixel_per_meter, smoothing_window=5):

        self.fps = fps
        self.pixel_per_meter = pixel_per_meter
        self.smoothing_window = smoothing_window

        self.frame_count = 0

        self.previous_position = {}
        self.speed_history = {}

    def calculate_distance(self, center1, center2):

        dx = center2[0] - center1[0]
        dy = center2[1] - center1[1]

        return (dx ** 2 + dy ** 2) ** 0.5

    def update(self, tracked_detections):

        self.frame_count += 1
        speed_detections = []

        for detection in tracked_detections:
            track_id = detection["track_id"]

            x1, y1, x2, y2 = detection["bounding_box"]
            center = ((x1 + x2) / 2, (y1 + y2) / 2)
            speed_kmh = None
            previous_data = self.previous_position.get(track_id)

            if previous_data is not None:

                previous_center = previous_data["center"]
                previous_frame = previous_data["frame"]

                elapsed_frames = self.frame_count - previous_frame
                elapsed_time = elapsed_frames / self.fps

                pixel_distance = self.calculate_distance(previous_center, center)
                real_distance = pixel_distance / self.pixel_per_meter
                speed_mps = real_distance / elapsed_time
                speed_kmh = speed_mps * 3.6
                history = self.speed_history.setdefault(track_id, [])
                history.append(speed_kmh)

                if len(history) > self.smoothing_window:
                    history.pop(0)

                speed_kmh = sum(history) / len(history)

            self.previous_position[track_id] = {
                "center": center, 
                "frame": self.frame_count
            }
            speed_detection = detection.copy()
            speed_detection["speed_kmh"] = speed_kmh
            speed_detections.append(speed_detection)

        return speed_detections