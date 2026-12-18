#!/usr/bin/env python3
"""
Construye de forma 100 % determinista la base de datos relacional + índice FTS5:
  04_analysis/corpus_ia.sqlite

Reconstruye todas las 28 tablas relacionales + índice de texto completo (pages_fts)
desde los archivos CSV, JSON y JSONL verificados del repositorio (fuente única de verdad).
Solo requiere la biblioteca estándar de Python 3 (sin dependencias externas).

Uso:
  python3 04_analysis/scripts/build_sqlite_db.py

Autoría: Agustín Gómez Meléndez — CIOdD, Universidad de Costa Rica (2026).
"""

import csv
import json
import os
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
AN_DIR = ROOT / "04_analysis"
DB_PATH = AN_DIR / "corpus_ia.sqlite"


def to_float(val):
    if val is None:
        return None
    s = str(val).strip()
    if s == "":
        return None
    try:
        return float(s)
    except ValueError:
        return None


def to_int(val):
    if val is None:
        return None
    s = str(val).strip()
    if s == "":
        return None
    try:
        return int(float(s))
    except ValueError:
        return None


def read_csv_rows(rel_path):
    p = ROOT / rel_path
    with p.open(encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames or []), list(r)


def load_text_table(cur, table_name, rel_csv):
    cols, rows = read_csv_rows(rel_csv)
    cur.execute(f'DROP TABLE IF EXISTS "{table_name}"')
    col_defs = ", ".join(f'"{c}" TEXT' for c in cols)
    cur.execute(f'CREATE TABLE "{table_name}" ({col_defs})')
    ph = ", ".join("?" for _ in cols)
    cur.executemany(
        f'INSERT INTO "{table_name}" VALUES ({ph})',
        [[str(r.get(c, "")) for c in cols] for r in rows],
    )
    return len(rows)


