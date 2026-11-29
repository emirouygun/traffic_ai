from utils.video_utils import VideoReader
from utils.visualization import Visualizer
from models.vehicle_detector import VehicleDetector
from tracking.vehicle_tracker import VehicleTracker
from counting.vehicle_counter import VehicleCounter
from counting.line_counter import LineCrossingCounter
from speed.speed_estimator import SpeedEstimator
import cv2


def main():
    video_path = "data/videos/traffic.mp4"
    model_path = "training/runs/detect/train-4/weights/best.pt"

    video = VideoReader(video_path)
    detector = VehicleDetector(model_path, confidence_threshold=0.4)
    visualizer = Visualizer()
    tracker = VehicleTracker()
    counter = VehicleCounter()
    line_counter = LineCrossingCounter(line_y=360)
    speed_estimator = SpeedEstimator(fps=video.get_fps(), pixel_per_meter=10)

    while True:
        frame = video.read()

        if frame is None:
            break

        detections = detector.detect(frame)
        tracked_detections = tracker.update(detections)
        speed_detections = speed_estimator.update(tracked_detections)
        counter.update(tracked_detections)
        crossing_events = line_counter.update(tracked_detections)
        for event in crossing_events:
            print(
                f"Vehicle crossed | "
                f"ID: {event['track_id']} | "
                f"Class: {event['class']} | "
                f"Direction: {event['direction']}"
            )

        frame = visualizer.draw_detections(frame, speed_detections)

        total_count = counter.get_total_count()
        class_counts = counter.get_class_counts()
        print(f"Total Vehicles: {total_count}")
        print(f"Vehicle Classes: {class_counts}")

        cv2.line(
            frame,
            (0, line_counter.line_y),
            (frame.shape[1], line_counter.line_y),
            (0, 255, 255),
            2
        )
        cv2.imshow("Traffic Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    print("\n--- LINE CROSSING REPORT ---")

    print("Total Crossings:", line_counter.get_total_counts())

    print("Direction Counts:", line_counter.get_direction_counts())

    print("Class Counts:", line_counter.get_class_counts())

    video.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
