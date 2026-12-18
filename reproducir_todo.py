#!/usr/bin/env python3
"""
Orquestador maestro de reproducibilidad — PROJ-IA-CORPUS-2026-2027
Ejecuta paso a paso toda la tubería de datos, matrices, base relacional SQLite FTS5,
plataforma interactiva HTML5, sincronización GitHub Pages y suite de verificación.

Requisitos:
  - Python 3.9+ (únicamente biblioteca estándar; cero dependencias externas).

Uso:
  python3 reproducir_todo.py                  # Ejecuta toda la tubería + verificación
  python3 reproducir_todo.py --verify-only    # Ejecuta únicamente la verificación

Autoría: Agustín Gómez Meléndez — CIOdD, Universidad de Costa Rica (2026).
Licencia del código: MIT (ver LICENSE-MIT.txt).
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "04_analysis" / "scripts"

PIPELINE = [
    ("Paso 1/9 · Extraer PISA, EF EPI, EAG y WEF", SCRIPTS / "extract_new4_datasets.py"),
    ("Paso 2/9 · Extraer PNUD AILA (IC Wilson) y OMPI GII", SCRIPTS / "extract_aila_gii_datasets.py"),
    ("Paso 3/9 · Actualizar catálogo, matrices 03_evidence y 71 indicadores", SCRIPTS / "update_corpus_matrices_new4.py"),
    ("Paso 4/9 · Compilar 52 indicadores CR/ALC, MICMAC 12 vars, glosario y APA 7", SCRIPTS / "build_cr_prospective_data.py"),
    ("Paso 5/9 · Generar bibliografía consolidada (BibTeX + APA 7)", SCRIPTS / "build_bibliography.py"),
    ("Paso 6/9 · Reconstruir base relacional SQLite + índice FTS5 (28 tablas)", SCRIPTS / "build_sqlite_db.py"),
    ("Paso 7/9 · Generar plataforma interactiva HTML5 (index.html)", SCRIPTS / "build_prospective_article_cr.py"),
    ("Paso 8/9 · Generar repositorio bibliográfico (repositorio_bibliografico.html + JSON)", SCRIPTS / "build_dashboard.py"),
    ("Paso 9/9 · Sincronizar raíz de publicación GitHub Pages y datos/", SCRIPTS / "sync_github_pages.py"),
]


def run_step(label, script_path):
    print(f"\n>>> {label}")
    print(f"    Script: {script_path.relative_to(ROOT)}")
    t0 = time.perf_counter()
    res = subprocess.run([sys.executable, str(script_path)], cwd=str(ROOT))
    dt = time.perf_counter() - t0
    if res.returncode != 0:
        sys.exit(f"\n[ERROR] Falló '{script_path.name}' con código {res.returncode} ({dt:.2f}s).")
    print(f"    Completado en {dt:.2f}s.")


def main():
    parser = argparse.ArgumentParser(description="Reproducir todos los resultados del proyecto paso a paso.")
    parser.add_argument("--verify-only", action="store_true", help="Ejecutar solo la verificación automatizada.")
    args = parser.parse_args()

    t_start = time.perf_counter()
    print("=" * 74)
    print("TUBERÍA DE REPRODUCIBILIDAD — COSTA RICA FRENTE A LA IA (2030–2040)")
    print(f"Python: {sys.version.split()[0]} · Directorio: {ROOT}")
    print("=" * 74)

    if not args.verify_only:
        for label, script_path in PIPELINE:
            run_step(label, script_path)

    run_step("Verificación automatizada de integridad y reproducibilidad", SCRIPTS / "verificar_reproducibilidad.py")
    total_s = time.perf_counter() - t_start
    print(f"\nTUBERÍA COMPLETADA EXITOSAMENTE EN {total_s:.2f} segundos.")


if __name__ == "__main__":
    main()
