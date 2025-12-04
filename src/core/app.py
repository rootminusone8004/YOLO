from ..camera.opencv_camera import OpenCVCamera
from ..detection.yolo_detector import YoloDetector
from ..visualization.drawer import Drawer
from ..streaming.server import run as run_server


class Application:
    def __init__(self, use_stream=False):
        self.camera = OpenCVCamera()
        self.detector = YoloDetector()
        self.drawer = Drawer()
        self.use_stream = use_stream

    def run(self):
        if self.use_stream:
            # Launch streaming server with detector & drawer
            run_server(self.detector, self.drawer)
            return

        # Otherwise, normal headless detection printing
        while True:
            ret, frame = self.camera.read()
            if not ret:
                break
            detections = self.detector.detect(frame)
            for det in detections:
                print(f"{det['label']} {det['confidence']:.2f}")
