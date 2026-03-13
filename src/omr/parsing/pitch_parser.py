from __future__ import annotations

from omr.symbols.types import Symbol, StaffRegion, ParsedNote


TREBLE_STEPS = [
    ("E", 4),  # línea inferior
    ("F", 4),
    ("G", 4),
    ("A", 4),
    ("B", 4),
    ("C", 5),
    ("D", 5),
    ("E", 5),
    ("F", 5),
]


def _estimate_pitch_for_treble(symbol_y: int, staff: StaffRegion) -> tuple[str, int]:
    top = staff.bbox.y1
    bottom = staff.bbox.y2
    height = max(1, bottom - top)

    # Aproximación: el alto del sistema cubre 8 pasos básicos
    relative = (symbol_y - top) / height
    relative = min(max(relative, 0.0), 1.0)

    index = round((1.0 - relative) * (len(TREBLE_STEPS) - 1))
    step, octave = TREBLE_STEPS[index]
    return step, octave


def parse_pitches(symbols: list[Symbol], staves: list[StaffRegion]) -> list[ParsedNote]:
    notes: list[ParsedNote] = []

    for symbol in symbols:
        if symbol.kind != "notehead":
            continue

        if symbol.staff_index is None or symbol.staff_index >= len(staves):
            step, octave = "C", 4
            staff_index = None
        else:
            staff = staves[symbol.staff_index]
            step, octave = _estimate_pitch_for_treble(symbol.y, staff)
            staff_index = symbol.staff_index

        notes.append(
            ParsedNote(
                step=step,
                octave=octave,
                duration=1,
                staff_index=staff_index,
            )
        )

    return notes