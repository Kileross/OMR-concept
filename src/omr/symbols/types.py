from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class BBox:
    x1: int
    y1: int
    x2: int
    y2: int

    @property
    def width(self) -> int:
        return max(0, self.x2 - self.x1)

    @property
    def height(self) -> int:
        return max(0, self.y2 - self.y1)

    @property
    def center_x(self) -> int:
        return self.x1 + self.width // 2

    @property
    def center_y(self) -> int:
        return self.y1 + self.height // 2


@dataclass(frozen=True)
class StaffRegion:
    bbox: BBox
    line_spacing: Optional[float] = None


@dataclass(frozen=True)
class Symbol:
    kind: str
    x: int
    y: int
    confidence: float
    bbox: Optional[BBox] = None
    staff_index: Optional[int] = None


@dataclass(frozen=True)
class ParsedNote:
    step: str
    octave: int
    duration: int
    staff_index: Optional[int] = None