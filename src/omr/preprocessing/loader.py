from __future__ import annotations

from pathlib import Path
python -m pip install opencv-pythonimport cv2
import numpy as np


VALID_SUFFIXES = {
    ".png",
    ".jpg",
    ".jpeg",
    ".bmp",
    ".tif",
    ".tiff",
    ".webp",
}


def load_image(path: str | Path, color: bool = True) -> np.ndarray:
    """
    Carga una imagen desde disco y la devuelve como numpy array.

    Parámetros:
        path: ruta al archivo de imagen
        color: si True, carga en color BGR; si False, en escala de grises

    Devuelve:
        np.ndarray con la imagen cargada

    Lanza:
        FileNotFoundError: si la ruta no existe
        ValueError: si la extensión no parece de imagen o no se puede leer
    """
    image_path = Path(path)

    if not image_path.exists():
        raise FileNotFoundError(f"No existe el archivo: {image_path}")

    if not image_path.is_file():
        raise FileNotFoundError(f"La ruta no es un archivo válido: {image_path}")

    suffix = image_path.suffix.lower()
    if suffix not in VALID_SUFFIXES:
        raise ValueError(
            f"Formato no soportado: '{suffix}'. "
            f"Formatos permitidos: {', '.join(sorted(VALID_SUFFIXES))}"
        )

    flag = cv2.IMREAD_COLOR if color else cv2.IMREAD_GRAYSCALE
    image = cv2.imread(str(image_path), flag)

    if image is None:
        raise ValueError(f"No se pudo leer la imagen: {image_path}")

    return image


def load_image_rgb(path: str | Path) -> np.ndarray:
    """
    Carga una imagen y la convierte de BGR (OpenCV) a RGB.
    Útil si luego la vas a visualizar con matplotlib o procesar en modelos
    que esperen RGB.
    """
    image_bgr = load_image(path, color=True)
    image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    return image_rgb


def load_grayscale(path: str | Path) -> np.ndarray:
    """
    Carga una imagen directamente en escala de grises.
    """
    return load_image(path, color=False)