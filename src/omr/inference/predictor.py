from __future__ import annotations

from omr.symbols.types import Symbol, StaffRegion, BBox


class DummyPredictor:
    def predict(self, image, staves: list[StaffRegion]) -> list[Symbol]:
        symbols: list[Symbol] = []

        for idx, staff in enumerate(staves):
            bbox = staff.bbox
            center_y = bbox.center_y

            symbol_bbox = BBox(
                x1=bbox.x1 + 40,
                y1=max(0, center_y - 6),
                x2=bbox.x1 + 52,
                y2=center_y + 6,
            )

            symbols.append(
                Symbol(
                    kind="notehead",
                    x=symbol_bbox.center_x,
                    y=symbol_bbox.center_y,
                    confidence=0.90,
                    bbox=symbol_bbox,
                    staff_index=idx,
                )
            )

        return symbols