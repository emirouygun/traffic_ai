from ultralytics import YOLO
from utils.visualization import Visualizer
import cv2

class VehicleDetector:

    def __init__(self, model_path, confidence_threshold = 0.4):
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold

    def detect(self, image):
        results = self.model(image)
        detections = []
        for result in results:
            for box in result.boxes:
                class_id = int(box.cls)
                class_name = result.names[class_id]
                confidence = float(box.conf)
                if confidence < self.confidence_threshold:
                    continue
                bounding_box = box.xyxy.tolist()[0]
                detection = {
                    "class": class_name,
                    "confidence": confidence,
                    "bounding_box": bounding_box
                }
                detections.append(detection)

        return detections
        
if __name__ == "__main__":
    model_path = "training/runs/detect/train-4/weights/best.pt"
    detector = VehicleDetector(model_path, confidence_threshold=0.4)
    results = detector.detect("data/images/araba.jpg")

    visualizer = Visualizer()
    image = visualizer.image_reader("data/images/araba.jpg")
    image = visualizer.draw_detections(image, results)

    cv2.imshow("Vehicle Detection", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    for detection in results:
        print(detection)