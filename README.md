<div align="center">

# Smartsense — 3D Digital Twins & Real-Time YOLOv8 People Detection

**Built by Team Lakshya for smartSense Consulting Solutions Pvt. Ltd.**

[![Three.js](https://img.shields.io/badge/3D_Engine-Three.js_r128-000000?style=for-the-badge&logo=threedotjs)](https://threejs.org/)
[![YOLOv8](https://img.shields.io/badge/Vision-Ultralytics_YOLOv8s-4fd1c5?style=for-the-badge)](https://github.com/ultralytics/ultralytics)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)

An interactive full-stack spatial intelligence platform uniting **photorealistic Three.js 3D Digital Twins** of the Smartsense office floor and lounge with **real-time YOLOv8s person detection** and live multi-camera CCTV analytics.

</div>

---

## Evaluator's Guide (How to Open & Test Everything)

> **Our 3D Digital Twin models and Real-Time YOLOv8 Vision work right out of the box—no complex setup required.**

### Step 1: Open the Platform
- **Option 1 — Instant Standalone (Zero Setup)**: Double-click or open **`frontend/index.html`** in Chrome/Edge.
- **Option 2 — Full-Stack with Live YOLO Upload API**:
  ```bash
  cd backend
  pip install -r requirements.txt
  python server.py
  ```
  Then open **http://127.0.0.1:8000** in your browser.

### Step 2: Explore the Connected Pages
All three pages are interconnected via top navigation pills (`← Home`, `Office Floor 3D →`, `The Lounge 3D →`):
1. **Main Landing Page (`frontend/index.html`)**:
   - Click **Enter Smartsense** on the smooth intro overlay.
   - View the **Live YOLO Stream** carousel, **Built by Team Lakshya** showcase, and all **16 YOLO-annotated frames** (toggle `YOLO Annotated` / `Original Images`).
   - Upload any image in the **Real-Time YOLO Detection Studio** (when running `server.py`) to test live `yolov8s.pt` bounding-box inference.
2. **Smartsense Office Floor 3D (`frontend/scenes/office-floor-3d.html`)**:
   - Click **Enter Smartsense floor**.
   - Test **Person 360°** (`W A S D` / `Arrow` keys in all directions, `Shift` to run, mouse drag to orbit 360°, `C` to cycle camera angles).
   - Switch modes in the bottom-right dock: **Free Look**, **Top-Down**, **Cinematic**, **CCTV** (5 cameras with live `PERSONS IN FRAME` count), and **Follow Colleague**.
   - Click **`The Lounge 3D →`** at the top-left to jump directly to The Lounge, or **`← Home`** to return to the landing page.
3. **The Lounge 3D (`frontend/scenes/lounge-3d.html`)**:
   - Click **Enter the lounge**.
   - Test **Person Explorer** (walk onto the raised oak deck) and **Car Explorer** (smooth RC car chase cam), plus **Free Look**, **Top-Down**, **Cinematic**, and **CCTV**.

---

## Visual Showcase

### 1. Smooth Cinematic Entry & Landing Experience
![Cinematic Intro Overlay](docs/screenshots/intro.jpg)

### 2. Smartsense 3D Office Floor (Multi-Row Bays & 360° Person Explorer)
![Smartsense Office Floor 3D](docs/screenshots/office-floor-3d.jpg)
- **Multi-Row Layout**: 4 workstation bays on both left and right sides with a **3.4 m center walkway** and **1.8 m cross-aisles** between every row.
- **360° Person Explorer**: Full 360° camera orbit + omnidirectional `W A S D` / `Arrow` movement (`Shift` to run, `C` to cycle Back / Over-Shoulder / Cinematic / First-Person angles).
- **Overview Modes**: `Free Look`, `Top-Down` architectural plan, `Cinematic` dolly, `Follow Colleague`, and **5 clean CCTV camera feeds** with live `PERSONS IN FRAME` detection.

### 3. The Lounge 3D Walkthrough (Person Explorer & RC Car Explorer)
![The Lounge 3D](docs/screenshots/lounge-3d.jpg)
- **Photorealistic PBR Visuals**: `PMREMGenerator` environment reflections, `2048×2048` soft shadows, raised oak deck, sculpted Togo lounge chairs, woven rattan egg chair, and curved squircle ring lights.
- **Dual Explorers**: Switch seamlessly between **Person Explorer** and **RC Car Explorer**, plus `Free Look`, `Top-Down`, `Cinematic`, and `CCTV` modes.

### 4. Real-Time YOLOv8s People Detection
![YOLO People Detection](docs/screenshots/yolo-detection.jpg)
- Powered by **Ultralytics `yolov8s.pt`** (`class 0: person`), drawing teal bounding boxes, corner brackets, confidence scores, and live per-frame person counts.
- Includes **16 pre-analyzed workspace & team frames** (**67 total people detected**) plus a **drag-and-drop Live Upload Studio** on the landing page.

---

## Built by Team Lakshya

<div align="center">

![Team Lakshya YOLO Detection](frontend/assets/output/detected_team_lakshya.jpg)

*Team Lakshya detected in real time with YOLOv8s (`8` people detected in frame).*

</div>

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
├── backend/
│   ├── server.py                   # FastAPI server (/api/health, /api/detect) + static frontend hosting
│   ├── detector.py                 # Modular Ultralytics YOLOv8s person detection (class 0)
│   ├── models/
│   │   └── yolov8s.pt              # YOLOv8s weights
│   └── requirements.txt            # Python dependencies
├── docs/
│   └── screenshots/                # Project showcase screenshots
└── README.md
```

---

## Quick Start

### Option A: Full-Stack Mode (Frontend + Live YOLO Backend)
1. Install Python dependencies:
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
Open `frontend/index.html` directly in any modern browser to explore the landing page, both 3D Digital Twins, the Team Lakshya showcase, and the 16-frame YOLO gallery.

---

## Controls Reference

| Key / Action | Effect |
| :--- | :--- |
| `W A S D` / `Arrow Keys` | Walk / move in all 360° directions |
| `Shift` | Sprint / move faster |
| `Mouse Drag` | Orbit camera 360° (Person Explorer) or look around (Free Look) |
| `C` | Cycle camera angle (Back view, Over shoulder, Cinematic follow, First person) |
| `H` | Toggle UI visibility |
| `Scroll Wheel` | Smooth FOV zoom |

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Returns backend status, active model (`yolov8s`), and weights availability |
| `POST` | `/api/detect?conf=0.28` | Accepts `multipart/form-data` image `file`; returns `count`, `boxes`, `inference_ms`, and `annotated_data_url` |
