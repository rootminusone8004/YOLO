# YOLO Project

This project provides a headless Raspberry Pi 4 object-detection system using:
- **OpenCV** + **YOLOv4-Tiny** for detection
- **Picamera2** for camera capture
- **Flask MJPEG streaming server** for live annotated video
- A clean modular architecture for easy extension (different cameras, detectors, or visualization)

The system can operate in two modes:

1. **Headless CLI detection** – prints detected objects to terminal
2. **Web streaming mode** – real-time processed video served via a Flask MJPEG stream

## 🚀 Features

- **YOLOv4-Tiny detection** with OpenCV DNN
- **Picamera2 capture pipeline** with multithreading
- **Live annotated video stream** at /video (MJPEG)
- **Clean modular structure** (camera/detection/visualization/streaming)
- **Config-driven** (paths, thresholds, parameters)
- **Fully headless operation**, ideal for Raspberry Pi 4 deployments

## 📁 Project Structure
```
project/
|-- .gitignore
|-- CHANGELOG.md
|-- LICENSE.txt
|-- README.md
|-- main.py
|-- models
|   |-- .gitkeep
|   |-- coco.names
|   |-- yolov4-tiny.cfg
|   `-- yolov4-tiny.weights
`-- src
    |-- camera
    |   |-- __init__.py
    |   |-- camera_base.py
    |   `-- opencv_camera.py
    |-- config.py
    |-- core
    |   |-- __init__.py
    |   `-- app.py
    |-- detection
    |   |-- __init__.py
    |   |-- utils.py
    |   `-- yolo_detector.py
    |-- streaming
    |   |-- server.py
    |   `-- templates
    |       `-- index.html
    `-- visualization
        |-- __init__.py
        `-- drawer.py
```

## 🛠️ Requirements
### Hardware
- Raspberry Pi 4
- Camera:
  - Pi Camera (Picamera2)
  - or USB camera (OpenCV)
- MicroSD card (16GB+)

### Software
- Python 3.9+
- opencv-python
- flask
- numpy
- picamera2

#### Install dependencies:
``` bash
$ sudo apt update
$ sudo apt install python3-pip libatlas-base-dev -y
$ pip3 install opencv-python flask numpy picamera2
```

## Detection Output Example
<p align="center">
  <img src="assets/book1.png" alt="Object Detection"/>
  <br><i>Books Detection</i>
</p>

<p align="center"><img src="assets/cat1.png" alt="Object Detection"/></p>
<p align="center"><img src="assets/cat2.png" alt="Object Detection"/></p>
<p align="center">
  <img src="assets/cat3.png" alt="Object Detection"/>
  <br><i>Cat Detection</i>
</p>

## ⚙️ Configuration

All model and detection parameters are defined in:

`src/config.py`
``` python
MODEL_CFG = "models/yolov4-tiny.cfg"
MODEL_WEIGHTS = "models/yolov4-tiny.weights"
MODEL_CLASSES = "models/coco.names"

CONFIDENCE_THRESHOLD = 0.5
NMS_THRESHOLD = 0.4
CAMERA_INDEX = 0
FRAME_SIZE = (416, 416)
```

## ▶️ Running the Application

### 1. Streaming Mode (default in main.py)

Starts the Flask web server and streams annotated video.
``` bash
python3 main.py
```
> **Note**: Run this in the **Raspberry PI**

Open in browser:
``` bash
http://<raspberrypi-ip>:5000/
```

#### Video stream endpoint:
``` bash
http://<raspberrypi-ip>:5000/video
```

## 🧩 Architecture Overview
#### Camera Layer (`src/camera/`)
- `OpenCVCamera`: USB cameras via `cv2.VideoCapture`
- (Streaming server uses Picamera2 independently)

#### Detection Layer (src/detection/)
- `YoloDetector`: Loads YOLOv4-Tiny (cfg/weights)
- Generates:
``` python
{"box": [x,y,w,h], "confidence": float, "class_id": int, "label": str}
```

#### Visualization (`src/visualization/`)
- `Drawer`: Draws bounding boxes + labels on frames

#### Streaming (`src/streaming/`)
- Multithreaded:
  - Capture thread (Picamera2)
  - Detection thread (YOLO + Drawer)
- MJPEG stream with Flask

## 🌐 Streaming Internals

The server spawns:

| Thread | Purpose |
|--|--|
| `capture_frames()` | Grabs raw frames from Picamera2 |
| `detect_frames()` | Runs YOLO + draws boxes |
| Flask `/video`| Streams processed JPEG frames as MJPEG |

## 🧪 Testing Your Setup
Check YOLO loads correctly:
``` bash
python3 - << 'EOF'
from src.detection.yolo_detector import YoloDetector
det = YoloDetector()
print("Loaded", len(det.classes), "classes")
EOF
```

Test USB camera:
``` bash
python3 - << 'EOF'
import cv2
cap = cv2.VideoCapture(0)
ret, f = cap.read()
print("Camera OK:", ret)
cap.release()
EOF
```

Test Picamera2:
``` bash
python3 - << 'EOF'
from picamera2 import Picamera2
p = Picamera2()
p.start()
f = p.capture_array()
print("Picam2 OK:", f.shape)
EOF
```

## 📌 TODO / Improvements
- Add optional GPIO triggers
- Add systemd service file for auto-start
- Support YOLOv8 / ONNX models
- Add REST API for detection results
- Add recording (save to MP4)

## ⚖️  License

This project is licensed under **MIT license**. See the [LICENSE](LICENSE.txt) file for details.
