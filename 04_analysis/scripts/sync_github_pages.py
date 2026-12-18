#!/usr/bin/env python3
"""
Sincroniza las salidas compiladas (HTML5, JSON, bitácora y tablas de descarga rápida)
hacia la raíz de publicación de GitHub Pages:
  - Si se ejecuta dentro del repositorio clonado (donde existe `.nojekyll` en la raíz),
    sincroniza hacia la propia raíz del repositorio y su carpeta `datos/`.
  - Si se ejecuta desde el directorio maestro de trabajo (donde existe `08_github_pages/`),
    sincroniza hacia `08_github_pages/` y `08_github_pages/datos/`.

Uso:
  python3 04_analysis/scripts/sync_github_pages.py

Autoría: Agustín Gómez Meléndez — CIOdD, Universidad de Costa Rica (2026).
"""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def detect_web_root():
    if (ROOT / ".nojekyll").is_file():
        return ROOT
    gh = ROOT / "08_github_pages"
    if gh.is_dir():
        return gh
    return ROOT


def copy_if_diff(src: Path, dst: Path):
    if not src.is_file():
        raise FileNotFoundError(f"Archivo fuente faltante: {src}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.resolve() == dst.resolve():
        return False
    shutil.copy2(src, dst)
    return True


def main():
    web_root = detect_web_root()
    tablero = ROOT / "06_documentos" / "tablero_interactivo_ia"
    an_dir = ROOT / "04_analysis"

    web_files = [
        (tablero / "index.html", web_root / "index.html"),
        (tablero / "prospectiva_cr_2030_2040.html", web_root / "prospectiva_cr_2030_2040.html"),
        (tablero / "repositorio_bibliografico.html", web_root / "repositorio_bibliografico.html"),
        (tablero / "data_bundle.json", web_root / "data_bundle.json"),
        (ROOT / "05_ia_registro" / "bitacora_uso_ia.md", web_root / "bitacora_uso_ia.md"),
    ]

    datos_dir = web_root / "datos"
    data_files = [
        (an_dir / "datos_encuestas_e_indicadores_ia.csv", datos_dir / "datos_encuestas_e_indicadores_ia.csv"),
        (an_dir / "datos_nacionales_cr_inec_micitt_prosic.csv", datos_dir / "datos_nacionales_cr_inec_micitt_prosic.csv"),
        (an_dir / "prospectiva_cr_escenarios_2030_2040.json", datos_dir / "prospectiva_cr_escenarios_2030_2040.json"),
        (an_dir / "prospectiva_cr_matriz_estructural_micmac.csv", datos_dir / "prospectiva_cr_matriz_estructural_micmac.csv"),
    ]

    copied = 0
    for src, dst in web_files + data_files:
        if copy_if_diff(src, dst):
            copied += 1

    print(f"OK Sincronización GitHub Pages -> {web_root} ({copied} archivos actualizados)")


if __name__ == "__main__":
    main()
