from pathlib import Path
import numpy as np
import cv2
import pytest

from omr.preprocessing.loader import load_image


def test_load_image_ok(tmp_path: Path) -> None:
    image_path = tmp_path / "test.png"
    dummy = np.zeros((100, 100, 3), dtype=np.uint8)
    cv2.imwrite(str(image_path), dummy)

    image = load_image(image_path)

    assert isinstance(image, np.ndarray)
    assert image.shape == (100, 100, 3)


def test_load_image_missing_file() -> None:
    with pytest.raises(FileNotFoundError):
        load_image("no_existe.png")