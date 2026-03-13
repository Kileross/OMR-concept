from __future__ import annotations

from pathlib import Path
import cv2
import numpy as np


def save_image(path: Path, image: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(path), image)


def save_debug_overlay(image: np.ndarray, boxes: list[tuple[int, int, int, int]], path: Path) -> None:
    overlay = image.copy()
    for x1, y1, x2, y2 in boxes:
        cv2.rectangle(overlay, (x1, y1), (x2, y2), (0, 255, 0), 2)
    save_image(path, overlay)