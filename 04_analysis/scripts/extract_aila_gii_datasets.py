#!/usr/bin/env python3
"""
Extrae y armoniza los 2 acervos adicionales de la raíz del proyecto:
  1. PNUD AILA Costa Rica (marzo de 2026): Encuesta a Expertos (n=36) y Encuesta a Partes Interesadas (n=45)
     -> calcula conteos exactos, porcentajes sobre respondientes válidos e IC 95 % Wilson (con advertencia
        explícita de muestra intencional no probabilística de informantes clave).
  2. OMPI / WIPO Global Innovation Index (GII) 2011-2026 (Auditoría CIOdD-UCR v2.1, UE-27 constante, 33/33 visual)
     -> extrae serie longitudinal 2011-2026 (con N, rango percentil, insumos vs productos y brechas) +
        pilares 2020-2026 y fortalezas/debilidades verificadas de Costa Rica 2026.

Salidas en 04_analysis/:
  - extraccion_aila_cr_2026.csv
  - extraccion_gii_2011_2026_cr.csv
  - extraccion_gii_2026_pilares_perfil_cr.csv
  + Tablas en 04_analysis/corpus_ia.sqlite

Autoría: Agustín Gómez Meléndez — CIOdD, Universidad de Costa Rica (2026).
"""

import csv
import math
import os
import sqlite3
from collections import Counter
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


def wilson_ci(k, n, z=1.959964):
    if n <= 0:
        return (0.0, 0.0, 0.0)
    p = k / n
    denom = 1 + (z * z) / n
    center = (p + (z * z) / (2 * n)) / denom
    half = (z * math.sqrt((p * (1 - p) + (z * z) / (4 * n)) / n)) / denom
    return (round(p * 100, 1), round(max(0, center - half) * 100, 1), round(min(1, center + half) * 100, 1))


aila_dir = resolve_input_dir("02_corpus/insumos_estructurados/aila", "Datos AILA")


def load_aila(fn):
    p = os.path.join(aila_dir, fn)
    with open(p, encoding="cp1252", errors="replace") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


exp_hdr, exp_rows = load_aila("AILA Costa Rica Encuesta a Expertos.csv")
stk_hdr, stk_rows = load_aila("AILA Costa Rica Encuesta a Partes Interesadas.csv")


def aila_metric(rows, col_idx, prefixes):
    vals = [r[col_idx].strip() for r in rows if col_idx < len(r) and r[col_idx].strip()]
    n = len(vals)
    k = sum(1 for v in vals if any(v.startswith(pr) for pr in prefixes))
    pct, lo, hi = wilson_ci(k, n)
    return k, n, pct, lo, hi


