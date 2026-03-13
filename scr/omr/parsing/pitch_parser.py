from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParsedNote:
    step: str
    octave: int
    duration: int


def parse_pitches(symbols, staves) -> list[ParsedNote]:
    notes: list[ParsedNote] = []

    for symbol in symbols:
        if symbol.kind == "notehead":
            notes.append(ParsedNote(step="C", octave=4, duration=1))

    return notes