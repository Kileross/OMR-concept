from pathlib import Path

import cv2
import numpy as np

from omr.preprocessing.loader import load_image
from omr.pipeline import run_pipeline


def test_pipeline_smoke(tmp_path: Path) -> None:
    image_path = tmp_path / "sample.png"

    dummy = np.full((400, 800, 3), 255, dtype=np.uint8)

    # Dibujar unas líneas horizontales que recuerden a un pentagrama simple
    for y in [80, 90, 100, 110, 120]:
        cv2.line(dummy, (50, y), (750, y), (0, 0, 0), 2)

    cv2.imwrite(str(image_path), dummy)

    image = load_image(image_path)
    result = run_pipeline(image=image, debug_dir=tmp_path / "debug")

    assert "<score-partwise" in result.musicxml
    assert (tmp_path / "debug" / "staff_overlay.png").exists()
    assert (tmp_path / "debug" / "metrics.json").exists()