# Exact column indices verified from inspect_aila_gii.py
AILA_SPECS = [
    ("AILA-01", "Infraestructura y Cómputo", "Expertos (n=33)", exp_rows, 16, ("1.", "2."),
     "Capacidad nacional de cómputo HPC para IA evaluada como Pobre o Muy pobre (1.2.2)"),
    ("AILA-02", "Infraestructura y Cómputo", "Expertos (n=33)", exp_rows, 17, ("1.", "2."),
     "Aceleradores especializados (GPU/TPU) mayormente o totalmente ausentes (1.2.3)"),
    ("AILA-03", "Infraestructura y Cómputo", "Partes Interesadas (n=45)", stk_rows, 25, ("1.", "2."),
     "Cómputo de alto desempeño (HPC) inaccesible o mayormente inaccesible al público (1.2.4)"),
    ("AILA-04", "Infraestructura y Cómputo", "Partes Interesadas (n=45)", stk_rows, 26, ("1.", "2."),
     "Costo del cómputo HPC calificado como muy costoso o mayormente costoso (1.2.5)"),
    ("AILA-05", "Infraestructura y Cómputo", "Partes Interesadas (n=45)", stk_rows, 28, ("1.", "2."),
     "Organizaciones sin optimización energética de modelos de IA (1.2.17)"),
    ("AILA-06", "Ecosistema, Startups y Talento", "Partes Interesadas (n=45)", stk_rows, 18, ("1.", "2."),
     "Registro formal de empresa o emprendimiento calificado como difícil o muy difícil (1.1.6)"),
    ("AILA-07", "Ecosistema, Startups y Talento", "Partes Interesadas (n=45)", stk_rows, 21, ("1.", "2."),
     "Financiamiento o incentivos estatales para startups de IA nulos o mínimos (1.1.9)"),
    ("AILA-08", "Ecosistema, Startups y Talento", "Partes Interesadas (n=45)", stk_rows, 22, ("1.", "2."),
     "Financiamiento público para investigación académica en IA nulo o mínimo (1.1.10)"),
    ("AILA-09", "Ecosistema, Startups y Talento", "Partes Interesadas (n=45)", stk_rows, 23, ("1.", "2."),
     "Sandboxes regulatorios o pilotos estatales de IA nulos o mínimos (1.1.11)"),
    ("AILA-10", "Ecosistema, Startups y Talento", "Partes Interesadas (n=45)", stk_rows, 36, ("1.", "2."),
     "Población con habilidades digitales básicas limitadas o nulas para usar IA (1.4.1)"),
    ("AILA-11", "Ecosistema, Startups y Talento", "Partes Interesadas (n=45)", stk_rows, 38, ("1.", "2."),
     "Dificultad alta o muy alta para encontrar talento avanzado de IA en el país (1.4.3)"),
    ("AILA-12", "Ecosistema, Startups y Talento", "Partes Interesadas (n=45)", stk_rows, 31, ("1.", "2."),
     "Sector privado comparte datos de forma limitada o nula para IA (1.3.6)"),
    ("AILA-13", "IA en el Gobierno", "Expertos (n=28)", exp_rows, 30, ("1.", "2."),
     "Gobierno poco o nada efectivo para atraer y retener talento técnico en IA (2.2.8)"),
    ("AILA-14", "IA en el Gobierno", "Expertos (n=28)", exp_rows, 35, ("1.", "2."),
     "Estándares de interoperabilidad de datos públicos no implementados o limitados (2.4.6)"),
    ("AILA-15", "IA en el Gobierno", "Funcionarios Públicos (n=31)", stk_rows, 55, ("1.", "2."),
     "Ausencia o nivel mínimo de guías/manuales de uso de IA para funcionarios (2.2.2)"),
    ("AILA-16", "IA en el Gobierno", "Funcionarios Públicos (n=31)", stk_rows, 56, ("1.", "2."),
     "Alfabetización en IA de las personas funcionarias calificada como baja o muy baja (2.2.4)"),
    ("AILA-17", "IA en el Gobierno", "Funcionarios Públicos (n=31)", stk_rows, 57, ("1.", "2."),
     "Capacitación formal en IA del sector público mínima o inexistente (2.2.5)"),
    ("AILA-18", "IA en el Gobierno", "Funcionarios Públicos (n=31)", stk_rows, 60, ("1.", "2."),
     "Uso interno de IA en servicios gubernamentales nulo o aún no implementado (2.3.2)"),
    ("AILA-19", "IA en el Gobierno", "Funcionarios Públicos (n=31)", stk_rows, 65, ("1.", "2."),
     "Intercambio de datos entre instituciones públicas fragmentado o sin mecanismos (2.4.5)"),
    ("AILA-20", "Regulación, Ética y Seguridad", "Expertos (n=29)", exp_rows, 38, ("1.", "2."),
     "Sin agencia gubernamental operativa de regulación y supervisión de IA (3.1.2)"),
    ("AILA-21", "Regulación, Ética y Seguridad", "Expertos (n=29)", exp_rows, 42, ("1.", "2."),
     "Leyes actuales de protección de datos pobres o muy pobres ante riesgos de IA (3.1.7)"),
    ("AILA-22", "Regulación, Ética y Seguridad", "Expertos (n=29)", exp_rows, 56, ("1.", "2."),
     "Sin marco formal de rendición de cuentas ética en IA (nulo o solo informal) (3.2.12)"),
    ("AILA-23", "Regulación, Ética y Seguridad", "Expertos (n=29)", exp_rows, 57, ("1.", "2."),
     "Sin mecanismo efectivo para impugnar u oponerse a decisiones de IA (3.2.13)"),
    ("AILA-24", "Regulación, Ética y Seguridad", "Expertos (n=29)", exp_rows, 63, ("1.", "2."),
     "Sin requisito obligatorio de evaluaciones de impacto previas al despliegue de IA (3.3.4)"),
]

