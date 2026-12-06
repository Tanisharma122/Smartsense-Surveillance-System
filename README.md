# Smartsense — 3D Digital Twins & Real-Time YOLOv8 People Detection

**Built by Team Lakshya** for **smartSense Consulting Solutions Pvt. Ltd.**

A full-stack spatial intelligence platform combining **interactive Three.js 3D Digital Twins** (Office Floor & Lounge) with **real-time YOLOv8s person detection** powered by a **FastAPI** backend.

---

## Project Structure

```text
smartsense-platform/
├── frontend/
│   ├── index.html                  # Main Landing Page, Live YOLO Hero Feed, Upload Studio & Team Lakshya
│   ├── scenes/
│   │   ├── office-floor-3d.html    # Smartsense Multi-Row 3D Office Floor (360° Person Explorer, CCTV, Top-Down)
│   │   └── lounge-3d.html          # The Lounge 3D Walkthrough (Person Explorer, RC Car Explorer, PBR Lighting)
│   └── assets/
│       ├── images/                 # Raw workspace & Team Lakshya images
│       ├── output/                 # YOLOv8s-annotated images with bounding boxes
│       └── detections.js           # Pre-computed detection metadata for offline/instant rendering
└── backend/
    ├── server.py                   # FastAPI server (/api/health, /api/detect) + static frontend hosting
    ├── detector.py                 # Modular Ultralytics YOLOv8s person detection (class 0)
    ├── models/
    │   └── yolov8s.pt              # YOLOv8s model weights
    └── requirements.txt            # Python dependencies
```

---

## Key Features

### 1. Interactive 3D Digital Twins (`Three.js`)
- **Smartsense Office Floor 3D (`frontend/scenes/office-floor-3d.html`)**:
  - Multi-row workstation layout with a **3.4 m center aisle** and **1.8 m cross-aisles** between every row on both sides.
  - **360° Person Explorer**: Full 360° camera orbit + omnidirectional `W A S D` / `Arrow` movement (`Shift` to run, `C` to cycle Back / Over-Shoulder / Cinematic / First-Person views).
  - **Overview Modes**: `Free Look`, `Top-Down` architectural plan, `Cinematic` dolly, `Follow Colleague`, and 5 clean non-green `CCTV` camera feeds with live `PERSONS IN FRAME` counting.
- **The Lounge 3D (`frontend/scenes/lounge-3d.html`)**:
  - Photorealistic evening lounge with `PMREMGenerator` environment reflections, raised oak deck, sculpted Togo chairs, woven rattan egg chair, and curved squircle ring lights.
  - Dual explorers: **Person Explorer** and **RC Car Explorer**, plus `Top-Down`, `Cinematic`, and 4 `CCTV` feeds.

### 2. Real-Time YOLOv8s People Detection (`FastAPI` + `Ultralytics`)
- Detects people (`class 0`) with configurable confidence threshold (`0.15 – 0.80`), drawing bounding boxes, corner brackets, confidence scores, and per-frame person counts.
- **16 Workspace & Team Lakshya Frames** pre-analyzed (**67 total people detected**).
- **Live Upload Studio**: Drag and drop any image on the landing page to run real-time `POST /api/detect` inference.

---

## How to Run

### Option A: Full-Stack Mode (Frontend + Live YOLO Backend)
1. Install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
2. Start the FastAPI server:
   ```bash
   python server.py
   ```
3. Open **http://127.0.0.1:8000** in your browser.

### Option B: Standalone Offline Mode
Open `frontend/index.html` directly in any modern browser to explore the landing page, 3D Digital Twins, Team Lakshya showcase, and pre-computed YOLO gallery.

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Returns backend status, model name (`yolov8s`), and weights availability |
| `POST` | `/api/detect?conf=0.28` | Accepts `multipart/form-data` image `file`, returns `count`, `boxes`, `inference_ms`, and `annotated_data_url` |
