from flask import Flask, Response, render_template
from picamera2 import Picamera2
import cv2
import threading
import time

app = Flask(__name__, template_folder="templates")

# Initialize Pi Camera
picam2 = Picamera2()
picam2.start()

latest_frame = None
processed_frame = None
frame_lock = threading.Lock()

detector = None
drawer = None
stop_thread = False


def capture_frames():
    """Continuously capture frames from Pi Camera."""
    global latest_frame
    while not stop_thread:
        frame = picam2.capture_array()
        # Convert BGRA to BGR if needed
        if frame.shape[2] == 4:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
        with frame_lock:
            latest_frame = frame
        time.sleep(0.01)


def detect_frames():
    """Continuously run YOLO detection on the latest frame."""
    global processed_frame
    while not stop_thread:
        with frame_lock:
            frame = latest_frame.copy() if latest_frame is not None else None
        if frame is not None and detector and drawer:
            detections = detector.detect(frame)
            frame = drawer.draw_detections(frame, detections)
        if frame is not None:
            with frame_lock:
                processed_frame = frame
        time.sleep(0.01)


def gen_frames():
    """Flask generator to stream processed frames."""
    while True:
        with frame_lock:
            frame = processed_frame.copy() if processed_frame is not None else None
        if frame is None:
            time.sleep(0.01)
            continue
        ret, buffer = cv2.imencode(".jpg", frame)
        if not ret:
            continue
        frame_bytes = buffer.tobytes()
        yield (
            b"--frame\r\n" b"Content-Type: image/jpeg\r\n\r\n" + frame_bytes + b"\r\n"
        )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video")
def video():
    return Response(gen_frames(), mimetype="multipart/x-mixed-replace; boundary=frame")


def run(detector_obj=None, drawer_obj=None, host="0.0.0.0", port=5000):
    """Start the camera threads and Flask server."""
    global detector, drawer, stop_thread
    detector = detector_obj
    drawer = drawer_obj

    # Start capture and detection threads
    t1 = threading.Thread(target=capture_frames, daemon=True)
    t2 = threading.Thread(target=detect_frames, daemon=True)
    t1.start()
    t2.start()

    try:
        app.run(host=host, port=port, threaded=True)
    finally:
        stop_thread = True
        t1.join()
        t2.join()