aila_out_rows = []
for aid, dim, sub, rows_src, cidx, prefs, label in AILA_SPECS:
    k, n, pct, lo, hi = aila_metric(rows_src, cidx, prefs)
    aila_out_rows.append({
        "id_aila": aid,
        "dimension": dim,
        "encuesta_submuestra": sub,
        "indicador": label,
        "conteo_k": k,
        "respondientes_n": n,
        "porcentaje": pct,
        "ic95_wilson_inf": lo,
        "ic95_wilson_sup": hi,
        "nota_metodologica": "Encuesta PNUD AILA Costa Rica (marzo 2026); muestra intencional no probabilística de personas expertas (n=36) y partes interesadas (n=45). IC 95 % Wilson de referencia sobre respondientes del ítem."
    })

# Also summarize multiple-select barriers for small business AI adoption (1.1.8) and trust factors (3.3.8)
def multi_counts(rows_src, col_idx):
    c = Counter()
    valid_n = 0
    for r in rows_src:
        if col_idx < len(r) and r[col_idx].strip():
            valid_n += 1
            for part in r[col_idx].split(";"):
                pt = part.strip().lstrip("?")
                if pt:
                    c[pt] += 1
    return valid_n, c.most_common(6)

n_sb, top_sb = multi_counts(stk_rows, 20)
n_tr, top_tr = multi_counts(stk_rows, 49)
print(f"AILA 1.1.8 Small business barriers (n={n_sb}):", top_sb)
print(f"AILA 3.3.8 Trust factors (n={n_tr}):", top_tr)

aila_csv = os.path.join(AN_DIR, "extraccion_aila_cr_2026.csv")
aila_fields = list(aila_out_rows[0].keys())
with open(aila_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=aila_fields)
    w.writeheader()
    w.writerows(aila_out_rows)

# ==============================================================================
# 2. OMPI / WIPO GLOBAL INNOVATION INDEX (GII) 2011-2026
# ==============================================================================
gii_dir = resolve_input_dir(
    "02_corpus/insumos_estructurados/gii",
    "Global Innovation Index/CIOdD_GII_CR_comparativo",
)
subidx_path = os.path.join(gii_dir, "subidx.csv")
if not os.path.isfile(subidx_path):
    subidx_path = os.path.join(gii_dir, "scripts", "subidx.csv")
