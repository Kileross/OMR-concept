from __future__ import annotations

from dataclasses import dataclass, asdict
from pathlib import Path
import json
import time
import numpy as np

from omr.preprocessing.binarize import to_grayscale, binarize_adaptive
from omr.preprocessing.deskew import correct_skew
from omr.preprocessing.staff_detection import detect_staff_regions
from omr.inference.predictor import DummyPredictor
from omr.parsing.pitch_parser import parse_pitches
from omr.musicxml.exporter import export_musicxml
from omr.preprocessing.image_ops import save_debug_overlay, save_image
from omr.validation.measure_validator import (
    validate_measure_durations,
    validate_pitch_range,
)


@dataclass
class PipelineMetrics:
    load_ms: float = 0.0
    preprocess_ms: float = 0.0
    detection_ms: float = 0.0
    inference_ms: float = 0.0
    parsing_ms: float = 0.0
    export_ms: float = 0.0
    validation_ms: float = 0.0
    num_staves: int = 0
    num_symbols: int = 0
    num_notes: int = 0


@dataclass
class PipelineResult:
    musicxml: str
    metrics: PipelineMetrics
    validation_errors: list[str]


def run_pipeline(image: np.ndarray, debug_dir: Path) -> PipelineResult:
    debug_dir.mkdir(parents=True, exist_ok=True)
    metrics = PipelineMetrics()

    t0 = time.perf_counter()
    gray = to_grayscale(image)
    binary = binarize_adaptive(gray)
    corrected = correct_skew(image)
    gray_corrected = to_grayscale(corrected)
    binary_corrected = binarize_adaptive(gray_corrected)
    metrics.preprocess_ms = (time.perf_counter() - t0) * 1000

    save_image(debug_dir / "gray.png", gray)
    save_image(debug_dir / "binary.png", binary)
    save_image(debug_dir / "deskew.png", corrected)
    save_image(debug_dir / "binary_corrected.png", binary_corrected)

    t1 = time.perf_counter()
    staves = detect_staff_regions(corrected)
    metrics.detection_ms = (time.perf_counter() - t1) * 1000
    metrics.num_staves = len(staves)

    save_debug_overlay(corrected, staves, debug_dir / "staff_overlay.png")

    t2 = time.perf_counter()
    predictor = DummyPredictor()
    symbols = predictor.predict(corrected, staves=staves)
    metrics.inference_ms = (time.perf_counter() - t2) * 1000
    metrics.num_symbols = len(symbols)

    t3 = time.perf_counter()
    notes = parse_pitches(symbols=symbols, staves=staves)
    metrics.parsing_ms = (time.perf_counter() - t3) * 1000
    metrics.num_notes = len(notes)

    t4 = time.perf_counter()
    validation_errors = []
    validation_errors.extend(validate_measure_durations(notes))
    validation_errors.extend(validate_pitch_range(notes))
    metrics.validation_ms = (time.perf_counter() - t4) * 1000

    t5 = time.perf_counter()
    musicxml = export_musicxml(notes)
    metrics.export_ms = (time.perf_counter() - t5) * 1000

    metrics_path = debug_dir / "metrics.json"
    metrics_path.write_text(
        json.dumps(
            {
                "metrics": asdict(metrics),
                "validation_errors": validation_errors,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print(f"Pentagramas detectados: {metrics.num_staves}")
    print(f"Símbolos detectados: {metrics.num_symbols}")
    print(f"Notas generadas: {metrics.num_notes}")
    if validation_errors:
        print("Errores de validación:")
        for err in validation_errors:
            print(f" - {err}")

    return PipelineResult(
        musicxml=musicxml,
        metrics=metrics,
        validation_errors=validation_errors,
    )