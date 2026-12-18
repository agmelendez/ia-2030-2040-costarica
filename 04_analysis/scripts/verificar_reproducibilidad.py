#!/usr/bin/env python3
"""
Suite automatizada de verificación de reproducibilidad e integridad científica.
Verifica que todos los insumos, matrices, CSV/JSON procesados, base SQLite FTS5,
componentes bibliográficos y artefactos HTML5 coincidan con los estándares del proyecto.

Uso:
  python3 04_analysis/scripts/verificar_reproducibilidad.py

Autoría: Agustín Gómez Meléndez — CIOdD, Universidad de Costa Rica (2026).
"""

import csv
import hashlib
import json
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
ERRORS = []
CHECKS = 0


def check(cond, ok_msg, err_msg):
    global CHECKS
    CHECKS += 1
    if cond:
        print(f"  [PASS] {ok_msg}")
    else:
        print(f"  [FAIL] {err_msg}")
        ERRORS.append(err_msg)


def count_csv_rows(rel_path):
    p = ROOT / rel_path
    if not p.is_file():
        return -1
    with p.open(encoding="utf-8-sig") as f:
        return sum(1 for _ in csv.DictReader(f))


def sha256_file(path: Path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    print("=" * 74)
    print("VERIFICACIÓN DE REPRODUCIBILIDAD — PROJ-IA-CORPUS-2026-2027")
    print(f"Raíz del proyecto: {ROOT}")
    print("=" * 74)

    # 1. Ausencia de rutas locales absolutas en scripts y documentación principal
    print("\n1. Portabilidad de scripts y documentación:")
    bad_refs = []
    self_path = Path(__file__).resolve()
    abs_path_re = re.compile(r"(/U" + r"sers/|C:\\U" + r"sers\\)")
    for folder in ["01_charter", "04_analysis/scripts", "06_documentos"]:
        d = ROOT / folder
        if not d.is_dir():
            continue
        for fp in d.rglob("*"):
            if fp.is_file() and fp.suffix in (".py", ".md") and fp.resolve() != self_path:
                txt = fp.read_text(encoding="utf-8", errors="ignore")
                if abs_path_re.search(txt):
                    bad_refs.append(str(fp.relative_to(ROOT)))
    check(
        len(bad_refs) == 0,
        "Cero rutas absolutas locales en scripts Python y documentos Markdown",
        f"Se detectaron rutas absolutas locales en: {bad_refs}",
    )

    # 2. Insumos estructurados y anonimización PNUD AILA
    print("\n2. Insumos estructurados (02_corpus/insumos_estructurados/):")
    expected_inputs = [
        "02_corpus/insumos_estructurados/pisa/PISA01_cobertura.csv",
        "02_corpus/insumos_estructurados/pisa/PISA02_medias.csv",
        "02_corpus/insumos_estructurados/pisa/PISA03_niveles.csv",
        "02_corpus/insumos_estructurados/ef_epi/fact_pais_anio.csv",
        "02_corpus/insumos_estructurados/ef_epi/fact_habilidades_anio.csv",
        "02_corpus/insumos_estructurados/wef/habilidades_2027_global_ALC.csv",
        "02_corpus/insumos_estructurados/aila/AILA Costa Rica Encuesta a Expertos.csv",
        "02_corpus/insumos_estructurados/aila/AILA Costa Rica Encuesta a Partes Interesadas.csv",
        "02_corpus/insumos_estructurados/gii/gii_comparativo.csv",
        "02_corpus/insumos_estructurados/gii/pilares_2020_2026.csv",
        "02_corpus/insumos_estructurados/gii/cr_perfiles_2021_2026.csv",
        "02_corpus/insumos_estructurados/gii/subidx.csv",
    ]
    missing_inputs = [p for p in expected_inputs if not (ROOT / p).is_file()]
    check(
        len(missing_inputs) == 0,
        f"12/12 insumos CSV estructurados disponibles para ejecución offline",
        f"Faltan insumos estructurados: {missing_inputs}",
    )

    # Verificar anonimización de AILA
    aila_anon_ok = True
    for fn in [
        "02_corpus/insumos_estructurados/aila/AILA Costa Rica Encuesta a Expertos.csv",
        "02_corpus/insumos_estructurados/aila/AILA Costa Rica Encuesta a Partes Interesadas.csv",
    ]:
        fp = ROOT / fn
        if fp.is_file():
            with fp.open(encoding="cp1252", errors="replace") as f:
                rows = list(csv.reader(f))[1:]
            for r in rows:
                if len(r) > 4 and (r[3].strip().lower() not in ("anonymous", "") or r[4].strip() != ""):
                    aila_anon_ok = False
    check(
        aila_anon_ok,
        "Microdatos PNUD AILA verificados 100 % anonimizados (Ley 8968)",
        "Se detectaron posibles valores identificadores en los CSV de AILA",
    )

    # 3. Corpus bibliográfico, evidencias y trazabilidad
    print("\n3. Corpus bibliográfico, matrices de evidencia y auditoría:")
    expected_counts = [
        ("02_corpus/corpus_catalog.csv", 28),
        ("03_evidence/matriz_temas_topicos.csv", 28),
        ("03_evidence/matriz_cruces_tematicos.csv", 14),
        ("03_evidence/temas_separados_granulares.csv", 30),
        ("03_evidence/tabla_unificacion_temas_y_criterios.csv", 28),
        ("03_evidence/matriz_escenarios_prospectiva.csv", 13),
        ("03_evidence/escenarios_alc_costa_rica.csv", 4),
        ("03_evidence/evidence_matrix.csv", 83),
        ("04_analysis/datos_encuestas_e_indicadores_ia.csv", 71),
        ("04_analysis/datos_nacionales_cr_inec_micitt_prosic.csv", 52),
        ("04_analysis/prospectiva_cr_matriz_estructural_micmac.csv", 12),
        ("04_analysis/extraccion_pisa_2018_2025_cr_alc.csv", 58),
        ("04_analysis/extraccion_ef_epi_2020_2026_cr_alc_ocde.csv", 20),
        ("04_analysis/extraccion_eag_2026_cr_ocde.csv", 12),
        ("04_analysis/extraccion_wef_2023_2027_alc_habilidades.csv", 34),
        ("04_analysis/extraccion_aila_cr_2026.csv", 24),
        ("04_analysis/extraccion_gii_2011_2026_cr.csv", 16),
        ("04_analysis/extraccion_gii_2026_pilares_perfil_cr.csv", 71),
        ("04_analysis/extraccion_ocde_ges_ai_paises_62.csv", 65),
        ("07_auditoria/traceability_matrix.csv", 21),
    ]
    for rel, exp_n in expected_counts:
        got = count_csv_rows(rel)
        check(
            got == exp_n,
            f"{rel}: {got} registros verificados",
            f"{rel}: esperado {exp_n} registros, encontrado {got}",
        )

    # Paridad CSV/JSON de indicadores maestros y prospectiva CR
    ind_json_path = ROOT / "04_analysis/datos_encuestas_e_indicadores_ia.json"
    if ind_json_path.is_file():
        ind_j = json.loads(ind_json_path.read_text(encoding="utf-8"))
        check(
            ind_j.get("record_count") == 71 and len(ind_j.get("records", [])) == 71,
            "Paridad CSV/JSON verificada: datos_encuestas_e_indicadores_ia.json = 71 indicadores",
            f"Desfase en datos_encuestas_e_indicadores_ia.json: record_count={ind_j.get('record_count')}, len={len(ind_j.get('records', []))}",
        )
    else:
        check(False, "", "Falta 04_analysis/datos_encuestas_e_indicadores_ia.json")

    cr_json_path = ROOT / "04_analysis/prospectiva_cr_escenarios_2030_2040.json"
    if cr_json_path.is_file():
        cr_j = json.loads(cr_json_path.read_text(encoding="utf-8"))
        check(
            len(cr_j.get("indicadores_cr", [])) == 52
            and len(cr_j.get("glosario", [])) == 48
            and len(cr_j.get("referencias_apa7", [])) == 38
            and len(cr_j.get("escenarios_referencia", [])) == 5,
            "Paquete prospectivo CR JSON verificado (52 indicadores, 48 glosario, 38 APA 7, 5 rutas)",
            "Conteos inesperados en prospectiva_cr_escenarios_2030_2040.json",
        )
    else:
        check(False, "", "Falta 04_analysis/prospectiva_cr_escenarios_2030_2040.json")

    # Componentes bibliográficos
    for bib_rel in [
        "02_corpus/biblioteca_conocimiento.md",
        "02_corpus/corpus_manifest.json",
        "02_corpus/referencias_proyecto.bib",
        "02_corpus/referencias_apa7.md",
    ]:
        p = ROOT / bib_rel
        check(
            p.is_file() and p.stat().st_size > 200,
            f"Componente bibliográfico presente: {bib_rel} ({p.stat().st_size:,} bytes)",
            f"Falta o está vacío el componente bibliográfico: {bib_rel}",
        )

    # 4. Base SQLite + FTS5
    print("\n4. Base de datos relacional SQLite e índice FTS5:")
    db_path = ROOT / "04_analysis/corpus_ia.sqlite"
    if db_path.is_file():
        conn = sqlite3.connect(str(db_path))
        cur = conn.cursor()
        tbls = [
            r[0]
            for r in cur.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'pages_fts%'"
            )
        ]
        check(
            len(tbls) == 28,
            f"SQLite contiene exactamente 28 tablas relacionales",
            f"SQLite contiene {len(tbls)} tablas relacionales (esperado 28)",
        )
        n_docs = cur.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
        n_pages = cur.execute("SELECT COUNT(*) FROM pages").fetchone()[0]
        n_inds = cur.execute("SELECT COUNT(*) FROM survey_indicators").fetchone()[0]
        n_cr = cur.execute("SELECT COUNT(*) FROM indicadores_nacionales_cr").fetchone()[0]
        fts_hits = cur.execute(
            "SELECT COUNT(*) FROM pages_fts WHERE pages_fts MATCH ?", ("Costa Rica",)
        ).fetchone()[0]
        conn.close()
        check(
            n_docs == 28 and n_pages == 1628 and n_inds == 71 and n_cr == 52,
            f"Conteos SQLite verificados (documents={n_docs}, pages={n_pages}, indicators={n_inds}, cr={n_cr})",
            f"Desajuste SQLite (documents={n_docs}, pages={n_pages}, indicators={n_inds}, cr={n_cr})",
        )
        check(
            fts_hits > 0,
            f"Índice FTS5 operativo ({fts_hits} páginas coinciden con 'Costa Rica')",
            "El índice FTS5 no devolvió resultados para 'Costa Rica'",
        )
    else:
        check(False, "", "No se encontró 04_analysis/corpus_ia.sqlite")

    # 5. Artefactos HTML5 y sincronización GitHub Pages
    print("\n5. Plataforma interactiva HTML5 y sincronización web:")
    tablero = ROOT / "06_documentos/tablero_interactivo_ia"
    idx = tablero / "index.html"
    alias = tablero / "prospectiva_cr_2030_2040.html"
    repo_html = tablero / "repositorio_bibliografico.html"
    bundle = tablero / "data_bundle.json"

    for fp, min_kb in [(idx, 200), (alias, 200), (repo_html, 400), (bundle, 400)]:
        check(
            fp.is_file() and fp.stat().st_size > min_kb * 1024,
            f"Artefacto compilado válido: {fp.name} ({fp.stat().st_size:,} bytes)",
            f"Artefacto faltante o truncado: {fp}",
        )

    if idx.is_file() and alias.is_file():
        check(
            sha256_file(idx) == sha256_file(alias),
            "index.html y prospectiva_cr_2030_2040.html son idénticos (SHA-256)",
            "index.html y prospectiva_cr_2030_2040.html difieren",
        )
        html_txt = idx.read_text(encoding="utf-8")
        # Verificar integridad de tooltips data-gloss contra el glosario
        gloss_keys = {g["key"] for g in json.loads(cr_json_path.read_text(encoding="utf-8"))["glosario"]}
        used_gloss = set(re.findall(r'data-gloss="([^"]+)"', html_txt))
        broken_gloss = sorted(used_gloss - gloss_keys)
        check(
            len(broken_gloss) == 0,
            f"Tooltips de glosario verificados ({len(used_gloss)} claves usadas, 0 rotas)",
            f"Claves data-gloss sin entrada en glosario: {broken_gloss}",
        )

    # Verificar sincronización con raíz web (o 08_github_pages/)
    web_root = ROOT if (ROOT / ".nojekyll").is_file() else (ROOT / "08_github_pages")
    if web_root.is_dir() and (web_root / "index.html").is_file():
        sync_ok = (
            sha256_file(idx) == sha256_file(web_root / "index.html")
            and sha256_file(repo_html) == sha256_file(web_root / "repositorio_bibliografico.html")
            and sha256_file(bundle) == sha256_file(web_root / "data_bundle.json")
        )
        check(
            sync_ok,
            f"Sincronización SHA-256 exacta entre tablero compilado y raíz web ({web_root.name})",
            f"Archivos web desincronizados en {web_root}",
        )

    # Resumen final
    print("\n" + "=" * 74)
    if not ERRORS:
        print(f"RESULTADO FINAL: PASS ({CHECKS}/{CHECKS} verificaciones exitosas)")
        print("=" * 74)
        sys.exit(0)
    else:
        print(f"RESULTADO FINAL: FAIL ({len(ERRORS)} fallos de {CHECKS} verificaciones)")
        for e in ERRORS:
            print(f"  - {e}")
        print("=" * 74)
        sys.exit(1)


if __name__ == "__main__":
    main()
