from __future__ import annotations

import cv2
import numpy as np


def to_grayscale(image: np.ndarray) -> np.ndarray:
    if image.ndim == 2:
        return image
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def binarize_otsu(gray: np.ndarray) -> np.ndarray:
    if gray.ndim != 2:
        raise ValueError("binarize_otsu espera una imagen en escala de grises")
    _, binary = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU,
    )
    return binary


def binarize_adaptive(gray: np.ndarray, block_size: int = 31, c: int = 15) -> np.ndarray:
    if gray.ndim != 2:
        raise ValueError("binarize_adaptive espera una imagen en escala de grises")

    if block_size % 2 == 0:
        block_size += 1
    if block_size < 3:
        block_size = 3

    binary = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        block_size,
        c,
    )
    return binary