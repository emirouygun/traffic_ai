from ultralytics import YOLO

def train_model():
    model = YOLO("yolov8n.pt")

    model.train(
        data = "../data/datasets/archive/data.yaml",
        epochs = 3,
        imgsz = 640,
        batch = 8
    )


if __name__ == "__main__":
    train_model()