import os
import time
import base64
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
os.environ["YOLO_CONFIG_DIR"] = str(BASE_DIR / ".yolo_cfg")

import cv2
import numpy as np
from ultralytics import YOLO

MODEL_PATH = BASE_DIR / "models" / "yolov8s.pt"
_model = None


def get_model():
    global _model
    if _model is None:
        _model = YOLO(str(MODEL_PATH) if MODEL_PATH.exists() else "yolov8s.pt")
    return _model


def detect_people_bytes(image_bytes: bytes, conf_thresh: float = 0.28) -> dict:
    t0 = time.perf_counter()
    arr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError("Invalid image data")

    h, w = img.shape[:2]
    model = get_model()
    preds = model.predict(source=img, classes=[0], conf=conf_thresh, iou=0.45, verbose=False)[0]

    boxes = []
    annotated = img.copy()
    color = (197, 209, 79)

    for b in preds.boxes:
        x1, y1, x2, y2 = [int(v) for v in b.xyxy[0].tolist()]
        conf = float(b.conf[0])
        boxes.append({"x1": x1, "y1": y1, "x2": x2, "y2": y2, "conf": round(conf, 3), "label": "person"})

        cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)
        cl = max(8, min(18, (x2 - x1) // 5, (y2 - y1) // 5))
        for cx, cy, dx, dy in [(x1, y1, 1, 1), (x2, y1, -1, 1), (x1, y2, 1, -1), (x2, y2, -1, -1)]:
            cv2.line(annotated, (cx, cy), (cx + dx * cl, cy), (255, 255, 255), 3)
            cv2.line(annotated, (cx, cy), (cx, cy + dy * cl), (255, 255, 255), 3)

        label = f"person {conf:.2f}"
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.52, 1)
        ly = max(th + 8, y1)
        cv2.rectangle(annotated, (x1, ly - th - 8), (x1 + tw + 10, ly), color, -1)
        cv2.putText(annotated, label, (x1 + 5, ly - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (15, 20, 25), 2, cv2.LINE_AA)

    badge = f"SMARTSENSE YOLO  |  PERSONS: {len(boxes)}"
    (bw, bh), _ = cv2.getTextSize(badge, cv2.FONT_HERSHEY_SIMPLEX, 0.65, 2)
    cv2.rectangle(annotated, (14, 14), (14 + bw + 20, 14 + bh + 18), (15, 20, 27), -1)
    cv2.rectangle(annotated, (14, 14), (14 + bw + 20, 14 + bh + 18), color, 1)
    cv2.putText(annotated, badge, (24, 14 + bh + 9), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (238, 242, 246), 2, cv2.LINE_AA)

    ok, buf = cv2.imencode(".jpg", annotated, [int(cv2.IMWRITE_JPEG_QUALITY), 90])
    if not ok:
        raise RuntimeError("Failed to encode annotated image")

    b64 = base64.b64encode(buf.tobytes()).decode("ascii")
    ms = round((time.perf_counter() - t0) * 1000, 1)

    return {
        "width": w,
        "height": h,
        "count": len(boxes),
        "boxes": boxes,
        "inference_ms": ms,
        "annotated_data_url": f"data:image/jpeg;base64,{b64}",
    }
