# YOLOv4-Tiny Raspberry Pi - TODO

## Core Functionality
- [x] Capture video from Pi Camera using Picamera2
- [x] Stream video via Flask (`/video`) and browser (`index.html`)
- [x] Integrate YOLOv4-Tiny detection
- [x] Convert BGRA → BGR before YOLO

## Project Structure
- [ ] Keep `/models` folder, include `.gitkeep`, ignore large weights
- [ ] Make `server.py` modular (camera, streaming, YOLO)

## Performance
- [ ] Resize frames before detection for faster FPS
- [ ] Optionally skip frames to improve speed

## Stability & Debug
- [ ] Handle exceptions in generator to prevent Flask 500 errors
- [ ] Log detection counts per frame
