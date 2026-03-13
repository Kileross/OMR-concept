from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import numpy as np

from omr.preprocessing.deskew import correct_skew
from omr.preprocessing.staff_detection import detect_staff_regions
from omr.inference.predictor import DummyPredictor
from omr.parsing.pitch_parser import parse_pitches
from omr.musicxml.exporter import export_musicxml
from omr.preprocessing.image_ops import save_debug_overlay


@dataclass
class PipelineResult:
    musicxml: str


def run_pipeline(image: np.ndarray, debug_dir: Path) -> PipelineResult:
    debug_dir.mkdir(parents=True, exist_ok=True)

    corrected = correct_skew(image)
    staves = detect_staff_regions(corrected)

    predictor = DummyPredictor()
    symbols = predictor.predict(corrected, staves=staves)

    notes = parse_pitches(symbols=symbols, staves=staves)
    musicxml = export_musicxml(notes)

    save_debug_overlay(corrected, staves, debug_dir / "staff_overlay.png")

    return PipelineResult(musicxml=musicxml)