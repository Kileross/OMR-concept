from __future__ import annotations

from pathlib import Path
import cv2
import numpy as np

from omr.symbols.types import BBox, StaffRegion


def save_image(path: Path, image: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(path), image)


def save_debug_overlay(
    image: np.ndarray,
    boxes: list[tuple[int, int, int, int]] | list[BBox] | list[StaffRegion],
    path: Path,
) -> None:
    overlay = image.copy()

    for item in boxes:
        if isinstance(item, StaffRegion):
            bbox = item.bbox
            x1, y1, x2, y2 = bbox.x1, bbox.y1, bbox.x2, bbox.y2
        elif isinstance(item, BBox):
            x1, y1, x2, y2 = item.x1, item.y1, item.x2, item.y2
        else:
            x1, y1, x2, y2 = item

        cv2.rectangle(overlay, (x1, y1), (x2, y2), (0, 255, 0), 2)

    save_image(path, overlay)