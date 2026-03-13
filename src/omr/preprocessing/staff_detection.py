from __future__ import annotations

from omr.layout.system_detector import detect_system_regions
from omr.symbols.types import StaffRegion


def detect_staff_regions(image) -> list[StaffRegion]:
    return detect_system_regions(image)