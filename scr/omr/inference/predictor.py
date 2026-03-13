from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Symbol:
    kind: str
    x: int
    y: int
    confidence: float


class DummyPredictor:
    def predict(self, image, staves: list[tuple[int, int, int, int]]) -> list[Symbol]:
        symbols: list[Symbol] = []

        for idx, (_, y1, _, y2) in enumerate(staves):
            center_y = (y1 + y2) // 2
            symbols.append(Symbol(kind="notehead", x=100 + idx * 50, y=center_y, confidence=0.9))

        return symbols