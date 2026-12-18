#!/usr/bin/env python3
"""
Genera los componentes bibliográficos consolidados y legibles por máquina del proyecto:
  1. 02_corpus/referencias_proyecto.bib (BibTeX para Zotero, Mendeley, LaTeX, Quarto)
  2. 02_corpus/referencias_apa7.md      (Lista consolidada en formato APA 7.ª edición)

Fuente única de verdad:
  - 02_corpus/corpus_catalog.csv (28 fuentes catalogadas)
  - 04_analysis/fuentes_externas_prospectiva.json (2 referentes prospectivos externos)
  - 04_analysis/prospectiva_cr_escenarios_2030_2040.json (38 referencias APA 7 del análisis CR)

Uso:
  python3 04_analysis/scripts/build_bibliography.py

Autoría: Agustín Gómez Meléndez — CIOdD, Universidad de Costa Rica (2026).
"""

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_DIR = ROOT / "02_corpus"


def clean_bib(val: str) -> str:
    if not val:
        return ""
    s = str(val).replace("\r", " ").replace("\n", " ").strip()
    s = re.sub(r"\s+", " ", s)
    s = s.replace("{", "(").replace("}", ")")
    return s


def make_cite_key(doc_id: str, year: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", doc_id.lower()).strip("_")
    yr = re.sub(r"[^0-9]", "", str(year or "")) or "2026"
    return f"{slug}_{yr}"


def main():
    with (CORPUS_DIR / "corpus_catalog.csv").open(encoding="utf-8-sig") as f:
        catalog = list(csv.DictReader(f))

    ext_sources = json.loads(
        (ROOT / "04_analysis" / "fuentes_externas_prospectiva.json").read_text(encoding="utf-8")
    ).get("external_sources", [])

    cr_pkg = json.loads(
        (ROOT / "04_analysis" / "prospectiva_cr_escenarios_2030_2040.json").read_text(encoding="utf-8")
    )
    refs_apa7_cr = cr_pkg.get("referencias_apa7", [])

    # 1. Build BibTeX
    bib_lines = [
        "% ============================================================================",
        "% Bibliografía estructurada en formato BibTeX — PROJ-IA-CORPUS-2026-2027",
        "% Costa Rica frente a la Inteligencia Artificial (2030–2040)",
        "% Autoría del proyecto: Agustín Gómez Meléndez (CIOdD, Universidad de Costa Rica)",
        "% Generado automáticamente por 04_analysis/scripts/build_bibliography.py",
        "% ============================================================================",
        "",
        "@misc{gomez_melendez_2026_ia_cr,",
        "  author       = {Gómez Meléndez, Agustín},",
        "  title        = {{Costa Rica frente a la inteligencia artificial (2030--2040): Análisis prospectivo mixto e interactivo y repositorio bibliográfico}},",
        "  year         = {2026},",
        "  month        = dec,",
        "  publisher    = {Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica},",
        "  url          = {https://agmelendez.github.io/ia-2030-2040-costarica/},",
        "  note         = {Plataforma interactiva y conjunto de datos reproducibles (Licencia dual CC BY 4.0 / MIT)}",
        "}",
        "",
    ]

    for r in catalog:
        key = make_cite_key(r["document_id"], r["year"])
        entry_type = "misc" if r["document_id"].startswith("CORPUS-") else "techreport"
        author = clean_bib(r["authors"] or r["institution"])
        title = clean_bib(r["title"])
        inst = clean_bib(r["institution"])
        yr = clean_bib(r["year"]) or "2026"
        note_parts = [f"ID corpus: {r['document_id']}", f"Eje: {clean_bib(r['macro_axis'])}"]
        if r.get("checksum_sha256") and not r["checksum_sha256"].startswith("structured_"):
            note_parts.append(f"SHA-256: {r['checksum_sha256'][:16]}")
        bib_lines.extend([
            f"@{entry_type}{{{key},",
            f"  author       = {{{{{author}}}}},",
            f"  title        = {{{{{title}}}}},",
            f"  institution  = {{{{{inst}}}}},",
            f"  year         = {{{yr}}},",
            f"  note         = {{{'; '.join(note_parts)}}}",
            "}",
            "",
        ])

    for ex in ext_sources:
        key = make_cite_key(ex["external_id"], str(ex.get("year", "")))
        bib_lines.extend([
            f"@online{{{key},",
            f"  author       = {{{{{clean_bib(ex['authors'])}}}}},",
            f"  title        = {{{{{clean_bib(ex['title'])}}}}},",
            f"  year         = {{{clean_bib(str(ex.get('year', '')))}}},",
            f"  url          = {{{ex['url']}}},",
            f"  note         = {{Referente prospectivo externo ({ex['external_id']}); horizonte {clean_bib(ex['horizon'])}}}",
            "}",
            "",
        ])

    bib_out = CORPUS_DIR / "referencias_proyecto.bib"
    bib_out.write_text("\n".join(bib_lines), encoding="utf-8")

    # 2. Build consolidated APA 7 Markdown
    md_lines = [
        "# Referencias Bibliográficas Consolidadas (APA 7.ª edición)",
        "",
        "> **Proyecto:** Costa Rica frente a la Inteligencia Artificial (2030–2040) (`PROJ-IA-CORPUS-2026-2027`)  ",
        "> **Autoría:** Agustín Gómez Meléndez — Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica (UCR)  ",
        "> **Exportación BibTeX:** [`referencias_proyecto.bib`](referencias_proyecto.bib) · **Catálogo tabular:** [`corpus_catalog.csv`](corpus_catalog.csv) · **Fichas completas:** [`biblioteca_conocimiento.md`](biblioteca_conocimiento.md)",
        "",
        "---",
        "",
        "## 1. Referencias del Análisis Prospectivo Nacional y Comparado de Costa Rica (38 fuentes)",
        "",
    ]
    for i, ref in enumerate(refs_apa7_cr, 1):
        md_lines.append(f"{i}. {ref}")

    md_lines.extend([
        "",
        "---",
        "",
        "## 2. Catálogo Completo del Corpus Documental y Acervos Estructurados (28 fuentes)",
        "",
        "| ID | Tipo | Referencia APA 7.ª edición |",
        "|---|---|---|",
    ])
    for r in catalog:
        tipo = "Acervo estructurado" if r["document_id"].startswith("CORPUS-") else "Informe PDF"
        ref = r["apa7_reference"].replace("|", "\\|")
        md_lines.append(f"| `{r['document_id']}` | {tipo} | {ref} |")

    md_lines.extend([
        "",
        "---",
        "",
        "## 3. Referentes Prospectivos Globales Externos (2 fuentes)",
        "",
    ])
    for ex in ext_sources:
        md_lines.append(
            f"- **`{ex['external_id']}`** — {ex['authors']} ({ex['year']}). *{ex['title']}*. {ex['url']}"
        )

    md_out = CORPUS_DIR / "referencias_apa7.md"
    md_out.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print(f"OK BibTeX generado -> {bib_out} ({len(catalog) + len(ext_sources) + 1} entradas)")
    print(f"OK Lista APA 7 generada -> {md_out} ({len(refs_apa7_cr)} refs CR + {len(catalog)} fuentes corpus + {len(ext_sources)} externas)")


if __name__ == "__main__":
    main()
