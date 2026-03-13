from __future__ import annotations

from fastapi import FastAPI, UploadFile, File
import tempfile
from pathlib import Path

from omr.preprocessing.loader import load_image
from omr.pipeline import run_pipeline

app = FastAPI(title="OMR API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/process")
async def process_score(file: UploadFile = File(...)) -> dict[str, str]:
    suffix = Path(file.filename).suffix or ".png"

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await file.read())
        temp_path = Path(tmp.name)

    image = load_image(temp_path)
    result = run_pipeline(image=image, debug_dir=Path("outputs/debug"))

    return {"musicxml": result.musicxml}