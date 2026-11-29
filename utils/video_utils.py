import cv2 

class VideoReader:

    def __init__(self, video_path):
        self.video_path = video_path
        self.cap = cv2.VideoCapture(video_path)
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)

        if not self.cap.isOpened():
            raise ValueError(f"The video could not be played: {video_path}")

    def read(self):
        success, frame = self.cap.read()

        if not success:
            return None 

        return frame

    def release(self):
        self.cap.release()

    def get_fps(self):
        return self.fps
    

if __name__ == "__main__":

    video_path = "data/videos/traffic.mp4"
    video = VideoReader(video_path)

    while True:
        frame = video.read()
        if frame is None:
            break

        cv2.imshow("Traffic Video", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    video.release()
    cv2.destroyAllWindows()