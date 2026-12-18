#!/usr/bin/env python3
"""
Extrae y armoniza los 4 nuevos acervos estructurados incorporados al proyecto:
  1. OCDE PISA 2018-2025 (Costa Rica vs pares ALC y OCDE-35, con IC 95 % BRR-Fay y módulo IA/Mundo Digital 2025)
  2. EF English Proficiency Index (EF EPI) 2020-2026 (escala 1-800; Costa Rica vs CA-6, ALC y OCDE + 4 habilidades 2026)
  3. OCDE Education at a Glance (EAG) 2026 (Costa Rica vs promedio OCDE, con alertas de control de calidad QA)
  4. Foro Económico Mundial (WEF) Future of Jobs 2023-2027 (habilidades y demanda ALC vs Global; Costa Rica ausente)

Salidas en 04_analysis/:
  - extraccion_pisa_2018_2025_cr_alc.csv
  - extraccion_ef_epi_2020_2026_cr_alc_ocde.csv
  - extraccion_eag_2026_cr_ocde.csv
  - extraccion_wef_2023_2027_alc_habilidades.csv
  + Actualización de tablas en 04_analysis/corpus_ia.sqlite

Autoría: Agustín Gómez Meléndez — CIOdD, Universidad de Costa Rica (2026).
"""

import csv
import os
import sqlite3
from pathlib import Path

BASE = str(Path(__file__).resolve().parent.parent.parent)
AN_DIR = os.path.join(BASE, "04_analysis")
DB_PATH = os.path.join(AN_DIR, "corpus_ia.sqlite")


def resolve_input_dir(repo_rel, legacy_rel):
    """Prioriza 02_corpus/insumos_estructurados/ (reproducible al clonar) con respaldo en carpetas locales."""
    p_repo = os.path.join(BASE, repo_rel)
    if os.path.isdir(p_repo):
        return p_repo
    p_leg = os.path.join(BASE, legacy_rel)
    if os.path.isdir(p_leg):
        return p_leg
    raise FileNotFoundError(
        f"No se encontró el directorio de insumos estructurados ni en '{p_repo}' ni en '{p_leg}'."
    )


def round_str(val, dec=1):
    if val is None or val == "":
        return ""
    try:
        return f"{float(val):.{dec}f}"
    except ValueError:
        return str(val)


