# OMR-concept

Proyecto de Optical Music Recognition para convertir partituras en formato digital editable.

## Objetivo

Detectar símbolos musicales en imágenes/PDF de partituras y exportarlos a MusicXML.

## Estado actual

Prototipo inicial en desarrollo.

## Estructura

- `src/omr/`: código principal
- `tests/`: pruebas
- `data/samples/`: imágenes de ejemplo
- `outputs/`: resultados y overlays
- `configs/`: configuraciones

## Instalación

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```
