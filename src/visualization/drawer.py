import cv2


class Drawer:
    @staticmethod
    def draw_detections(frame, detections):
        for det in detections:
            x, y, w, h = det["box"]
            label = det["label"]
            conf = det["confidence"]

            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            text = f"{label} {conf:.2f}"
            cv2.putText(
                frame, text, (x, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2
            )

        return frame
