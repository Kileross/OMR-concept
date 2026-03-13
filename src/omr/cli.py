from __future__ import annotations

import argparse
from pathlib import Path
import sys

from omr.preprocessing.loader import load_image
from omr.pipeline import run_pipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="OMR pipeline")
    parser.add_argument(
        "--input",
        required=True,
        help="Ruta de la imagen de entrada",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Ruta del archivo MusicXML de salida",
    )
    parser.add_argument(
        "--debug-dir",
        default="outputs/debug",
        help="Directorio para imágenes de depuración",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    debug_dir = Path(args.debug_dir)

    try:
        image = load_image(input_path)
        result = run_pipeline(image=image, debug_dir=debug_dir)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(result.musicxml, encoding="utf-8")

        print(f"[OK] Imagen cargada: {input_path}")
        print(f"[OK] MusicXML guardado en: {output_path}")
        print(f"[OK] Archivos de depuración en: {debug_dir}")

    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()