subidx = {}
with open(subidx_path, encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        subidx[r["edicion"]] = r

JRC_IC = {
    "2019": "[51, 57]",
    "2021": "[51, 58]",
    "2022": "[61, 70]",
    "2023": "[65, 78]",
    "2026": "[63, 75]"
}

gii_series = []
with open(os.path.join(gii_dir, "gii_comparativo.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        ed = r["edicion"]
        si = subidx.get(ed, {})
        periodo = "Período I (2011–2017)" if int(ed) <= 2017 else ("Transición (2018–2021)" if int(ed) <= 2021 else "Período II (2022–2026)")
        gii_series.append({
            "edicion": ed,
            "periodo_metodologico": periodo,
            "economias_N": r["N"],
            "cr_rango": r["CR_rango"],
            "cr_percentil": r["CR_percentil"],
            "cr_puntaje": r["CR_puntaje"],
            "cr_rango_insumos": si.get("rango_insumos", ""),
            "cr_rango_productos": si.get("rango_productos", ""),
            "cr_pos_ca": r["CR_pos_en_CA"],
            "cr_pos_alc": r["CR_pos_en_ALC"],
            "mediana_pct_ca_sin_cr": r["CA_resto_mediana_percentil"],
            "mediana_pct_alc_sin_cr": r["ALC_mediana_percentil"],
            "mediana_pct_ue27": r["EU_mediana_percentil"],
            "cr_pct_de_usa": r["CR_pct_de_USA"],
            "brecha_cr_vs_ue27_pts": r["brecha_CR_vs_EUmediana_pts"],
            "brecha_cr_vs_alc_pts": r["brecha_CR_vs_ALCmediana_pts"],
            "ic_rango_jrc": JRC_IC.get(ed, ""),
            "nota_comparabilidad": "COMPARABILIDAD = limitada entre Período I y II por quiebre metodológico 2022; puntajes no comparables entre ediciones; medianas excluyen a CR; UE-27 constante."
        })

gii_csv = os.path.join(AN_DIR, "extraccion_gii_2011_2026_cr.csv")
gii_fields = list(gii_series[0].keys())
with open(gii_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=gii_fields)
    w.writeheader()
    w.writerows(gii_series)

# GII 2020-2026 Pillars + 2026 Strengths/Weaknesses for Costa Rica
gii_pil_rows = []
with open(os.path.join(gii_dir, "pilares_2020_2026.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r["economia"] == "Costa Rica":
            for pname in [
                "Instituciones", "Capital humano e investigación", "Infraestructura",
                "Sofisticación de mercado", "Sofisticación empresarial",
                "Producción de conocimiento y tecnología", "Producción creativa"
            ]:
                gii_pil_rows.append({
                    "tipo_registro": "Pilar GII",
                    "edicion": r["edicion"],
                    "codigo": "PILAR",
                    "indicador": pname,
                    "valor": "",
                    "rango": r[pname],
                    "clasificacion": "Fortaleza relativa" if int(r[pname]) <= 50 else ("Debilidad estructural" if int(r[pname]) >= 85 else "Intermedio"),
                    "nota": f"Rango GII global CR {r['edicion']}: {r['rango_GII']} (sin pilares en 2018-2019; pág. PDF {r['pagina_pdf']})"
                })

with open(os.path.join(gii_dir, "cr_perfiles_2021_2026.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r["edicion"] == "2026" and (r["fortaleza"] == "1" or r["debilidad"] == "1"):
            gii_pil_rows.append({
                "tipo_registro": "Perfil CR 2026",
                "edicion": "2026",
                "codigo": r["codigo"],
                "indicador": r["nombre"],
                "valor": r["valor"],
                "rango": r["rango"],
                "clasificacion": "Fortaleza GII 2026" if r["fortaleza"] == "1" else "Debilidad GII 2026",
                "nota": f"Perfil oficial OMPI GII 2026 pág. PDF {r['pagina_pdf']} (N=139 economías; 33/33 cotejo visual PASS)"
            })

gii_pil_csv = os.path.join(AN_DIR, "extraccion_gii_2026_pilares_perfil_cr.csv")
gii_pil_fields = list(gii_pil_rows[0].keys())
with open(gii_pil_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=gii_pil_fields)
    w.writeheader()
    w.writerows(gii_pil_rows)

# Load into SQLite
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

def load_tbl(tname, rows, cols):
    cur.execute(f'DROP TABLE IF EXISTS "{tname}"')
    cur.execute(f'CREATE TABLE "{tname}" ({", ".join(f"{c} TEXT" for c in cols)})')
    ph = ", ".join("?" for _ in cols)
    cur.executemany(f'INSERT INTO "{tname}" VALUES ({ph})', [[str(r.get(c, "")) for c in cols] for r in rows])

load_tbl("aila_cr_2026", aila_out_rows, aila_fields)
load_tbl("gii_2011_2026_cr", gii_series, gii_fields)
load_tbl("gii_2026_pilares_perfil_cr", gii_pil_rows, gii_pil_fields)
conn.commit()
conn.close()

print(f"OK AILA CR 2026: {len(aila_out_rows)} indicadores -> {aila_csv}")
print(f"OK GII 2011-2026 serie: {len(gii_series)} ediciones -> {gii_csv}")
print(f"OK GII pilares + perfil 2026: {len(gii_pil_rows)} registros -> {gii_pil_csv}")
for r in aila_out_rows[:8]:
    print(f"  {r['id_aila']}: {r['porcentaje']}% [{r['ic95_wilson_inf']}; {r['ic95_wilson_sup']}] ({r['conteo_k']}/{r['respondientes_n']}) - {r['indicador'][:65]}")
