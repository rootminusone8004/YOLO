import cv2
import numpy as np
from ..config import (
    MODEL_CFG,
    MODEL_WEIGHTS,
    MODEL_CLASSES,
    CONFIDENCE_THRESHOLD,
    NMS_THRESHOLD,
)


class YoloDetector:
    def __init__(self):
        self.net = cv2.dnn.readNet(MODEL_WEIGHTS, MODEL_CFG)
        self.classes = self._load_classes()
        self.output_layers = self.net.getUnconnectedOutLayersNames()

    def _load_classes(self):
        with open(MODEL_CLASSES, "r") as f:
            return [line.strip() for line in f.readlines()]

    def detect(self, frame):
        height, width = frame.shape[:2]

        blob = cv2.dnn.blobFromImage(
            frame, 1 / 255.0, (416, 416), swapRB=True, crop=False
        )
        self.net.setInput(blob)
        outputs = self.net.forward(self.output_layers)

        boxes, confidences, class_ids = [], [], []

        for output in outputs:
            for detection in output:
                scores = detection[5:]
                class_id = np.argmax(scores)
                confidence = scores[class_id]

                if confidence > CONFIDENCE_THRESHOLD:
                    cx, cy, w, h = detection[0:4]
                    cx, cy, w, h = (
                        int(cx * width),
                        int(cy * height),
                        int(w * width),
                        int(h * height),
                    )
                    x = int(cx - w / 2)
                    y = int(cy - h / 2)

                    boxes.append([x, y, w, h])
                    confidences.append(float(confidence))
                    class_ids.append(class_id)

        indexes = cv2.dnn.NMSBoxes(
            boxes, confidences, CONFIDENCE_THRESHOLD, NMS_THRESHOLD
        )

        detections = []
        if len(indexes) > 0:
            for i in indexes.flatten():
                detections.append(
                    {
                        "box": boxes[i],
                        "confidence": confidences[i],
                        "class_id": class_ids[i],
                        "label": self.classes[class_ids[i]],
                    }
                )

        return detections
