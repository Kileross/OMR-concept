import numpy as np

from omr.preprocessing.binarize import to_grayscale, binarize_otsu, binarize_adaptive


def test_binarize_functions() -> None:
    image = np.zeros((100, 100, 3), dtype=np.uint8)
    gray = to_grayscale(image)
    otsu = binarize_otsu(gray)
    adaptive = binarize_adaptive(gray)

    assert gray.shape == (100, 100)
    assert otsu.shape == (100, 100)
    assert adaptive.shape == (100, 100)