from __future__ import annotations

from omr.symbols.types import ParsedNote


def validate_measure_durations(notes: list[ParsedNote], beats: int = 4) -> list[str]:
    total_duration = sum(note.duration for note in notes)
    errors: list[str] = []

    if total_duration == 0:
        errors.append("No hay notas en la salida.")
    elif total_duration > beats:
        errors.append(
            f"La duración total ({total_duration}) supera el compás esperado ({beats})."
        )

    return errors


def validate_pitch_range(notes: list[ParsedNote]) -> list[str]:
    errors: list[str] = []

    for idx, note in enumerate(notes):
        if note.octave < 0 or note.octave > 8:
            errors.append(f"Nota {idx}: octava fuera de rango ({note.octave}).")

    return errors