# ==============================================================================
# 1. PISA 2018-2025 (Costa Rica, CHL, COL, MEX, URY + OCDE-35 + Módulo IA 2025)
# ==============================================================================
pisa_dir = resolve_input_dir(
    "02_corpus/insumos_estructurados/pisa",
    "0. Reportes PISA 1970-2025/Protocolo_Analisis_2026-11-26/salidas",
)
pisa_medias = {}
with open(os.path.join(pisa_dir, "PISA02_medias.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        pisa_medias[(r["ciclo"], r["pais"], r["dominio"])] = r

pisa_niveles = {}
with open(os.path.join(pisa_dir, "PISA03_niveles.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        pisa_niveles[(r["ciclo"], r["pais"], r["dominio"])] = r

pisa_cob = {}
with open(os.path.join(pisa_dir, "PISA01_cobertura.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        pisa_cob[(r["ciclo"], r["pais"])] = r

PAIS_LABEL = {
    "CRI": "Costa Rica",
    "CHL": "Chile",
    "URY": "Uruguay",
    "MEX": "México",
    "COL": "Colombia",
    "OCDE-35": "Promedio OCDE-35"
}
DOM_LABEL = {
    "MATH": "Matemática",
    "READ": "Lectura",
    "SCIE": "Ciencias",
    "LDW_CPS": "Resolución computacional de problemas (Mundo Digital)",
    "GENAI_LEARN": "Uso semanal o diario de IA generativa para aprender (%)"
}

pisa_rows = []
for (ciclo, pais, dom), r in sorted(pisa_medias.items()):
    niv = pisa_niveles.get((ciclo, pais, dom), {})
    cob = pisa_cob.get((ciclo, pais), {})
    ci3 = ""
    if cob.get("pob_15_total") and cob.get("pob_representada_oficial"):
        try:
            ci3 = f"{(float(cob['pob_representada_oficial']) / float(cob['pob_15_total']) * 100):.1f}"
        except Exception:
            ci3 = ""
    pisa_rows.append({
        "ciclo": ciclo,
        "pais_iso": pais,
        "pais": PAIS_LABEL.get(pais, pais),
        "dominio_cod": dom,
        "dominio": DOM_LABEL.get(dom, dom),
        "media": round_str(r.get("media_oficial") or r.get("media"), 1),
        "ee": round_str(r.get("EE_oficial") or r.get("EE"), 2),
        "ic95_inf": round_str(r.get("IC95_inf"), 1),
        "ic95_sup": round_str(r.get("IC95_sup"), 1),
        "pct_bajo_L2": round_str(niv.get("oficial_bajo_L2") or niv.get("pct_bajo_L2"), 1),
        "pct_L2_mas": round_str(niv.get("pct_L2_o_mas"), 1),
        "pct_L5_6": round_str(niv.get("oficial_L5") or niv.get("pct_L5_o_mas"), 2),
        "n_estudiantes": r.get("n", ""),
        "coverage_index_3_pct": ci3,
        "fuente_nota": "Microdatos OCDE PISA auditados (BRR-Fay 80 réplicas, 10 valores plausibles; 45/45 medias cotejadas PASS, CIOdD-UCR 2026)"
    })

# Append official OECD-35 benchmark rows (from PISA07_tendencias.csv verified values)
oecd_pisa = [
    ("2018", "OCDE-35", "MATH", 489.7, 0.42, 488.9, 490.5),
    ("2022", "OCDE-35", "MATH", 474.8, 0.41, 474.0, 475.6),
    ("2025", "OCDE-35", "MATH", 465.5, 0.45, 464.6, 466.4),
    ("2018", "OCDE-35", "READ", 487.6, 0.43, 486.8, 488.4),
    ("2022", "OCDE-35", "READ", 477.3, 0.47, 476.4, 478.2),
    ("2025", "OCDE-35", "READ", 463.0, 0.47, 462.1, 463.9),
    ("2018", "OCDE-35", "SCIE", 489.2, 0.42, 488.4, 490.0),
    ("2022", "OCDE-35", "SCIE", 486.8, 0.45, 485.9, 487.7),
    ("2025", "OCDE-35", "SCIE", 483.9, 0.47, 483.0, 484.8),
]
for ciclo, pais, dom, m, ee, inf, sup in oecd_pisa:
    pisa_rows.append({
        "ciclo": ciclo, "pais_iso": pais, "pais": PAIS_LABEL[pais],
        "dominio_cod": dom, "dominio": DOM_LABEL[dom],
        "media": f"{m:.1f}", "ee": f"{ee:.2f}", "ic95_inf": f"{inf:.1f}", "ic95_sup": f"{sup:.1f}",
        "pct_bajo_L2": "", "pct_L2_mas": "", "pct_L5_6": "",
        "n_estudiantes": "", "coverage_index_3_pct": "",
        "fuente_nota": "Promedio oficial OCDE-35 (OCDE PISA 2025 Vol. I Tablas I.B1.2a.36–38)"
    })

# Append official PISA 2025 Learning in the Digital World & GenAI rows for CR vs OCDE
pisa_rows.extend([
    {
        "ciclo": "2025", "pais_iso": "CRI", "pais": "Costa Rica",
        "dominio_cod": "LDW_CPS", "dominio": DOM_LABEL["LDW_CPS"],
        "media": "452.0", "ee": "", "ic95_inf": "", "ic95_sup": "",
        "pct_bajo_L2": "", "pct_L2_mas": "", "pct_L5_6": "",
        "n_estudiantes": "6881", "coverage_index_3_pct": "73.0",
        "fuente_nota": "OCDE PISA 2025 Vol. I (Learning in the Digital World); brecha −48 pts frente al promedio OCDE (500)"
    },
    {
        "ciclo": "2025", "pais_iso": "OCDE-35", "pais": "Promedio OCDE-35",
        "dominio_cod": "LDW_CPS", "dominio": DOM_LABEL["LDW_CPS"],
        "media": "500.0", "ee": "", "ic95_inf": "", "ic95_sup": "",
        "pct_bajo_L2": "", "pct_L2_mas": "", "pct_L5_6": "",
        "n_estudiantes": "", "coverage_index_3_pct": "",
        "fuente_nota": "Referencia oficial OCDE PISA 2025 (Learning in the Digital World = 500 puntos)"
    },
    {
        "ciclo": "2025", "pais_iso": "CRI", "pais": "Costa Rica",
        "dominio_cod": "GENAI_LEARN", "dominio": DOM_LABEL["GENAI_LEARN"],
        "media": "50.1", "ee": "", "ic95_inf": "", "ic95_sup": "",
        "pct_bajo_L2": "", "pct_L2_mas": "", "pct_L5_6": "",
        "n_estudiantes": "6881", "coverage_index_3_pct": "73.0",
        "fuente_nota": "OCDE PISA 2025 Tabla I.B1.4.53 (50,06 % suma descriptiva semanal+diario sin covarianza EE; no inferir significancia frente a OCDE)"
    },
    {
        "ciclo": "2025", "pais_iso": "OCDE-35", "pais": "Promedio OCDE-35",
        "dominio_cod": "GENAI_LEARN", "dominio": DOM_LABEL["GENAI_LEARN"],
        "media": "45.5", "ee": "", "ic95_inf": "", "ic95_sup": "",
        "pct_bajo_L2": "", "pct_L2_mas": "", "pct_L5_6": "",
        "n_estudiantes": "", "coverage_index_3_pct": "",
        "fuente_nota": "OCDE PISA 2025 Tabla I.B1.4.53 (45,52 % promedio OCDE de uso semanal o diario de IA generativa para aprender)"
    },
])

pisa_out = os.path.join(AN_DIR, "extraccion_pisa_2018_2025_cr_alc.csv")
pisa_fields = [
    "ciclo", "pais_iso", "pais", "dominio_cod", "dominio",
    "media", "ee", "ic95_inf", "ic95_sup",
    "pct_bajo_L2", "pct_L2_mas", "pct_L5_6",
    "n_estudiantes", "coverage_index_3_pct", "fuente_nota"
]
with open(pisa_out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=pisa_fields)
    w.writeheader()
    w.writerows(pisa_rows)

# ==============================================================================
# 2. EF EPI 2020-2026 (Escala homogénea 1-800; CR vs CA-6, ALC clave y OCDE)
# ==============================================================================
ef_dir = resolve_input_dir(
    "02_corpus/insumos_estructurados/ef_epi",
    "0. EF EPI English/ef_epi_db",
)
ef_hab = {}
with open(os.path.join(ef_dir, "fact_habilidades_anio.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        ef_hab[(r["edition_year"], r["iso3"])] = r

TARGET_ISO3 = {
    # CA-6
    "CRI": ("Costa Rica", "Centroamérica / OCDE"),
    "HND": ("Honduras", "Centroamérica"),
    "SLV": ("El Salvador", "Centroamérica"),
    "NIC": ("Nicaragua", "Centroamérica"),
    "GTM": ("Guatemala", "Centroamérica"),
    "PAN": ("Panamá", "Centroamérica"),
    # LATAM peers
    "ARG": ("Argentina", "América Latina"),
    "URY": ("Uruguay", "América Latina"),
    "CHL": ("Chile", "América Latina / OCDE"),
    "COL": ("Colombia", "América Latina / OCDE"),
    "BRA": ("Brasil", "América Latina"),
    "MEX": ("México", "América Latina / OCDE"),
    "PER": ("Perú", "América Latina"),
    "DOM": ("República Dominicana", "América Latina"),
    # OECD benchmarks
    "NLD": ("Países Bajos", "OCDE Europa"),
    "PRT": ("Portugal", "OCDE Europa"),
    "ESP": ("España", "OCDE Europa"),
    "FRA": ("Francia", "OCDE Europa"),
    "KOR": ("Corea del Sur", "OCDE Asia"),
    "JPN": ("Japón", "OCDE Asia"),
}

ef_by_iso = {}
with open(os.path.join(ef_dir, "fact_pais_anio.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        yr = r["edition_year"]
        iso = r["iso3"]
        if iso in TARGET_ISO3 and yr in ("2020", "2021", "2022", "2023", "2024", "2025", "2026"):
            ef_by_iso.setdefault(iso, {})[yr] = r

ef_rows = []
for iso, (pais_es, grupo) in TARGET_ISO3.items():
    yrs = ef_by_iso.get(iso, {})
    r26 = yrs.get("2026", {})
    r25 = yrs.get("2025", {})
    r24 = yrs.get("2024", {})
    r20 = yrs.get("2020", {})
    h26 = ef_hab.get(("2026", iso), {})
    s20 = float(r20["score_raw"]) if r20.get("score_raw") else None
    s24 = float(r24["score_raw"]) if r24.get("score_raw") else None
    s25 = float(r25["score_raw"]) if r25.get("score_raw") else None
    s26 = float(r26["score_raw"]) if r26.get("score_raw") else None
    ef_rows.append({
        "iso3": iso,
        "pais": pais_es,
        "grupo": grupo,
        "puntaje_2020": f"{s20:.0f}" if s20 is not None else "",
        "puntaje_2024": f"{s24:.0f}" if s24 is not None else "",
        "puntaje_2025": f"{s25:.0f}" if s25 is not None else "",
        "puntaje_2026": f"{s26:.0f}" if s26 is not None else "",
        "cambio_2020_2026": f"{(s26 - s20):+.0f}" if (s26 is not None and s20 is not None) else "",
        "cambio_2024_2026": f"{(s26 - s24):+.0f}" if (s26 is not None and s24 is not None) else "",
        "banda_2026": r26.get("proficiency_band", ""),
        "mcer_2026": r26.get("cefr_equiv_report", ""),
        "rank_global_2026": r26.get("rank_raw", ""),
        "rank_panel94_2024": r24.get("rank_in_panel_2020", ""),
        "rank_panel94_2026": r26.get("rank_in_panel_2020", ""),
        "reading_2026": h26.get("score_reading", ""),
        "listening_2026": h26.get("score_listening", ""),
        "speaking_2026": h26.get("score_speaking", ""),
        "writing_2026": h26.get("score_writing", ""),
        "nota_metodologica": "Escala homogénea 1–800 (2020–2026); prueba en línea autoseleccionada EF SET (sin IC muestral). En 2025 el impacto de agregar Speaking/Writing en Costa Rica fue 0 pts (Apéndice E)."
    })

ef_out = os.path.join(AN_DIR, "extraccion_ef_epi_2020_2026_cr_alc_ocde.csv")
ef_fields = list(ef_rows[0].keys())
with open(ef_out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=ef_fields)
    w.writeheader()
    w.writerows(ef_rows)

# ==============================================================================
# 3. OCDE EDUCATION AT A GLANCE (EAG) 2026 (Costa Rica vs Promedio OCDE)
# ==============================================================================
eag_rows = [
    {
        "id_eag": "EAG-01", "dimension": "Escolaridad adulta",
        "indicador": "Adultos (25–64 años) con educación terciaria",
        "anio_ref": "2025", "costa_rica": 28.0, "ocde_promedio": 43.0, "unidad": "%",
        "brecha_cr_ocde": "-15,0 pp", "tabla_fuente": "EAG 2026 Tabla A1.1 / Nota de País CR",
        "grado_qa": "Grado A (verificado)", "advertencia": "Cerca de 51 % de los adultos de 25–64 años en Costa Rica no completó secundaria superior (21 % secundaria superior/postsecundaria no terciaria)."
    },
    {
        "id_eag": "EAG-02", "dimension": "Escolaridad juvenil",
        "indicador": "Jóvenes adultos (25–34 años) sin educación secundaria superior",
        "anio_ref": "2025", "costa_rica": 35.0, "ocde_promedio": 12.0, "unidad": "%",
        "brecha_cr_ocde": "+23,0 pp (2,9× OCDE)", "tabla_fuente": "EAG 2026 Tabla A1.2 (PC1a/PC1b QA PASS)",
        "grado_qa": "Grado A (verificado)", "advertencia": "Mejoró desde 51 % en 2015, pero sigue casi triplicando el promedio OCDE (hombres 39 %, mujeres 31 %)."
    },
    {
        "id_eag": "EAG-03", "dimension": "Escolaridad juvenil",
        "indicador": "Jóvenes adultos (25–34 años) con educación terciaria",
        "anio_ref": "2025", "costa_rica": 34.0, "ocde_promedio": 49.0, "unidad": "%",
        "brecha_cr_ocde": "-15,0 pp", "tabla_fuente": "EAG 2026 Tabla A1.2 / Nota de País CR",
        "grado_qa": "Grado A (verificado)", "advertencia": "Aumentó desde 29 % en 2015, pero mantiene rezago de 15 pp respecto al promedio de la OCDE."
    },
    {
        "id_eag": "EAG-04", "dimension": "Educación técnica",
        "indicador": "Jóvenes (25–34 años) con secundaria superior vocacional como nivel máximo",
        "anio_ref": "2025", "costa_rica": 2.0, "ocde_promedio": 21.0, "unidad": "%",
        "brecha_cr_ocde": "-19,0 pp", "tabla_fuente": "EAG 2026 Tabla A1.3 (PC2 QA PASS)",
        "grado_qa": "Grado A (con hipótesis rivales CINE)", "advertencia": "No equivale a matrícula técnica actual: puede reflejar clasificación CINE de doble titulación de CTP o baja participación terminal."
    },
    {
        "id_eag": "EAG-05", "dimension": "Transición juvenil",
        "indicador": "Jóvenes (18–24 años) que no estudian ni trabajan (NEET)",
        "anio_ref": "2025", "costa_rica": 20.0, "ocde_promedio": 13.0, "unidad": "%",
        "brecha_cr_ocde": "+7,0 pp", "tabla_fuente": "EAG 2026 Tabla A2.1 (PC3 QA PASS)",
        "grado_qa": "Grado A (Alerta Grado D en Tabla A2.2 mujeres)", "advertencia": "En CR 11 % son desempleados y 8 % inactivos (redondeo a 20 %). PROHIBIDO usar la anomalía impresa en Tabla A2.2 mujeres 2025 («100 % en educación / m NEET»)."
    },
    {
        "id_eag": "EAG-06", "dimension": "Transición juvenil",
        "indicador": "Tasa de desempleo de jóvenes (25–34 años) con educación terciaria",
        "anio_ref": "2025", "costa_rica": 8.0, "ocde_promedio": 5.0, "unidad": "%",
        "brecha_cr_ocde": "+3,0 pp", "tabla_fuente": "EAG 2026 Tabla A3.3 (PC5 QA PASS)",
        "grado_qa": "Grado A (verificado)", "advertencia": "Incluso quienes completan estudios universitarios enfrentan mayor desempleo inicial que sus pares de la OCDE."
    },
    {
        "id_eag": "EAG-07", "dimension": "Retorno salarial",
        "indicador": "Penalización salarial de adultos sin secundaria superior (vs media nacional = 100)",
        "anio_ref": "2024", "costa_rica": -36.0, "ocde_promedio": -25.0, "unidad": "% bajo media",
        "brecha_cr_ocde": "-11,0 pp más severa", "tabla_fuente": "EAG 2026 Figura A4.1 (Nota de País CR)",
        "grado_qa": "Grado A (verificado)", "advertencia": "Regla de no mezcla: Figura A4.1 usa media nacional = 100 (secundaria superior gana −20 %); Tabla A4.1 usa secundaria superior = 100."
    },
    {
        "id_eag": "EAG-08", "dimension": "Primera infancia",
        "indicador": "Tasa de matrícula en educación de primera infancia (3 a 5 años)",
        "anio_ref": "2024", "costa_rica": 72.0, "ocde_promedio": 90.0, "unidad": "%",
        "brecha_cr_ocde": "-18,0 pp", "tabla_fuente": "EAG 2026 Figura B1.1 / Nota de País CR",
        "grado_qa": "Grado A (verificado)", "advertencia": "A los 2 años la cobertura en Costa Rica es de apenas 5 %; rezago temprano que condiciona trayectorias escolares."
    },
    {
        "id_eag": "EAG-09", "dimension": "Financiamiento público",
        "indicador": "Gasto público en instituciones educativas (primaria a terciaria) como % del PIB",
        "anio_ref": "2023", "costa_rica": 4.7, "ocde_promedio": 4.2, "unidad": "% del PIB",
        "brecha_cr_ocde": "+0,5 pp (pero cayó desde 6,4 % en 2015)", "tabla_fuente": "EAG 2026 Figura 3 / Tabla C1.4",
        "grado_qa": "Grado A (solo gasto público)", "advertencia": "El gasto total (público+privado) aparece como 'm' para CR; comparar estrictamente columnas de gasto público. CR cayó −1,7 pp del PIB entre 2015 y 2023."
    },
    {
        "id_eag": "EAG-10", "dimension": "Financiamiento público",
        "indicador": "Gasto público anual por estudiante equivalente tiempo completo (primaria a terciaria)",
        "anio_ref": "2023", "costa_rica": 7028.0, "ocde_promedio": 13601.0, "unidad": "USD PPA",
        "brecha_cr_ocde": "-48,3 % (USD −6.573 PPA)", "tabla_fuente": "EAG 2026 Tabla C1.1 / Nota de País CR",
        "grado_qa": "Grado A (solo gasto público)", "advertencia": "Pese a destinar 4,7 % del PIB, el menor PIB per cápita y el ajuste fiscal dejan el gasto por estudiante en cerca de la mitad del promedio OCDE."
    },
    {
        "id_eag": "EAG-11", "dimension": "Demografía educativa",
        "indicador": "Variación proyectada de la población infantil de 5 a 14 años (2024–2033)",
        "anio_ref": "2024–2033", "costa_rica": -28.0, "ocde_promedio": -8.0, "unidad": "% cambio proyectado",
        "brecha_cr_ocde": "Caída demográfica 3,5× mayor", "tabla_fuente": "EAG 2026 Tabla 7 / Nota de País CR",
        "grado_qa": "Proyección demográfica oficial OCDE", "advertencia": "Ventana fiscal histórica: si el país evita recortar el presupuesto proporcionalmente, puede elevar fuertemente la inversión por estudiante en STEM, inglés e IA."
    },
    {
        "id_eag": "EAG-12", "dimension": "Cuerpo docente",
        "indicador": "Docentes de secundaria de 55 años o más (juventud de la planta docente)",
        "anio_ref": "2024", "costa_rica": 9.0, "ocde_promedio": 25.0, "unidad": "%",
        "brecha_cr_ocde": "-16,0 pp (planta mucho más joven)", "tabla_fuente": "EAG 2026 Nota de País CR",
        "grado_qa": "Grado A (verificado)", "advertencia": "Además solo 2,9 % de docentes de primaria/secundaria pública no posee calificación plena (vs 9,1 % OCDE): alto retorno potencial de reentrenar docentes en IA e inglés."
    }
]

eag_out = os.path.join(AN_DIR, "extraccion_eag_2026_cr_ocde.csv")
eag_fields = list(eag_rows[0].keys())
with open(eag_out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=eag_fields)
    w.writeheader()
    w.writerows(eag_rows)

# ==============================================================================
# 4. WEF FUTURE OF JOBS 2023-2027 (Habilidades y Demanda ALC vs Global)
# ==============================================================================
wef_dir = resolve_input_dir(
    "02_corpus/insumos_estructurados/wef",
    "0. Future Jobs Reports WEF/_Informe_Habilidades_FoJ_2023-2027/datos",
)
wef_rows = []
with open(os.path.join(wef_dir, "habilidades_2027_global_ALC.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        wef_rows.append({
            "habilidad_es": r["habilidad_es"],
            "habilidad_en": r["habilidad_en"],
            "area_nes": r["area_NES"],
            "nucleo_global_pct": r["nucleo_pct"],
            "aumenta_global_pct": r["aumenta_pct"],
            "disminuye_global_pct": r["disminuye_pct"],
            "neto_global_pp": r["neto_pp"],
            "neto_alc_pp": r["neto_ALC_pp"],
            "dificil_contratar_global_pct": r["dificil_contratar_pct"],
            "dificil_contratar_alc_pct": r["dificil_contratar_ALC_pct"],
            "fuente_nota": "WEF Future of Jobs 2027 (perfil ALC empresas con sede regional; Costa Rica sin perfil país; muestra de conveniencia grandes empleadores, sin IC)"
        })

wef_out = os.path.join(AN_DIR, "extraccion_wef_2023_2027_alc_habilidades.csv")
wef_fields = list(wef_rows[0].keys())
with open(wef_out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=wef_fields)
    w.writeheader()
    w.writerows(wef_rows)

# ==============================================================================
# 5. LOAD INTO SQLITE
# ==============================================================================
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

def load_table(table_name, rows, cols):
    cur.execute(f'DROP TABLE IF EXISTS "{table_name}"')
    col_defs = ", ".join(f'"{c}" TEXT' for c in cols)
    cur.execute(f'CREATE TABLE "{table_name}" ({col_defs})')
    placeholders = ", ".join("?" for _ in cols)
    cur.executemany(
        f'INSERT INTO "{table_name}" VALUES ({placeholders})',
        [[str(r.get(c, "")) for c in cols] for r in rows]
    )

load_table("pisa_2018_2025_cr_alc", pisa_rows, pisa_fields)
load_table("ef_epi_2020_2026_cr_alc", ef_rows, ef_fields)
load_table("eag_2026_cr_ocde", eag_rows, eag_fields)
load_table("wef_2027_alc_habilidades", wef_rows, wef_fields)

conn.commit()
conn.close()

print(f"OK PISA: {len(pisa_rows)} filas -> {pisa_out}")
print(f"OK EF EPI: {len(ef_rows)} filas -> {ef_out}")
print(f"OK EAG 2026: {len(eag_rows)} filas -> {eag_out}")
print(f"OK WEF 2027 habilidades: {len(wef_rows)} filas -> {wef_out}")
print(f"OK SQLite actualizado -> {DB_PATH}")
