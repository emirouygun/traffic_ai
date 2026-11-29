from pathlib import Path
import yaml

class DataSetAnalyzer:

    def __init__(self, dataset_path):
        self.dataset_path = Path(dataset_path)

        with open(self.dataset_path / "data.yaml", "r") as file:
            data = yaml.safe_load(file) 

        self.class_name = data["names"]
        
    def count_images(self, split):
        image_path = self.dataset_path / split / "images"

        return len(list(image_path.glob("*")))

    def count_labels(self, split):
        label_path = self.dataset_path / split / "labels"
        label_files = label_path.glob("*.txt")

        class_count = {
            0: 0,
            1: 0, 
            2: 0,
            3: 0,
            4: 0,
            5: 0,
            6: 0
        }

        for label_file in label_files:
            with open(label_file, "r") as file:
                lines = file.readlines()

            for line in lines:
                parts = line.split()
                class_id = int(parts[0])
                class_count[class_id] += 1

        return class_count