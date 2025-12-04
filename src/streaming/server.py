from flask import Flask, Response, render_template
from picamera2 import Picamera2
import cv2

app = Flask(__name__, template_folder="templates")

# Initialize Pi Camera
picam2 = Picamera2()
picam2.start()

detector = None
drawer = None


def gen_frames():
    while True:
        frame = picam2.capture_array()

        # Convert 4-channel BGRA to 3-channel BGR if needed
        if frame.shape[2] == 4:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

        # Apply YOLO detection if detector exists
        if detector and drawer:
            detections = detector.detect(frame)
            frame = drawer.draw_detections(frame, detections)

        ret, buffer = cv2.imencode(".jpg", frame)
        if not ret:
            continue
        frame_bytes = buffer.tobytes()
        yield (
            b"--frame\r\n" b"Content-Type: image/jpeg\r\n\r\n" + frame_bytes + b"\r\n"
        )


@app.route("/")
def index():
    # Simple HTML page to display the video stream
    return render_template("index.html")


@app.route("/video")
def video():
    return Response(gen_frames(), mimetype="multipart/x-mixed-replace; boundary=frame")


def run(detector_obj=None, drawer_obj=None, host="0.0.0.0", port=5000):
    global detector, drawer
    detector = detector_obj
    drawer = drawer_obj
    app.run(host=host, port=port, threaded=True)
