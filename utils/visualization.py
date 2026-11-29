import cv2 

class Visualizer:

    def draw_detections(self, image, detections):
        for detection in detections:
            x1, y1, x2, y2 = map(int, detection["bounding_box"])
            class_name = detection["class"]
            confidence = detection["confidence"]

            cv2.rectangle(
                image, 
                (x1, y1),
                (x2, y2),
                (0, 255,0),
                2
            )

            # label = f"{class_name} : {confidence:.2f}"

            track_id = detection.get("track_id")
            speed_kmh = detection.get("speed_kmh")

            if track_id is not None:

                if speed_kmh is not None:
                    label = (
                        f"ID {track_id} | "
                        f"{class_name} | "
                        f"{speed_kmh:.1f} km/h"
                    )
                else:
                    label = f"ID {track_id} | {class_name} {confidence:.2f}"

            else:
                label = f"{class_name} {confidence:.2f}"

            cv2.putText(
                image,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        return image

    def image_reader(self, image_path):
        image = cv2.imread(image_path)
        return image