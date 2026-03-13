from __future__ import annotations

import cv2
import numpy as np

from omr.preprocessing.binarize import to_grayscale, binarize_adaptive
from omr.symbols.types import BBox, StaffRegion


def _merge_nearby_boxes(
    boxes: list[BBox],
    vertical_gap: int = 12,
) -> list[BBox]:
    if not boxes:
        return []

    boxes = sorted(boxes, key=lambda b: b.y1)
    merged: list[BBox] = [boxes[0]]

    for box in boxes[1:]:
        last = merged[-1]
        gap = box.y1 - last.y2

        horizontally_overlap = not (box.x2 < last.x1 or box.x1 > last.x2)

        if gap <= vertical_gap and horizontally_overlap:
            merged[-1] = BBox(
                x1=min(last.x1, box.x1),
                y1=min(last.y1, box.y1),
                x2=max(last.x2, box.x2),
                y2=max(last.y2, box.y2),
            )
        else:
            merged.append(box)

    return merged


def detect_system_regions(image: np.ndarray) -> list[StaffRegion]:
    gray = to_grayscale(image)
    binary = binarize_adaptive(gray)

    horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (60, 1))
    detected_lines = cv2.morphologyEx(binary, cv2.MORPH_OPEN, horizontal_kernel, iterations=1)

    contours, _ = cv2.findContours(
        detected_lines,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE,
    )

    raw_boxes: list[BBox] = []
    min_width = int(image.shape[1] * 0.35)

    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        if w >= min_width:
            raw_boxes.append(BBox(x1=x, y1=y, x2=x + w, y2=y + h))

    merged_boxes = _merge_nearby_boxes(raw_boxes, vertical_gap=18)

    staff_regions: list[StaffRegion] = []
    for box in merged_boxes:
        expanded = BBox(
            x1=max(0, box.x1 - 10),
            y1=max(0, box.y1 - 20),
            x2=min(image.shape[1], box.x2 + 10),
            y2=min(image.shape[0], box.y2 + 20),
        )
        staff_regions.append(StaffRegion(bbox=expanded, line_spacing=None))

    return staff_regions