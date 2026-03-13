from __future__ import annotations

import argparse
from pathlib import Path

from omr.preprocessing.loader import load_image
from omr.preprocessing.image_ops import save_image
from omr.pipeline import run_pipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="OMR pipeline")
    parser.add_argument("--input", required=True, help="Path to input image")
    parser.add_argument("--output", required=True, help="Path to output MusicXML")
    parser.add_argument("--debug-dir", default="outputs/debug", help="Debug output directory")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    debug_dir = Path(args.debug_dir)

    image = load_image(input_path)
    result = run_pipeline(image=image, debug_dir=debug_dir)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(result.musicxml, encoding="utf-8")

    print(f"MusicXML guardado en: {output_path}")


if __name__ == "__main__":
    main()