def build_database():
    tmp_db = AN_DIR / "corpus_ia.sqlite.tmp"
    if tmp_db.exists():
        tmp_db.unlink()

    conn = sqlite3.connect(str(tmp_db))
    cur = conn.cursor()
    cur.execute("PRAGMA journal_mode = WAL")
    cur.execute("PRAGMA synchronous = NORMAL")

    counts = {}

    # 1. documents (28 fuentes catalogadas)
    _, cat_rows = read_csv_rows("02_corpus/corpus_catalog.csv")
    cur.execute("""
        CREATE TABLE documents (
            document_id TEXT PRIMARY KEY,
            file_name TEXT,
            title TEXT,
            institution TEXT,
            authors TEXT,
            publication_date TEXT,
            year INTEGER,
            language TEXT,
            doc_type TEXT,
            authority_level TEXT,
            macro_axis TEXT,
            geo_scope TEXT,
            temporal_scope TEXT,
            page_count INTEGER,
            total_words INTEGER,
            extraction_quality REAL,
            has_empirical_data TEXT,
            has_scenarios TEXT,
            ai_capability_focus TEXT,
            scope_summary TEXT,
            apa7_reference TEXT,
            checksum_sha256 TEXT
        )
    """)
    cur.executemany(
        """INSERT INTO documents VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )""",
        [
            (
                r["document_id"], r["file_name"], r["title"], r["institution"],
                r["authors"], r["publication_date"], to_int(r["year"]),
                r["language"], r["doc_type"], r["authority_level"], r["macro_axis"],
                r["geo_scope"], r["temporal_scope"], to_int(r["page_count"]),
                to_int(r["total_words"]), to_float(r["extraction_quality"]),
                r["has_empirical_data"], r["has_scenarios"], r["ai_capability_focus"],
                r["scope_summary"], r["apa7_reference"], r["checksum_sha256"],
            )
            for r in cat_rows
        ],
    )
    counts["documents"] = len(cat_rows)

    # 2. pages + pages_fts (1,628 páginas de los 22 PDFs)
    cur.execute("""
        CREATE TABLE pages (
            document_id TEXT,
            page_number INTEGER,
            word_count INTEGER,
            quality_score REAL,
            clean_text TEXT,
            PRIMARY KEY (document_id, page_number)
        )
    """)
    cur.execute("""
        CREATE VIRTUAL TABLE pages_fts USING fts5(
            document_id UNINDEXED,
            page_number UNINDEXED,
            clean_text,
            tokenize='unicode61 remove_diacritics 2'
        )
    """)
    pages_path = ROOT / "02_corpus/processed/pages.jsonl"
    page_batch = []
    fts_batch = []
    if pages_path.is_file():
        with pages_path.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                obj = json.loads(line)
                doc_id = obj["document_id"]
                pnum = int(obj["page_number"])
                wc = int(obj.get("word_count", 0))
                qs = float(obj.get("overall_quality_score", obj.get("quality_score", 0.0)))
                txt = obj.get("clean_text", "")
                page_batch.append((doc_id, pnum, wc, qs, txt))
                fts_batch.append((doc_id, pnum, txt))
        cur.executemany("INSERT INTO pages VALUES (?, ?, ?, ?, ?)", page_batch)
        cur.executemany("INSERT INTO pages_fts VALUES (?, ?, ?)", fts_batch)
    counts["pages"] = len(page_batch)

    # 3. theme_scores (28 fuentes × 14 tópicos = 392 filas)
    m_cols, m_rows = read_csv_rows("03_evidence/matriz_temas_topicos.csv")
    topic_cols = [c for c in m_cols if c.startswith("T") and "_" in c]
    cur.execute("""
        CREATE TABLE theme_scores (
            document_id TEXT,
            topic_id TEXT,
            topic_name TEXT,
            score INTEGER,
            PRIMARY KEY (document_id, topic_id)
        )
    """)
    ts_batch = []
    for r in m_rows:
        for tc in topic_cols:
            tid, tname = tc.split("_", 1)
            ts_batch.append((r["document_id"], tid, tname.replace("_", " "), to_int(r[tc])))
    cur.executemany("INSERT INTO theme_scores VALUES (?, ?, ?, ?)", ts_batch)
    counts["theme_scores"] = len(ts_batch)

    # 4. subthemes_catalog (28 subtemas atómicos)
    _, sub_cat_rows = read_csv_rows("03_evidence/tabla_unificacion_temas_y_criterios.csv")
    cur.execute("""
        CREATE TABLE subthemes_catalog (
            subtheme_id TEXT PRIMARY KEY,
            subtheme_name TEXT,
            definicion_operacional TEXT,
            topico_padre_T TEXT,
            dimension_capacidad_IA TEXT,
            eje_prospectivo_sugerido TEXT,
            fuentes_sustantivas_ge2_n INTEGER,
            fuentes_eje_central_eq3_n INTEGER
        )
    """)
    cur.executemany(
        "INSERT INTO subthemes_catalog VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["subtheme_id"], r["subtheme_name"], r["definicion_operacional"],
                r["topico_padre_T"], r["dimension_capacidad_IA"], r["eje_prospectivo_sugerido"],
                to_int(r["fuentes_sustantivas_ge2_n"]), to_int(r["fuentes_eje_central_eq3_n"]),
            )
            for r in sub_cat_rows
        ],
    )
    counts["subthemes_catalog"] = len(sub_cat_rows)

    # 5. subtheme_scores (30 fuentes × 28 subtemas = 840 filas)
    st_cols, st_rows = read_csv_rows("03_evidence/temas_separados_granulares.csv")
    st_id_cols = [c for c in st_cols if c.startswith("ST-")]
    cur.execute("""
        CREATE TABLE subtheme_scores (
            source_id TEXT,
            source_class TEXT,
            subtheme_id TEXT,
            score INTEGER,
            PRIMARY KEY (source_id, subtheme_id)
        )
    """)
    sts_batch = []
    for r in st_rows:
        for stc in st_id_cols:
            sts_batch.append((r["source_id"], r["source_class"], stc, to_int(r[stc])))
    cur.executemany("INSERT INTO subtheme_scores VALUES (?, ?, ?, ?)", sts_batch)
    counts["subtheme_scores"] = len(sts_batch)

    # 6. scenarios (13 escenarios comparados)
    _, sc_rows = read_csv_rows("03_evidence/matriz_escenarios_prospectiva.csv")
    cur.execute("""
        CREATE TABLE scenarios (
            scenario_id TEXT PRIMARY KEY,
            document_id TEXT,
            source_short TEXT,
            scenario_name TEXT,
            scenario_type TEXT,
            horizon TEXT,
            geography TEXT,
            probability_or_status TEXT,
            drivers_and_axes TEXT,
            key_quant_or_signal TEXT,
            ai_capabilities_involved TEXT,
            intertwined_topics TEXT,
            page_ref TEXT
        )
    """)
    cur.executemany(
        "INSERT INTO scenarios VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["scenario_id"], r["document_id"], r["source_short"], r["scenario_name"],
                r["scenario_type"], r["horizon"], r["geography"], r["probability_or_status"],
                r["drivers_and_axes"], r["key_quant_or_signal"], r["ai_capabilities_involved"],
                r["intertwined_topics"], r["page_ref"],
            )
            for r in sc_rows
        ],
    )
    counts["scenarios"] = len(sc_rows)

    # 7. survey_indicators (71 indicadores maestros)
    _, ind_rows = read_csv_rows("04_analysis/datos_encuestas_e_indicadores_ia.csv")
    cur.execute("""
        CREATE TABLE survey_indicators (
            indicator_id TEXT PRIMARY KEY,
            document_id TEXT,
            source_short TEXT,
            ai_capability_dim TEXT,
            topic_id TEXT,
            subtopic TEXT,
            indicator_name TEXT,
            value_numeric REAL,
            value_text TEXT,
            unit TEXT,
            denominator TEXT,
            sample_size_n TEXT,
            period TEXT,
            geography TEXT,
            population TEXT,
            epistemic_type TEXT,
            pdf_page_index INTEGER,
            printed_page_label TEXT,
            section TEXT,
            table_or_figure TEXT,
            comparability_note TEXT
        )
    """)
    cur.executemany(
        "INSERT INTO survey_indicators VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["indicator_id"], r["document_id"], r["source_short"], r["ai_capability_dim"],
                r["topic_id"], r["subtopic"], r["indicator_name"], to_float(r["value_numeric"]),
                r["value_text"], r["unit"], r["denominator"], r["sample_size_n"], r["period"],
                r["geography"], r["population"], r["epistemic_type"], to_int(r["pdf_page_index"]),
                r["printed_page_label"], r["section"], r["table_or_figure"], r["comparability_note"],
            )
            for r in ind_rows
        ],
    )
    counts["survey_indicators"] = len(ind_rows)

    # 8. indicadores_nacionales_cr (52 indicadores CR/ALC)
    _, cr_rows = read_csv_rows("04_analysis/datos_nacionales_cr_inec_micitt_prosic.csv")
    cur.execute("""
        CREATE TABLE indicadores_nacionales_cr (
            id TEXT PRIMARY KEY,
            dimension TEXT,
            hipotesis_vinculada TEXT,
            indicador TEXT,
            valor REAL,
            unidad TEXT,
            periodo TEXT,
            valor_previo REAL,
            periodo_previo TEXT,
            ic95 TEXT,
            ee_ic TEXT,
            brecha_clave TEXT,
            fuente TEXT,
            cita_apa7 TEXT,
            tipo_dato TEXT,
            advertencia TEXT
        )
    """)
    cur.executemany(
        "INSERT INTO indicadores_nacionales_cr VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["id"], r["dimension"], r["hipotesis_vinculada"], r["indicador"],
                to_float(r["valor"]), r["unidad"], r["periodo"], to_float(r["valor_previo"]),
                r["periodo_previo"], r["ic95"], r["ee_ic"], r["brecha_clave"],
                r["fuente"], r["cita_apa7"], r["tipo_dato"], r["advertencia"],
            )
            for r in cr_rows
        ],
    )
    counts["indicadores_nacionales_cr"] = len(cr_rows)

    # 9. prospectiva_cr_micmac (12 variables)
    _, mic_rows = read_csv_rows("04_analysis/prospectiva_cr_matriz_estructural_micmac.csv")
    cur.execute("""
        CREATE TABLE prospectiva_cr_micmac (
            slug TEXT PRIMARY KEY,
            variable TEXT,
            etiqueta_corta TEXT,
            categoria TEXT,
            motricidad_influencia INTEGER,
            dependencia INTEGER,
            cuadrante_micmac TEXT,
            ancla_empirica TEXT
        )
    """)
    cur.executemany(
        "INSERT INTO prospectiva_cr_micmac VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["slug"], r["variable"], r["etiqueta_corta"], r["categoria"],
                to_int(r["motricidad_influencia"]), to_int(r["dependencia"]),
                r["cuadrante_micmac"], r["ancla_empirica"],
            )
            for r in mic_rows
        ],
    )
    counts["prospectiva_cr_micmac"] = len(mic_rows)

    # 10. external_foresight_sources (AI 2027, AI 2040: Plan A)
    ext_data = json.loads((ROOT / "04_analysis/fuentes_externas_prospectiva.json").read_text(encoding="utf-8"))
    ext_rows = ext_data.get("external_sources", [])
    cur.execute("""
        CREATE TABLE external_foresight_sources (
            external_id TEXT PRIMARY KEY,
            short_name TEXT,
            title TEXT,
            url TEXT,
            authors TEXT,
            year INTEGER,
            horizon TEXT,
            core_premise TEXT
        )
    """)
    cur.executemany(
        "INSERT INTO external_foresight_sources VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["external_id"], r["short_name"], r["title"], r["url"],
                r["authors"], to_int(r["year"]), r["horizon"], r["core_premise"],
            )
            for r in ext_rows
        ],
    )
    counts["external_foresight_sources"] = len(ext_rows)

    # 11. cepal_latam_adoption (17 países)
    _, cep_rows = read_csv_rows("04_analysis/adopcion_ia_latam_cepal_2025.csv")
    cur.execute("""
        CREATE TABLE cepal_latam_adoption (
            pais TEXT PRIMARY KEY,
            promedio_nacional_pct REAL,
            pequenas_pct REAL,
            medianas_pct REAL,
            grandes_pct REAL,
            tic_pct REAL,
            financiero_seguros_pct REAL,
            profesional_cientifico_pct REAL,
            comercio_mayorista_pct REAL,
            administracion_apoyo_pct REAL,
            industria_pct REAL,
            inmobiliario_pct REAL,
            comercio_minorista_pct REAL,
            transporte_almacenamiento_pct REAL,
            alojamiento_comida_pct REAL,
            construccion_pct REAL,
            document_id TEXT,
            pdf_page_index INTEGER,
            table_ref TEXT
        )
    """)
    cur.executemany(
        "INSERT INTO cepal_latam_adoption VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["pais"], to_float(r["promedio_nacional_pct"]), to_float(r["pequenas_pct"]),
                to_float(r["medianas_pct"]), to_float(r["grandes_pct"]), to_float(r["tic_pct"]),
                to_float(r["financiero_seguros_pct"]), to_float(r["profesional_cientifico_pct"]),
                to_float(r["comercio_mayorista_pct"]), to_float(r["administracion_apoyo_pct"]),
                to_float(r["industria_pct"]), to_float(r["inmobiliario_pct"]),
                to_float(r["comercio_minorista_pct"]), to_float(r["transporte_almacenamiento_pct"]),
                to_float(r["alojamiento_comida_pct"]), to_float(r["construccion_pct"]),
                r["document_id"], to_int(r["pdf_page_index"]), r["table_ref"],
            )
            for r in cep_rows
        ],
    )
    counts["cepal_latam_adoption"] = len(cep_rows)

    # 12. bid_gdp_scenarios (14 filas)
    _, bid_gdp = read_csv_rows("04_analysis/escenarios_pib_bid_alc_10a.csv")
    cur.execute("""
        CREATE TABLE bid_gdp_scenarios (
            pais TEXT PRIMARY KEY,
            pib_10a_baja_adopcion_pct REAL,
            pib_10a_alta_adopcion_pct REAL,
            brecha_escenarios_pp REAL,
            document_id TEXT,
            pdf_page_index INTEGER,
            printed_page_label TEXT,
            table_ref TEXT
        )
    """)
    cur.executemany(
        "INSERT INTO bid_gdp_scenarios VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["pais"], to_float(r["pib_10a_baja_adopcion_pct"]),
                to_float(r["pib_10a_alta_adopcion_pct"]), to_float(r["brecha_escenarios_pp"]),
                r["document_id"], to_int(r["pdf_page_index"]),
                r["printed_page_label"], r["table_ref"],
            )
            for r in bid_gdp
        ],
    )
    counts["bid_gdp_scenarios"] = len(bid_gdp)

    # 13. bid_exposure_scenarios (18 filas)
    _, bid_exp = read_csv_rows("04_analysis/extraccion_bid_exposicion_y_escenarios_alc.csv")
    cur.execute("""
        CREATE TABLE bid_exposure_scenarios (
            pais TEXT PRIMARY KEY,
            exposicion_total_ia_pct REAL,
            exposicion_formal_pct REAL,
            exposicion_informal_pct REAL,
            tasa_informalidad_pct REAL,
            ptf_10a_babi_pct REAL,
            ptf_10a_mami_pct REAL,
            ptf_10a_aaai_pct REAL,
            pib_10a_babi_pct REAL,
            pib_10a_mami_pct REAL,
            pib_10a_aaai_pct REAL
        )
    """)
    cur.executemany(
        "INSERT INTO bid_exposure_scenarios VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["pais"], to_float(r["exposicion_total_ia_pct"]), to_float(r["exposicion_formal_pct"]),
                to_float(r["exposicion_informal_pct"]), to_float(r["tasa_informalidad_pct"]),
                to_float(r["ptf_10a_babi_pct"]), to_float(r["ptf_10a_mami_pct"]),
                to_float(r["ptf_10a_aaai_pct"]), to_float(r["pib_10a_babi_pct"]),
                to_float(r["pib_10a_mami_pct"]), to_float(r["pib_10a_aaai_pct"]),
            )
            for r in bid_exp
        ],
    )
    counts["bid_exposure_scenarios"] = len(bid_exp)

    # 14. bid_ai_types_firms (7 filas)
    _, bid_types = read_csv_rows("04_analysis/extraccion_bid_tipos_ia_empresas_alc.csv")
    cur.execute("""
        CREATE TABLE bid_ai_types_firms (
            tipo_ia TEXT PRIMARY KEY,
            microempresas_lt11_pct REAL,
            pymes_11_250_pct REAL,
            grandes_gt250_pct REAL
        )
    """)
    cur.executemany(
        "INSERT INTO bid_ai_types_firms VALUES (?, ?, ?, ?)",
        [
            (
                r["tipo_ia"], to_float(r["microempresas_lt11_pct"]),
                to_float(r["pymes_11_250_pct"]), to_float(r["grandes_gt250_pct"]),
            )
            for r in bid_types
        ],
    )
    counts["bid_ai_types_firms"] = len(bid_types)

    # 15. cepal_foresight_countries (16 filas)
    _, cep_fc = read_csv_rows("04_analysis/extraccion_cepal_prospectiva_paises.csv")
    cur.execute("""
        CREATE TABLE cepal_foresight_countries (
            pais TEXT PRIMARY KEY,
            n_total INTEGER,
            respuestas_si INTEGER,
            uso_ia_pct REAL,
            ic95_inf REAL,
            ic95_sup REAL
        )
    """)
    cur.executemany(
        "INSERT INTO cepal_foresight_countries VALUES (?, ?, ?, ?, ?, ?)",
        [
            (
                r["pais"], to_int(r["n_total"]), to_int(r["respuestas_si"]),
                to_float(r["uso_ia_pct"]), to_float(r["ic95_inf"]), to_float(r["ic95_sup"]),
            )
            for r in cep_fc
        ],
    )
    counts["cepal_foresight_countries"] = len(cep_fc)

    # 16. cepal_foresight_stages_barriers (23 filas)
    _, cep_fs = read_csv_rows("04_analysis/extraccion_cepal_prospectiva_etapas_barreras.csv")
    cur.execute("""
        CREATE TABLE cepal_foresight_stages_barriers (
            categoria TEXT,
            item TEXT,
            porcentaje REAL,
            table_ref TEXT,
            pdf_page INTEGER
        )
    """)
    cur.executemany(
        "INSERT INTO cepal_foresight_stages_barriers VALUES (?, ?, ?, ?, ?)",
        [
            (r["categoria"], r["item"], to_float(r["porcentaje"]), r["table_ref"], to_int(r["pdf_page"]))
            for r in cep_fs
        ],
    )
    counts["cepal_foresight_stages_barriers"] = len(cep_fs)

    # 17. unesco_higher_ed_spending (19 filas)
    _, un_rows = read_csv_rows("04_analysis/extraccion_unesco_educacion_superior_alc.csv")
    cur.execute("""
        CREATE TABLE unesco_higher_ed_spending (
            pais TEXT PRIMARY KEY,
            gasto_publico_ed_superior_pib_pct_2022 REAL,
            subregion TEXT
        )
    """)
    cur.executemany(
        "INSERT INTO unesco_higher_ed_spending VALUES (?, ?, ?)",
        [(r["pais"], to_float(r["gasto_publico_ed_superior_pib_pct_2022"]), r["subregion"]) for r in un_rows],
    )
    counts["unesco_higher_ed_spending"] = len(un_rows)

    # 18. wef_lac_profiles (7 filas)
    _, wef_lac = read_csv_rows("04_analysis/extraccion_wef_2027_alc_y_paises.csv")
    cur.execute("""
        CREATE TABLE wef_lac_profiles (
            economia_o_region TEXT PRIMARY KEY,
            ia_gen_agentica_motor_pct REAL,
            ciberseguridad_confianza_pct REAL,
            disrupcion_habilidades_2032_pct REAL,
            crecimiento_fuerza_laboral_pct REAL,
            restriccion_capital_humano_pct REAL,
            sin_capacitacion_pct REAL,
            upskilling_mismo_rol_pct REAL,
            upskilling_y_reubicacion_pct REAL,
            improbable_upskilling_pct REAL
        )
    """)
    cur.executemany(
        "INSERT INTO wef_lac_profiles VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r["economia_o_region"], to_float(r["ia_gen_agentica_motor_pct"]),
                to_float(r["ciberseguridad_confianza_pct"]), to_float(r["disrupcion_habilidades_2032_pct"]),
                to_float(r["crecimiento_fuerza_laboral_pct"]), to_float(r["restriccion_capital_humano_pct"]),
                to_float(r["sin_capacitacion_pct"]), to_float(r["upskilling_mismo_rol_pct"]),
                to_float(r["upskilling_y_reubicacion_pct"]), to_float(r["improbable_upskilling_pct"]),
            )
            for r in wef_lac
        ],
    )
    counts["wef_lac_profiles"] = len(wef_lac)

    # 19–28. Tablas estructuradas de extracciones (OCDE GES-AI, PISA, EF EPI, EAG, WEF, AILA, GII)
    structured_tables = [
        ("ocde_ges_ai_paises_62", "04_analysis/extraccion_ocde_ges_ai_paises_62.csv"),
        ("ocde_ges_ai_barreras_q16", "04_analysis/extraccion_ocde_ges_ai_barreras_q16.csv"),
        ("ocde_ges_ai_costa_rica_desagregado", "04_analysis/extraccion_ocde_ges_ai_costa_rica_desagregado.csv"),
        ("pisa_2018_2025_cr_alc", "04_analysis/extraccion_pisa_2018_2025_cr_alc.csv"),
        ("ef_epi_2020_2026_cr_alc", "04_analysis/extraccion_ef_epi_2020_2026_cr_alc_ocde.csv"),
        ("eag_2026_cr_ocde", "04_analysis/extraccion_eag_2026_cr_ocde.csv"),
        ("wef_2027_alc_habilidades", "04_analysis/extraccion_wef_2023_2027_alc_habilidades.csv"),
        ("aila_cr_2026", "04_analysis/extraccion_aila_cr_2026.csv"),
        ("gii_2011_2026_cr", "04_analysis/extraccion_gii_2011_2026_cr.csv"),
        ("gii_2026_pilares_perfil_cr", "04_analysis/extraccion_gii_2026_pilares_perfil_cr.csv"),
    ]
    for tname, rel_csv in structured_tables:
        counts[tname] = load_text_table(cur, tname, rel_csv)

    conn.commit()
    cur.execute("PRAGMA journal_mode = DELETE")
    cur.execute("VACUUM")
    conn.close()

    os.replace(str(tmp_db), str(DB_PATH))
    print(f"OK SQLite reconstruido desde cero -> {DB_PATH} ({DB_PATH.stat().st_size:,} bytes)")
    print(f"   Total tablas relacionales: {len(counts)} (+ índice FTS5 pages_fts con {counts['pages']} páginas)")


if __name__ == "__main__":
    build_database()
