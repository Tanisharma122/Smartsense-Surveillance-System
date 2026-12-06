from pathlib import Path
from fastapi import FastAPI, File, UploadFile, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn

from detector import detect_people_bytes, MODEL_PATH

app = FastAPI(title="Smartsense AI Platform API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {
        "status": "online",
        "model": "yolov8s",
        "weights_found": MODEL_PATH.exists(),
    }


@app.post("/api/detect")
async def detect(file: UploadFile = File(...), conf: float = Query(0.28, ge=0.1, le=0.95)):
    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="Empty file")
    try:
        return detect_people_bytes(data, conf_thresh=conf)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
if FRONTEND_DIR.exists():
    app.mount("/", StaticFiles(directory=str(FRONTEND_DIR), html=True), name="frontend")


if __name__ == "__main__":
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=False)
