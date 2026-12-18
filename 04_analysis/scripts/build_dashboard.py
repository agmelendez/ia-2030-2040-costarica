#!/usr/bin/env python3
"""
Genera el Repositorio Bibliográfico e Insumos Internacionales/Regionales (100% offline-ready) en:
  06_documentos/tablero_interactivo_ia/repositorio_bibliografico.html
(Integrado como Vista 2 de la plataforma unificada en index.html)
a partir de los archivos CSV y JSON verificados del proyecto (fuente única de verdad).

Uso:
  python3 04_analysis/scripts/build_dashboard.py
"""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT_DIR = ROOT / "06_documentos" / "tablero_interactivo_ia"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def read_csv(rel_path):
    p = ROOT / rel_path
    with p.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def read_json(rel_path):
    return json.loads((ROOT / rel_path).read_text(encoding="utf-8"))


bundle = {
    "manifest_totals": read_json("02_corpus/corpus_manifest.json")["corpus_totals"],
    "catalog": read_csv("02_corpus/corpus_catalog.csv"),
    "external_sources": read_json("04_analysis/fuentes_externas_prospectiva.json")["external_sources"],
    "topics_matrix": read_csv("03_evidence/matriz_temas_topicos.csv"),
    "cooccurrence": read_csv("03_evidence/matriz_cruces_tematicos.csv"),
    "subthemes_unification": read_csv("03_evidence/tabla_unificacion_temas_y_criterios.csv"),
    "subthemes_matrix": read_csv("03_evidence/temas_separados_granulares.csv"),
    "scenarios_corpus": read_csv("03_evidence/matriz_escenarios_prospectiva.csv"),
    "scenarios_alc_cr": read_csv("03_evidence/escenarios_alc_costa_rica.csv"),
    "indicators": read_csv("04_analysis/datos_encuestas_e_indicadores_ia.csv"),
    "cepal_adoption": read_csv("04_analysis/adopcion_ia_latam_cepal_2025.csv"),
    "bid_exp_scen": read_csv("04_analysis/extraccion_bid_exposicion_y_escenarios_alc.csv"),
    "bid_ai_types": read_csv("04_analysis/extraccion_bid_tipos_ia_empresas_alc.csv"),
    "cepal_foresight_countries": read_csv("04_analysis/extraccion_cepal_prospectiva_paises.csv"),
    "cepal_foresight_stages": read_csv("04_analysis/extraccion_cepal_prospectiva_etapas_barreras.csv"),
    "unesco_spending": read_csv("04_analysis/extraccion_unesco_educacion_superior_alc.csv"),
    "wef_lac": read_csv("04_analysis/extraccion_wef_2027_alc_y_paises.csv"),
    "oecd_ai_struct": read_csv("04_analysis/extraccion_oecd_ai_index_estructura.csv"),
    "ges_ai_paises": read_csv("04_analysis/extraccion_ocde_ges_ai_paises_62.csv"),
    "ges_ai_barreras": read_csv("04_analysis/extraccion_ocde_ges_ai_barreras_q16.csv"),
    "ges_ai_cr_disagg": read_csv("04_analysis/extraccion_ocde_ges_ai_costa_rica_desagregado.csv"),
    "pisa_cr_alc": read_csv("04_analysis/extraccion_pisa_2018_2025_cr_alc.csv"),
    "ef_epi_cr_alc": read_csv("04_analysis/extraccion_ef_epi_2020_2026_cr_alc_ocde.csv"),
    "eag_cr_ocde": read_csv("04_analysis/extraccion_eag_2026_cr_ocde.csv"),
    "wef_alc_hab": read_csv("04_analysis/extraccion_wef_2023_2027_alc_habilidades.csv"),
    "aila_cr": read_csv("04_analysis/extraccion_aila_cr_2026.csv"),
    "gii_serie": read_csv("04_analysis/extraccion_gii_2011_2026_cr.csv"),
    "gii_perfil": read_csv("04_analysis/extraccion_gii_2026_pilares_perfil_cr.csv"),
}

(OUT_DIR / "data_bundle.json").write_text(
    json.dumps(bundle, ensure_ascii=False, indent=2), encoding="utf-8"
)

DATA_JS = json.dumps(bundle, ensure_ascii=False).replace("</script>", "<\\/script>")

HTML = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Observatorio de Escenarios y Capacidades de IA (2025–2040) · ALC y Costa Rica</title>
  <style>
    :root {{
      --navy-dark: #07266E;
      --navy: #0D3996;
      --navy-light: #1D55C4;
      --ice: #EEF4FC;
      --gold: #FBB92C;
      --gold-dark: #4A3300;
      --bg: #F6F8FC;
      --card: #FFFFFF;
      --border: #D8E1EE;
      --text: #10203A;
      --muted: #52637D;
      --ok: #0E7C5B;
      --ok-soft: #E6F7F1;
      --warn: #B45309;
      --warn-soft: #FEF3C7;
      --danger: #B91C1C;
      --danger-soft: #FEE2E2;
      --purple: #6D28D9;
      --purple-soft: #F3E8FF;
      --radius: 12px;
      --shadow: 0 2px 10px rgba(7, 38, 110, 0.06);
    }}
    * {{ box-sizing: border-box; }}
    html {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; color: var(--text); background: var(--bg); line-height: 1.5; }}
    body {{ margin: 0; }}
    a {{ color: var(--navy-light); }}
    :focus-visible {{ outline: 3px solid var(--gold); outline-offset: 2px; }}

    .skip-link {{
      position: absolute; left: -9999px; top: 0; background: var(--gold); color: var(--gold-dark);
      padding: 10px 16px; font-weight: 700; z-index: 9999; text-decoration: none;
    }}
    .skip-link:focus {{ left: 8px; top: 8px; border-radius: 6px; }}

    /* Top institutional header */
    .topbar {{
      background: var(--navy-dark); color: #fff; font-size: 0.82rem; padding: 8px 24px;
      display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;
      border-bottom: 3px solid var(--gold);
    }}
    .badge-gold {{
      background: var(--gold); color: var(--gold-dark); font-weight: 800; padding: 2px 9px;
      border-radius: 999px; font-size: 0.75rem; letter-spacing: 0.04em; display: inline-block;
    }}
    header.hero {{
      background: linear-gradient(135deg, var(--navy-dark) 0%, var(--navy) 65%, var(--navy-light) 100%);
      color: #fff; padding: 24px 24px 18px;
    }}
    .hero-inner {{ max-width: 1400px; margin: 0 auto; }}
    .hero h1 {{ margin: 0 0 6px; font-size: clamp(1.35rem, 2.4vw, 1.95rem); font-weight: 800; letter-spacing: -0.01em; }}
    .hero p {{ margin: 0; color: #DCE8FF; max-width: 980px; font-size: 0.95rem; }}

    /* Navigation tabs */
    nav.tabs-wrap {{
      background: #fff; border-bottom: 1px solid var(--border); position: sticky; top: 0; z-index: 50;
      box-shadow: 0 2px 8px rgba(7, 38, 110, 0.05);
    }}
    .tabs {{
      max-width: 1400px; margin: 0 auto; padding: 8px 16px; display: flex; gap: 6px;
      overflow-x: auto; scrollbar-width: thin;
    }}
    .tab-btn {{
      border: 1px solid transparent; background: transparent; color: var(--muted); font-weight: 700;
      font-size: 0.88rem; padding: 9px 14px; border-radius: 999px; cursor: pointer; white-space: nowrap;
      transition: background 0.15s, color 0.15s, border-color 0.15s;
    }}
    .tab-btn:hover {{ background: var(--ice); color: var(--navy); }}
    .tab-btn[aria-selected="true"] {{
      background: var(--navy); color: #fff; border-color: var(--navy);
    }}

    main {{ max-width: 1400px; margin: 0 auto; padding: 22px 20px 56px; }}
    section.panel {{ display: none; }}
    section.panel.active {{ display: block; }}

    /* Cards & grids */
    .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(185px, 1fr)); gap: 14px; margin-bottom: 20px; }}
    .kpi {{
      background: var(--card); border: 1px solid var(--border); border-radius: var(--radius);
      padding: 16px; box-shadow: var(--shadow); border-top: 4px solid var(--navy);
    }}
    .kpi.gold {{ border-top-color: var(--gold); }}
    .kpi.ok {{ border-top-color: var(--ok); }}
    .kpi .label {{ font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); font-weight: 700; }}
    .kpi .num {{ font-size: 1.75rem; font-weight: 800; color: var(--navy-dark); margin: 4px 0; }}
    .kpi .sub {{ font-size: 0.8rem; color: var(--muted); }}

    .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 18px; margin-bottom: 18px; }}
    .grid-3 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px; margin-bottom: 18px; }}
    @media (max-width: 520px) {{ .grid-2, .grid-3 {{ grid-template-columns: 1fr; }} }}

    .card {{
      background: var(--card); border: 1px solid var(--border); border-radius: var(--radius);
      padding: 18px; box-shadow: var(--shadow); margin-bottom: 18px;
    }}
    .card h2 {{ margin: 0 0 6px; font-size: 1.15rem; color: var(--navy-dark); }}
    .card h3 {{ margin: 0 0 8px; font-size: 1rem; color: var(--navy); }}
    .lead {{ color: var(--muted); font-size: 0.9rem; margin: 0 0 14px; }}

    /* Controls & inputs */
    .toolbar {{
      display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 14px;
      padding: 12px; background: var(--ice); border-radius: 10px; border: 1px solid var(--border);
    }}
    .toolbar label {{ font-size: 0.82rem; font-weight: 700; color: var(--navy-dark); display: flex; flex-direction: column; gap: 3px; }}
    select, input[type="text"], input[type="search"] {{
      padding: 7px 10px; border: 1px solid #B8C7DC; border-radius: 8px; background: #fff;
      font-size: 0.88rem; color: var(--text); min-width: 170px;
    }}
    .btn {{
      background: var(--navy); color: #fff; border: none; border-radius: 999px; padding: 8px 15px;
      font-weight: 700; font-size: 0.84rem; cursor: pointer;
    }}
    .btn:hover {{ background: var(--navy-light); }}
    .btn-gold {{ background: var(--gold); color: var(--gold-dark); }}
    .btn-gold:hover {{ background: #E5A31E; }}
    .btn-outline {{ background: #fff; color: var(--navy); border: 1px solid var(--navy); }}
    .btn-outline:hover {{ background: var(--ice); }}
    .btn-sm {{ padding: 5px 10px; font-size: 0.78rem; }}

    /* Pills & badges */
    .pill {{
      display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 0.74rem;
      font-weight: 700; background: var(--ice); color: var(--navy-dark); margin: 2px 3px 2px 0;
    }}
    .pill.ok {{ background: var(--ok-soft); color: var(--ok); }}
    .pill.warn {{ background: var(--warn-soft); color: var(--warn); }}
    .pill.danger {{ background: var(--danger-soft); color: var(--danger); }}
    .pill.purple {{ background: var(--purple-soft); color: var(--purple); }}
    .pill.gold {{ background: var(--gold); color: var(--gold-dark); }}

    /* Tables */
    .table-wrap {{ overflow-x: auto; border: 1px solid var(--border); border-radius: 10px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.84rem; }}
    th, td {{ padding: 8px 10px; text-align: left; border-bottom: 1px solid var(--border); vertical-align: top; }}
    th {{ background: var(--ice); color: var(--navy-dark); font-weight: 800; position: sticky; top: 0; white-space: nowrap; }}
    tr:hover td {{ background: #F9FBFF; }}
    tr.highlight-cr td {{ background: #FFF8E1 !important; font-weight: 700; }}
    td.num, th.num {{ text-align: right; font-variant-numeric: tabular-nums; }}

    /* SVG Bar charts */
    .bar-row {{ display: grid; grid-template-columns: 210px 1fr 68px; gap: 10px; align-items: center; margin-bottom: 7px; font-size: 0.83rem; }}
    .bar-track {{ background: #E7EEF8; height: 14px; border-radius: 999px; overflow: hidden; position: relative; }}
    .bar-fill {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--navy), var(--navy-light)); }}
    .bar-fill.cr {{ background: linear-gradient(90deg, #D97706, var(--gold)); }}
    .bar-fill.ok {{ background: var(--ok); }}
    .bar-fill.danger {{ background: var(--danger); }}

    /* Heatmap */
    .heat-cell {{ text-align: center; font-weight: 700; cursor: pointer; min-width: 34px; font-size: 0.78rem; }}

    /* 2x2 Prospective Matrix */
    .matrix-2x2 {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin: 14px 0;
    }}
    @media (max-width: 780px) {{ .matrix-2x2 {{ grid-template-columns: 1fr; }} }}
    .quad {{
      border: 2px solid var(--border); border-radius: var(--radius); padding: 16px; cursor: pointer;
      background: #fff; transition: transform 0.12s, border-color 0.15s, box-shadow 0.15s;
    }}
    .quad:hover {{ transform: translateY(-2px); box-shadow: 0 6px 18px rgba(7,38,110,0.1); }}
    .quad.selected {{ border-color: var(--navy); box-shadow: 0 0 0 3px rgba(251,185,44,0.45); }}
    .quad.q1 {{ border-left: 6px solid var(--ok); }}
    .quad.q2 {{ border-left: 6px solid var(--warn); }}
    .quad.q3 {{ border-left: 6px solid var(--navy-light); }}
    .quad.q4 {{ border-left: 6px solid var(--danger); }}

    /* Subtheme chips selector */
    .chip-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(265px, 1fr)); gap: 8px; max-height: 360px; overflow-y: auto; padding: 4px; }}
    .chip-item {{
      border: 1px solid var(--border); border-radius: 9px; padding: 8px 10px; background: #fff;
      display: flex; gap: 8px; align-items: flex-start; cursor: pointer; font-size: 0.82rem;
    }}
    .chip-item.checked {{ background: var(--ice); border-color: var(--navy); }}
    .chip-item input {{ margin-top: 3px; }}

    /* Timeline */
    .timeline {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 12px; }}
    .tl-step {{ border: 1px solid var(--border); border-top: 4px solid var(--navy); border-radius: 10px; padding: 14px; background: #fff; }}
    .tl-step.race {{ border-top-color: var(--danger); }}
    .tl-step.plan {{ border-top-color: var(--ok); }}

    /* Simulator */
    .sim-box {{ background: linear-gradient(180deg, #EEF4FC, #FFFFFF); border: 1px solid var(--border); border-radius: var(--radius); padding: 16px; }}
    .slider-row {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-bottom: 12px; }}
    @media (max-width: 720px) {{ .slider-row {{ grid-template-columns: 1fr; }} }}
    input[type="range"] {{ width: 100%; accent-color: var(--navy); }}

    footer {{
      background: var(--navy-dark); color: #DCE8FF; padding: 18px 24px; font-size: 0.82rem;
      border-top: 3px solid var(--gold); text-align: center;
    }}
    .toast {{
      position: fixed; right: 18px; bottom: 18px; background: var(--navy-dark); color: #fff;
      padding: 10px 16px; border-radius: 10px; border-left: 4px solid var(--gold);
      box-shadow: 0 8px 24px rgba(0,0,0,0.2); display: none; z-index: 999; font-size: 0.85rem;
    }}
  </style>
</head>
<body>
  <a class="skip-link" href="#main-content">Saltar al contenido principal</a>

  <div class="topbar">
    <div><span class="badge-gold">Autor: Agustín Gómez Meléndez</span> &nbsp;Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica</div>
    <div>Repositorio Bibliográfico · <strong>28 Fuentes Catalogadas</strong> (22 PDFs + PISA, EAG, EF EPI, WEF, PNUD AILA y OMPI GII) + <strong>OCDE GES-AI (n=71.652)</strong> · CC BY 4.0 / MIT</div>
  </div>

  <header class="hero">
    <div class="hero-inner" style="display:flex;justify-content:space-between;align-items:center;gap:18px;flex-wrap:wrap;">
      <div style="max-width:800px;">
        <h1>Repositorio Bibliográfico y Tablero Comparativo Global y de América Latina (2025–2040)</h1>
        <p>Insumos documentales (28 fuentes catalogadas), taxonomía modular de 28 subtemas, microdatos auditados de <strong>OCDE GES-AI, PISA 2018–2025, Education at a Glance 2026, EF EPI 2011–2026, WEF Future of Jobs 2023–2027, PNUD AILA Costa Rica 2026 y OMPI GII 2011–2026</strong>, tablas regionales y cruce con <strong>ai-2027.com</strong> y <strong>ai-2040.com</strong>.</p>
      </div>
      <a href="index.html" target="_top" class="btn btn-gold" style="text-decoration:none;padding:11px 16px;font-size:0.88rem;">← Ir al Análisis Prospectivo Costa Rica (2030–2040)</a>
    </div>
  </header>

  <nav class="tabs-wrap" aria-label="Secciones del repositorio bibliográfico">
    <div class="tabs" role="tablist">
      <button class="tab-btn" role="tab" aria-selected="true" data-tab="library">1. Biblioteca de Conocimiento (28 Fuentes)</button>
      <button class="tab-btn" role="tab" aria-selected="false" data-tab="data_explorer">2. Datos y Encuestas (PISA · EAG · EF EPI · WEF · AILA · GII · OCDE)</button>
      <button class="tab-btn" role="tab" aria-selected="false" data-tab="themes">3. Temas Separados y Unificador (28 subtemas)</button>
      <button class="tab-btn" role="tab" aria-selected="false" data-tab="global_scenarios">4. Cruce Global (AI-2027 · AI-2040 · Corpus)</button>
      <button class="tab-btn" role="tab" aria-selected="false" data-tab="alc_scenarios">5. Escenarios Regionales América Latina</button>
      <button class="tab-btn" role="tab" aria-selected="false" data-tab="overview">6. Síntesis Multifuente y Puentes</button>
    </div>
  </nav>

  <main id="main-content">
    <!-- TAB 1: OVERVIEW -->
    <section id="tab-overview" class="panel" role="tabpanel">
      <div class="kpi-grid" id="kpi-cards"></div>

      <div class="grid-2">
        <div class="card">
          <h2>Perfil Estratégico Verificado: Costa Rica frente a América Latina y OCDE</h2>
          <p class="lead">Indicadores clave extraídos directamente de <code>DOC-07</code> (BID), <code>DOC-10</code> (CEPAL), <code>DOC-14</code> (CEPAL-ILPES), <code>DOC-18</code> (UNESCO IESALC) y <code>DOC-21</code> (WEF).</p>
          <div id="cr-snapshot-bars"></div>
        </div>
        <div class="card">
          <h2>Documentos "Puente" (Mayor Entrelazamiento de Temas)</h2>
          <p class="lead">Informes que articulan el mayor número de tópicos sustantivos (puntaje ≥ 2 sobre 14 tópicos).</p>
          <div id="bridge-docs-bars"></div>
        </div>
      </div>

      <div class="card">
        <h2>Marco de 7 Capacidades y Funcionalidades de la IA (<code>CAP-01</code>–<code>CAP-07</code>)</h2>
        <p class="lead">Distribución de los 43 indicadores cuantitativos trazables y los 28 temas atómicos según capacidad de IA.</p>
        <div class="grid-3" id="cap-summary-cards"></div>
      </div>
    </section>

    <!-- TAB 2: SEPARATED THEMES & UNIFIER -->
    <section id="tab-themes" class="panel" role="tabpanel">
      <div class="card">
        <h2>Constructor Interactivo: Temas Separados → Unificación de Criterios</h2>
        <p class="lead">Los <strong>28 temas atómicos separados (<code>ST-01</code>–<code>ST-28</code>)</strong> permiten analizar fenómenos sin mezclarlos y luego agruparlos bajo sus propios criterios. Seleccione cualquier combinación de temas, asigne un nombre a su criterio unificado y vea al instante qué informes, escenarios e indicadores se cruzan.</p>

        <div class="toolbar">
          <label>Filtrar por Eje Prospectivo
            <select id="st-filter-eje"><option value="">Todos los ejes (28 temas)</option></select>
          </label>
          <label>Filtrar por Capacidad IA
            <select id="st-filter-cap"><option value="">Todas las capacidades</option></select>
          </label>
          <label>Nombre de su Criterio Unificado
            <input type="text" id="custom-criterion-name" placeholder="Ej. Talento y Riesgo Agéntico CR" value="Criterio Personalizado 1" />
          </label>
          <button class="btn btn-gold" id="btn-save-criterion">+ Guardar Criterio</button>
          <button class="btn btn-outline" id="btn-clear-st">Limpiar selección</button>
          <button class="btn" id="btn-export-unif">Exportar Unificación CSV</button>
        </div>

        <div class="chip-grid" id="subtheme-chips"></div>

        <div class="grid-2" style="margin-top:16px;">
          <div class="card" style="margin-bottom:0; background:#F9FBFF;">
            <h3>Fuentes que cubren su selección (<span id="sel-st-count">0</span> temas seleccionados)</h3>
            <div id="unifier-results"></div>
          </div>
          <div class="card" style="margin-bottom:0; background:#F9FBFF;">
            <h3>Criterios Unificados Guardados</h3>
            <p class="lead" style="margin-bottom:8px;">Construya múltiples agrupaciones y descárguelas en CSV para integrarlas a su protocolo o capítulo.</p>
            <div id="saved-criteria-list"></div>
          </div>
        </div>
      </div>

      <div class="card">
        <h2>Matriz de Entrelazamiento / Co-ocurrencia Temática (14 × 14 Tópicos)</h2>
        <p class="lead">Cada celda indica cuántos informes abordan simultáneamente ambos tópicos con puntaje sustantivo (≥ 2). Haga clic en cualquier celda para ver exactamente qué documentos cruzan ambos temas.</p>
        <div id="cooc-detail" style="margin-bottom:10px; font-size:0.86rem; color:var(--navy-dark); font-weight:600;"></div>
        <div class="table-wrap" id="cooc-heatmap"></div>
      </div>
    </section>

    <!-- TAB 3: PROSPECTIVE SCENARIOS ALC & COSTA RICA -->
    <section id="tab-alc_scenarios" class="panel" role="tabpanel">
      <div class="card sim-box">
        <h2>Simulador de Trayectorias Prospectivas: América Latina y Costa Rica (2027–2040)</h2>
        <p class="lead">Cruce dos ejes de incertidumbre crítica derivados de <code>AI-2027</code>, <code>AI-2040: Plan A</code> y los 22 informes: <strong>Eje X (Trayectoria Global de Modelos y Gobernanza)</strong> × <strong>Eje Y (Capacidad Institucional, Productiva y Talento en ALC/CR)</strong>. Ajuste los controles para explorar qué escenario se activa y el rango ilustrativo de impacto en PIB/PTF anclado al Cuadro 2.2 del BID (<code>DOC-07</code>).</p>
        <div class="slider-row">
          <div>
            <label style="font-weight:700; font-size:0.86rem;">Eje X — Gobernanza y Ritmo Global de Modelos: <span id="lbl-x" class="pill gold">Equilibrio</span></label>
            <input type="range" id="sim-x" min="-100" max="100" value="45" />
            <div style="display:flex; justify-content:space-between; font-size:0.75rem; color:var(--muted);">
              <span>← X− Carrera/Entropía (AI-2027 Race / Oligarquía)</span>
              <span>X+ Estiramiento/Difusión (AI-2040 Plan A / Small AI) →</span>
            </div>
          </div>
          <div>
            <label style="font-weight:700; font-size:0.86rem;">Eje Y — Apropiación Institucional y Productiva ALC/CR: <span id="lbl-y" class="pill ok">Alta</span></label>
            <input type="range" id="sim-y" min="-100" max="100" value="50" />
            <div style="display:flex; justify-content:space-between; font-size:0.75rem; color:var(--muted);">
              <span>← Y− Inercia / IA en la Sombra (BID BA-BI)</span>
              <span>Y+ Políticas Habilitantes / PyMEs / Talento (BID AA-AI) →</span>
            </div>
          </div>
        </div>
        <div id="sim-output"></div>
      </div>

      <div class="card">
        <h2>Matriz 2×2 de Escenarios Prospectivos para ALC y Costa Rica</h2>
        <p class="lead">Haga clic en cualquier escenario para inspeccionar su evidencia ancla, impacto diferenciado en Costa Rica, capacidades de IA dominantes, señales tempranas de monitoreo y palancas de política.</p>
        <div class="matrix-2x2" id="alc-matrix-2x2"></div>
        <div id="alc-scenario-detail" class="card" style="background:#F9FBFF; margin-bottom:0;"></div>
      </div>
    </section>

    <!-- TAB 4: GLOBAL SCENARIOS CROSS (AI-2027, AI-2040, CORPUS) -->
    <section id="tab-global_scenarios" class="panel" role="tabpanel">
      <div class="card">
        <h2>Insumos Externos de Frontera: <code>AI 2027</code> vs <code>AI 2040: Plan A</code></h2>
        <p class="lead">Contraste directo de capacidades de modelos, hitos temporales y ramificaciones de los dos referentes prospectivos externos registrados (<code>EXT-01</code> y <code>EXT-02</code>) y su puente estratégico con ALC y Costa Rica.</p>
        <div class="grid-2" id="external-sources-cards"></div>
      </div>

      <div class="card">
        <h2>Línea de Tiempo Integrada de Capacidades de Modelos y Horizontes (2025–2040+)</h2>
        <div class="timeline">
          <div class="tl-step">
            <span class="badge-gold">2025–2026 · Evidencia Actual</span>
            <h3 style="margin-top:8px;">Agentes Tempranos y Brecha de Adopción</h3>
            <p style="font-size:0.84rem; margin:0;">Telemetría muestra salto a delegación en Claude Code (1 prompt vs 13 turnos, <code>DOC-02</code>) y +6 pp productividad en cuartil expuesto EE. UU. (<code>DOC-03</code>). En ALC, adopción empresarial 10.3% en CR (<code>DOC-10</code>) y 41.8% en prospectiva pública con 54.5% sin protocolos (<code>DOC-14</code>).</p>
          </div>
          <div class="tl-step race">
            <span class="pill danger">2027 · Bifurcación AI-2027</span>
            <h3 style="margin-top:8px;">Automatización de Código e I+D</h3>
            <p style="font-size:0.84rem; margin:0;"><code>EXT-01</code> proyecta agentes que automatizan investigación de IA y carrera EE. UU.–China (<em>Race</em> vs <em>Slowdown</em>). En paralelo, <code>DOC-11</code> alerta sobre alta probabilidad de <em>Artificial Entropy</em> y <em>Enshittified Economy</em>.</p>
          </div>
          <div class="tl-step">
            <span class="pill">2028–2032 · Horizonte WEF / BID</span>
            <h3 style="margin-top:8px;">Reconfiguración Laboral y Productividad</h3>
            <p style="font-size:0.84rem; margin:0;"><code>DOC-21</code> (WEF): +89M empleos netos, 45% disrupción habilidades ALC, 38% roles autónomos. <code>EXT-02</code> Fase 2 (2030–2035): paridad experta acotada si hay acuerdo de cómputo; si no, despegue desgobernado ~2030.</p>
          </div>
          <div class="tl-step plan">
            <span class="pill ok">2035–2040+ · Ventana Plan A / 10 Años BID</span>
            <h3 style="margin-top:8px;">Transparencia Global vs Oligopolio</h3>
            <p style="font-size:0.84rem; margin:0;"><code>EXT-02</code> Fase 3 (2035–2040) propone pausa estratégica y transparencia total de I+D permitiendo convergencia de países medianos. Coincide con cierre de horizonte 10 años BID (<code>DOC-07</code>: +0.27% vs +5.57% PIB en Costa Rica).</p>
          </div>
        </div>
      </div>

      <div class="card">
        <h2>Catálogo Comparado de los 13 Escenarios del Corpus Documental</h2>
        <div class="toolbar">
          <label>Filtrar por Informe
            <select id="scn-filter-doc"><option value="">Todos los informes con escenarios</option></select>
          </label>
          <button class="btn btn-outline" id="btn-export-scn">Exportar Escenarios CSV</button>
        </div>
        <div class="table-wrap" id="corpus-scenarios-table"></div>
      </div>
    </section>

    <!-- TAB 5: DATA & SURVEYS EXTRACTOR -->
    <section id="tab-data_explorer" class="panel" role="tabpanel">
      <div class="card">
        <h2>Extracción Cuantitativa por Informe Específico y Capacidades de IA</h2>
        <p class="lead">Seleccione la tabla o encuesta extraída para visualizar gráficos comparativos (Costa Rica resaltada en dorado) y exportar directamente en CSV.</p>
        <div class="toolbar">
          <label>Dataset / Informe Específico
            <select id="dataset-selector">
              <option value="indicators">Dataset Maestro de Encuestas e Indicadores (71 registros · CAP-01 a CAP-07)</option>
              <option value="aila_cr">PNUD AILA Costa Rica (marzo 2026) — 24 Indicadores de Expertos (n=36) y Partes Interesadas (n=45) con IC Wilson</option>
              <option value="gii_serie">OMPI Global Innovation Index (2011–2026, v2.1) — Trayectoria de Costa Rica vs CA, ALC, UE-27 y EE. UU.</option>
              <option value="gii_perfil">OMPI GII 2026 — Pilares (2020–2026) y 12 Fortalezas vs 10 Debilidades Verificadas de Costa Rica (p. 169)</option>
              <option value="pisa_cr">OCDE PISA 2018–2025 (Auditado CIOdD) — Costa Rica vs ALC y OCDE-35 + Mundo Digital e IA Generativa</option>
              <option value="ef_epi">EF English Proficiency Index 2020–2026 — Costa Rica (488, −46 pts) vs CA-6, ALC y OCDE + 4 Habilidades</option>
              <option value="eag_cr">OCDE Education at a Glance 2026 — Costa Rica vs Promedio OCDE (Escolaridad, NEET, Gasto y Demografía)</option>
              <option value="wef_hab">WEF Future of Jobs 2027 (Armonizado 2023–2027) — 34 Habilidades: Crecimiento Neto y Escasez ALC vs Global</option>
              <option value="ges_paises">OCDE GES-AI Microdatos (2026, n=71,652) — 62 Países + ALC vs OCDE vs Global (CR #1 ALC: 79.8%)</option>
              <option value="ges_barreras">OCDE GES-AI Microdatos (2026) — Barreras Laborales Q16 (CR Capacitación 37.3% vs OCDE 21.8%)</option>
              <option value="ges_cr">OCDE GES-AI Microdatos (2026) — Radiografía Costa Rica (n=1,000, neff=251.8: Edad, Género, Edu, Ocupación)</option>
              <option value="bid_exp">BID DIA 2026 (DOC-07) — Exposición IA, Informalidad y 3 Escenarios PIB/PTF (17 países)</option>
              <option value="cepal_emp">CEPAL 2026 (DOC-10) — Adopción Empresarial por País, Tamaño y 11 Sectores (17 países)</option>
              <option value="cepal_prosp">CEPAL-ILPES 2026 (DOC-14) — Uso de IA en Prospectiva Pública por País (16 países)</option>
              <option value="cepal_etapas">CEPAL-ILPES 2026 (DOC-14) — 13 Etapas del Ciclo Prospectivo y 10 Barreras</option>
              <option value="wef_lac">WEF Future of Jobs 2027 (DOC-21) — Global vs ALC y 5 Economías Regionales</option>
              <option value="unesco_ed">UNESCO IESALC 2026 (DOC-18) — Gasto Público en Educación Superior % PIB (19 países)</option>
              <option value="bid_types">BID ConnectAmericas (DOC-07 Cuadro 13.1) — Tipos de IA por Tamaño de Empresa (n=1,549)</option>
              <option value="oecd_ai">OECD.AI Index (DOC-17) — Arquitectura de 5 Componentes y 28 Indicadores</option>
            </select>
          </label>
          <label id="wrap-cap-filter">Capacidad IA
            <select id="ind-filter-cap">
              <option value="">Todas (CAP-01 a CAP-07)</option>
              <option value="CAP-01">CAP-01 Agénticas y Técnicas</option>
              <option value="CAP-02">CAP-02 Productividad y Economía</option>
              <option value="CAP-03">CAP-03 Trabajo y Habilidades</option>
              <option value="CAP-04">CAP-04 Adopción Empresarial</option>
              <option value="CAP-05">CAP-05 Gobernanza, Estado y Datos</option>
              <option value="CAP-06">CAP-06 Educación y Evaluación</option>
              <option value="CAP-07">CAP-07 Bienestar, Seguridad y Clima</option>
            </select>
          </label>
          <label id="wrap-geo-filter">Buscar texto / país
            <input type="search" id="data-search" placeholder="Ej. Costa Rica, PyME, agua..." />
          </label>
          <button class="btn btn-gold" id="btn-export-current">Exportar Vista CSV</button>
        </div>

        <div id="data-chart-area" class="card" style="background:#F9FBFF;"></div>
        <div class="table-wrap" id="data-table-area"></div>
      </div>
    </section>

    <!-- TAB 6: KNOWLEDGE LIBRARY (DEFAULT ACTIVE IN REPOSITORY VIEW) -->
    <section id="tab-library" class="panel active" role="tabpanel">
      <div class="card">
        <h2>Biblioteca de Conocimiento (28 Fuentes Catalogadas: 22 PDFs + 6 Acervos Estructurados)</h2>
        <div class="toolbar">
          <label>Buscar en Biblioteca
            <input type="search" id="lib-search" placeholder="Título, institución, tema, Costa Rica..." />
          </label>
          <label>Eje Macro
            <select id="lib-axis"><option value="">Todos los ejes</option></select>
          </label>
          <label>Idioma
            <select id="lib-lang">
              <option value="">Todos</option>
              <option value="es">Español (ES)</option>
              <option value="en">Inglés (EN)</option>
            </select>
          </label>
          <label>Solo con encuestas/datos
            <select id="lib-emp">
              <option value="">Todos</option>
              <option value="Sí">Sí (con datos empíricos)</option>
            </select>
          </label>
        </div>
        <div class="grid-2" id="library-cards"></div>
      </div>
    </section>
  </main>

  <footer>
    <strong>Autoría y filiación: Agustín Gómez Meléndez</strong> · Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica (UCR) ·
    Contenido y datos bajo <strong>Creative Commons Atribución 4.0 Internacional (CC BY 4.0)</strong> · Código fuente bajo <strong>Licencia MIT</strong> ·
    Trazabilidad completa en <code>02_corpus/processed/pages.jsonl</code> y <code>04_analysis/corpus_ia.sqlite</code> · Declaración AID en <code>05_ia_registro/bitacora_uso_ia.md</code>.
  </footer>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>

  <script>
    const DB = {DATA_JS};

    const CAP_META = {{
      "CAP-01": {{ name: "Capacidades técnicas, generativas y agénticas", desc: "Delegación, autonomía (Claude Code/API), razonamiento, Small AI y confiabilidad." }},
      "CAP-02": {{ name: "Productividad, economía y brechas de desarrollo", desc: "Productividad laboral, PTF, simulaciones PIB a 10 años e inversión regional." }},
      "CAP-03": {{ name: "Trabajo, empleo y reconversión de habilidades", desc: "Exposición ocupacional, creación/desplazamiento, salarios y erosión de habilidades." }},
      "CAP-04": {{ name: "Adopción empresarial y transformación organizacional", desc: "Brechas PyME vs grandes empresas, sectores, portafolio de valor y LLMOps." }},
      "CAP-05": {{ name: "Gobernanza, sector público, datos y medición", desc: "AI Act, RIPD, OECD QAF/Index, IA en la sombra, protocolos y soberanía." }},
      "CAP-06": {{ name: "Educación, evaluación del aprendizaje y talento", desc: "Integridad académica, evaluación dialógica, STEM y financiamiento universitario." }},
      "CAP-07": {{ name: "Prospectiva, sociedad, seguridad y sostenibilidad", desc: "Escenarios globales, bienestar, prioridades ciudadanas, riesgos extremos y agua/energía." }}
    }};

    function toast(msg) {{
      const t = document.getElementById("toast");
      t.textContent = msg;
      t.style.display = "block";
      clearTimeout(window.__toastTimer);
      window.__toastTimer = setTimeout(() => t.style.display = "none", 2600);
    }}

    function esc(s) {{
      return String(s ?? "").replace(/[&<>"']/g, m => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[m]));
    }}

    function downloadCSV(filename, headers, rows) {{
      const lines = [headers.join(",")];
      for (const r of rows) {{
        lines.push(headers.map(h => `"${{String(r[h] ?? "").replace(/"/g, '""')}}"`).join(","));
      }}
      const blob = new Blob(["\\uFEFF" + lines.join("\\n")], {{ type: "text/csv;charset=utf-8;" }});
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = filename;
      a.click();
      toast("Exportado: " + filename);
    }}

    // ---------------- TABS ----------------
    document.querySelectorAll(".tab-btn").forEach(btn => {{
      btn.addEventListener("click", () => {{
        document.querySelectorAll(".tab-btn").forEach(b => b.setAttribute("aria-selected", "false"));
        document.querySelectorAll("section.panel").forEach(p => p.classList.remove("active"));
        btn.setAttribute("aria-selected", "true");
        document.getElementById("tab-" + btn.dataset.tab).classList.add("active");
      }});
    }});

    // ---------------- TAB 1: OVERVIEW ----------------
    function renderOverview() {{
      const t = DB.manifest_totals;
      const kpis = [
        {{ label: "Corpus + Acervos", num: DB.catalog.length + " fuentes", sub: "22 PDFs + PISA, EAG, EF EPI, WEF + GES-AI (n=71,652)", cls: "" }},
        {{ label: "Costa Rica GES-AI (Q2)", num: "79.8%", sub: "#1 ALC en uso GenAI (53.2% laboral; neff=251.8)", cls: "gold" }},
        {{ label: "PISA 2025 · EF EPI 2026", num: "387,1 · 488", sub: "Mat. PISA (−78,4 vs OCDE) · Inglés (−46 pts en 2 años)", cls: "gold" }},
        {{ label: "Indicadores Maestros", num: DB.indicators.length, sub: "+ 14 tablas multipaís (PISA, EAG, EF, WEF, GES-AI, BID, CEPAL)", cls: "ok" }},
        {{ label: "Escenarios Comparados", num: DB.scenarios_corpus.length + DB.scenarios_alc_cr.length, sub: "13 corpus + 4 ALC/CR + 2 externos frontera", cls: "gold" }},
        {{ label: "Potencial PIB Costa Rica", num: "+5.57%", sub: "vs +0.27% en inercia (BID 10 años, DOC-07)", cls: "ok" }}
      ];
      document.getElementById("kpi-cards").innerHTML = kpis.map(k =>
        `<div class="kpi ${{k.cls}}"><div class="label">${{k.label}}</div><div class="num">${{k.num}}</div><div class="sub">${{k.sub}}</div></div>`
      ).join("");

      const crBars = [
        {{ label: "Uso GenAI Adultos CR (GES-AI #1 ALC)", val: 79.8, max: 100, cls: "cr", txt: "79.8%" }},
        {{ label: "Uso Laboral IA Ocupados CR (GES-AI)", val: 53.2, max: 100, cls: "ok", txt: "53.2%" }},
        {{ label: "Barrera Capacitación CR vs 21.8% OCDE", val: 37.3, max: 100, cls: "danger", txt: "37.3%" }},
        {{ label: "Formalidad laboral CR (vs 44.5% ALC)", val: 75.1, max: 100, cls: "ok", txt: "75.1%" }},
        {{ label: "Adopción IA Grandes Empresas CR (DOC-10)", val: 33.0, max: 60, cls: "", txt: "33.0%" }},
        {{ label: "Adopción IA Pequeñas Empresas CR (DOC-10)", val: 8.1, max: 60, cls: "danger", txt: "8.1%" }},
        {{ label: "IA Prospectiva Pública CR (vs 41.8% ALC)", val: 33.3, max: 70, cls: "danger", txt: "33.3%" }},
        {{ label: "Gasto Ed. Superior % PIB CR (4.º ALC)", val: 1.27, max: 2.0, cls: "ok", txt: "1.27%" }}
      ];
      document.getElementById("cr-snapshot-bars").innerHTML = crBars.map(b => `
        <div class="bar-row">
          <div>${{esc(b.label)}}</div>
          <div class="bar-track"><div class="bar-fill ${{b.cls}}" style="width:${{Math.min(100, (b.val/b.max)*100).toFixed(1)}}%"></div></div>
          <div style="text-align:right; font-weight:800;">${{b.txt}}</div>
        </div>
      `).join("");

      const bridges = [...DB.topics_matrix]
        .sort((a, b) => Number(b.amplitud_temas_sustantivos_ge2) - Number(a.amplitud_temas_sustantivos_ge2))
        .slice(0, 8);
      document.getElementById("bridge-docs-bars").innerHTML = bridges.map(d => {{
        const n = Number(d.amplitud_temas_sustantivos_ge2);
        return `<div class="bar-row">
          <div title="${{esc(d.title)}}"><strong>${{d.document_id}}</strong> ${{esc(d.title.slice(0, 26))}}…</div>
          <div class="bar-track"><div class="bar-fill ${{n>=9?'cr':''}}" style="width:${{(n/14*100).toFixed(1)}}%"></div></div>
          <div style="text-align:right; font-weight:800;">${{n}} / 14</div>
        </div>`;
      }}).join("");

      document.getElementById("cap-summary-cards").innerHTML = Object.entries(CAP_META).map(([id, m]) => {{
        const indC = DB.indicators.filter(i => i.ai_capability_dim === id).length;
        const stC = DB.subthemes_unification.filter(s => s.dimension_capacidad_IA === id).length;
        return `<div class="card" style="margin-bottom:0; border-left:4px solid var(--navy);">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="badge-gold">${{id}}</span>
            <span style="font-size:0.78rem; color:var(--muted); font-weight:700;">${{indC}} indicadores · ${{stC}} temas</span>
          </div>
          <h3 style="margin-top:8px;">${{esc(m.name)}}</h3>
          <p style="font-size:0.82rem; color:var(--muted); margin:0;">${{esc(m.desc)}}</p>
        </div>`;
      }}).join("");
    }}

    // ---------------- TAB 2: SEPARATED THEMES & UNIFIER ----------------
    const selectedST = new Set(["ST-01", "ST-10", "ST-13", "ST-28"]);
    const savedCriteria = [
      {{ name: "Brecha PyME y Transformación Productiva CR", ids: ["ST-03", "ST-05", "ST-10", "ST-28"] }},
      {{ name: "Riesgo Agéntico, Ciberseguridad y Soberanía", ids: ["ST-01", "ST-17", "ST-18", "ST-19", "ST-27"] }},
      {{ name: "Talento Joven, Evaluación y Erosión de Habilidades", ids: ["ST-09", "ST-20", "ST-21", "ST-22", "ST-23"] }}
    ];

    function initThemesTab() {{
      const ejes = [...new Set(DB.subthemes_unification.map(s => s.eje_prospectivo_sugerido))];
      const caps = [...new Set(DB.subthemes_unification.map(s => s.dimension_capacidad_IA))].sort();
      document.getElementById("st-filter-eje").innerHTML += ejes.map(e => `<option value="${{esc(e)}}">${{esc(e)}}</option>`).join("");
      document.getElementById("st-filter-cap").innerHTML += caps.map(c => `<option value="${{c}}">${{c}} · ${{esc(CAP_META[c]?.name || c)}}</option>`).join("");

      document.getElementById("st-filter-eje").addEventListener("change", renderSubthemeChips);
      document.getElementById("st-filter-cap").addEventListener("change", renderSubthemeChips);
      document.getElementById("btn-clear-st").addEventListener("click", () => {{ selectedST.clear(); renderSubthemeChips(); renderUnifierResults(); }});
      document.getElementById("btn-save-criterion").addEventListener("click", () => {{
        const nm = document.getElementById("custom-criterion-name").value.trim();
        if (!nm || selectedST.size === 0) return toast("Ingrese un nombre y seleccione al menos 1 tema separado.");
        savedCriteria.push({{ name: nm, ids: [...selectedST].sort() }});
        renderSavedCriteria();
        toast("Criterio guardado: " + nm);
      }});
      document.getElementById("btn-export-unif").addEventListener("click", () => {{
        const rows = [];
        for (const c of savedCriteria) {{
          for (const sid of c.ids) {{
            const meta = DB.subthemes_unification.find(s => s.subtheme_id === sid) || {{}};
            rows.push({{
              criterio_unificado: c.name,
              subtheme_id: sid,
              subtheme_name: meta.subtheme_name || "",
              dimension_capacidad_IA: meta.dimension_capacidad_IA || "",
              eje_prospectivo: meta.eje_prospectivo_sugerido || "",
              fuentes_sustantivas_ge2: meta.lista_fuentes_ge2 || ""
            }});
          }}
        }}
        downloadCSV("criterios_unificados_usuario.csv",
          ["criterio_unificado","subtheme_id","subtheme_name","dimension_capacidad_IA","eje_prospectivo","fuentes_sustantivas_ge2"], rows);
      }});

      renderSubthemeChips();
      renderUnifierResults();
      renderSavedCriteria();
      renderCoocHeatmap();
    }}

    function renderSubthemeChips() {{
      const fe = document.getElementById("st-filter-eje").value;
      const fc = document.getElementById("st-filter-cap").value;
      const items = DB.subthemes_unification.filter(s => (!fe || s.eje_prospectivo_sugerido === fe) && (!fc || s.dimension_capacidad_IA === fc));
      const box = document.getElementById("subtheme-chips");
      box.innerHTML = items.map(s => {{
        const chk = selectedST.has(s.subtheme_id);
        return `<label class="chip-item ${{chk ? 'checked' : ''}}">
          <input type="checkbox" value="${{s.subtheme_id}}" ${{chk ? 'checked' : ''}} />
          <div>
            <div><strong>${{s.subtheme_id}}</strong> ${{esc(s.subtheme_name)}}</div>
            <div style="font-size:0.74rem; color:var(--muted);">
              <span class="pill">${{s.dimension_capacidad_IA}}</span>
              <span class="pill gold">${{s.fuentes_sustantivas_ge2_n}} fuentes</span>
              ${{esc(s.eje_prospectivo_sugerido)}}
            </div>
          </div>
        </label>`;
      }}).join("");
      box.querySelectorAll("input[type='checkbox']").forEach(cb => {{
        cb.addEventListener("change", () => {{
          if (cb.checked) selectedST.add(cb.value); else selectedST.delete(cb.value);
          cb.closest(".chip-item").classList.toggle("checked", cb.checked);
          renderUnifierResults();
        }});
      }});
    }}

    function renderUnifierResults() {{
      document.getElementById("sel-st-count").textContent = selectedST.size;
      const resBox = document.getElementById("unifier-results");
      if (selectedST.size === 0) {{
        resBox.innerHTML = `<p style="color:var(--muted); font-size:0.85rem;">Marque uno o más temas separados arriba para ver qué informes del corpus y referentes externos los articulan.</p>`;
        return;
      }}
      const ids = [...selectedST];
      const ranked = DB.subthemes_matrix.map(r => {{
        let sum = 0, hits = 0, detail = [];
        for (const id of ids) {{
          const v = Number(r[id] || 0);
          sum += v;
          if (v >= 2) {{ hits++; detail.push(`${{id}}:${{v}}`); }}
        }}
        return {{ ...r, sum, hits, detail }};
      }}).filter(r => r.hits > 0).sort((a, b) => b.hits - a.hits || b.sum - a.sum).slice(0, 10);

      if (!ranked.length) {{
        resBox.innerHTML = `<p style="color:var(--muted);">Ninguna fuente alcanzó puntaje sustantivo (≥2) en los temas seleccionados.</p>`;
        return;
      }}
      resBox.innerHTML = ranked.map(r => `
        <div style="padding:8px 0; border-bottom:1px solid var(--border); font-size:0.83rem;">
          <div style="display:flex; justify-content:space-between; gap:8px;">
            <strong>${{r.source_id}} · ${{esc(r.title.slice(0, 62))}}${{r.title.length>62?'…':''}}</strong>
            <span class="pill ${{r.hits===ids.length?'ok':'gold'}}">${{r.hits}}/${{ids.length}} temas</span>
          </div>
          <div style="font-size:0.76rem; color:var(--muted); margin-top:2px;">Puntajes ≥2: ${{r.detail.join(" · ")}}</div>
        </div>
      `).join("");
    }}

    function renderSavedCriteria() {{
      const box = document.getElementById("saved-criteria-list");
      box.innerHTML = savedCriteria.map((c, idx) => `
        <div style="padding:9px; border:1px solid var(--border); border-radius:8px; background:#fff; margin-bottom:8px;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
            <strong style="font-size:0.86rem; color:var(--navy-dark);">${{esc(c.name)}}</strong>
            <div>
              <button class="btn btn-outline btn-sm" onclick="loadCriterion(${{idx}})">Cargar</button>
              <button class="btn btn-outline btn-sm" onclick="delCriterion(${{idx}})">×</button>
            </div>
          </div>
          <div style="margin-top:4px;">${{c.ids.map(id => `<span class="pill">${{id}}</span>`).join("")}}</div>
        </div>
      `).join("");
    }}
    window.loadCriterion = function(idx) {{
      selectedST.clear();
      savedCriteria[idx].ids.forEach(id => selectedST.add(id));
      document.getElementById("custom-criterion-name").value = savedCriteria[idx].name;
      renderSubthemeChips();
      renderUnifierResults();
    }};
    window.delCriterion = function(idx) {{
      savedCriteria.splice(idx, 1);
      renderSavedCriteria();
    }};

    function renderCoocHeatmap() {{
      const codes = DB.cooccurrence.map(r => r.topic_id);
      const names = Object.fromEntries(DB.cooccurrence.map(r => [r.topic_id, r.topic_name]));
      let html = `<table><thead><tr><th>Tópico</th>${{codes.map(c => `<th class="num" title="${{esc(names[c])}}">${{c}}</th>`).join("")}}</tr></thead><tbody>`;
      for (const r of DB.cooccurrence) {{
        html += `<tr><th style="white-space:nowrap;">${{r.topic_id}} · ${{esc(r.topic_name.slice(0,24))}}</th>`;
        for (const c of codes) {{
          const v = Number(r[c] || 0);
          const alpha = r.topic_id === c ? 0.14 : Math.min(0.88, v / 12);
          const bg = r.topic_id === c ? `rgba(251,185,44,0.35)` : (v > 0 ? `rgba(13,57,150,${{alpha.toFixed(2)}})` : "#fff");
          const color = (r.topic_id !== c && alpha > 0.45) ? "#fff" : "#10203A";
          html += `<td class="heat-cell" style="background:${{bg}}; color:${{color}};" onclick="showCooc('${{r.topic_id}}','${{c}}')">${{v}}</td>`;
        }}
        html += `</tr>`;
      }}
      html += `</tbody></table>`;
      document.getElementById("cooc-heatmap").innerHTML = html;
    }}
    window.showCooc = function(t1, t2) {{
      const col1 = Object.keys(DB.topics_matrix[0]).find(k => k.startsWith(t1 + "_"));
      const col2 = Object.keys(DB.topics_matrix[0]).find(k => k.startsWith(t2 + "_"));
      const docs = DB.topics_matrix.filter(r => Number(r[col1]) >= 2 && Number(r[col2]) >= 2);
      const n1 = DB.cooccurrence.find(r => r.topic_id === t1).topic_name;
      const n2 = DB.cooccurrence.find(r => r.topic_id === t2).topic_name;
      document.getElementById("cooc-detail").innerHTML =
        `Cruce <strong>${{t1}} (${{esc(n1)}})</strong> ↔ <strong>${{t2}} (${{esc(n2)}})</strong>: ` +
        `<strong>${{docs.length}} informes</strong> → ` +
        docs.map(d => `<span class="pill gold" title="${{esc(d.title)}}">${{d.document_id}}</span>`).join("");
    }};

    // ---------------- TAB 3: ALC & COSTA RICA SCENARIOS ----------------
    let activeAlcIdx = 0;
    function initAlcScenarios() {{
      const grid = document.getElementById("alc-matrix-2x2");
      // Order: top-left (X-/Y+ = ESC-2), top-right (X+/Y+ = ESC-1), bottom-left (X-/Y- = ESC-4), bottom-right (X+/Y- = ESC-3)
      const order = [1, 0, 3, 2];
      const clsMap = {{ 0: "q1", 1: "q2", 2: "q3", 3: "q4" }};
      grid.innerHTML = order.map(i => {{
        const s = DB.scenarios_alc_cr[i];
        return `<div class="quad ${{clsMap[i]}} ${{i===activeAlcIdx?'selected':''}}" data-idx="${{i}}">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
            <span class="badge-gold">${{s.scenario_id}} · ${{s.cuadrante}}</span>
            <span class="pill">${{s.horizontes_clave}}</span>
          </div>
          <h3 style="margin:8px 0 6px; font-size:1.05rem;">${{esc(s.nombre_escenario)}}</h3>
          <p style="font-size:0.82rem; color:var(--muted); margin:0 0 8px;">${{esc(s.impacto_especifico_costa_rica.slice(0, 175))}}…</p>
          <div style="font-size:0.75rem; font-weight:700; color:var(--navy);">Referentes: ${{esc(s.referentes_globales_cruzados.slice(0, 90))}}…</div>
        </div>`;
      }}).join("");

      grid.querySelectorAll(".quad").forEach(q => {{
        q.addEventListener("click", () => {{
          activeAlcIdx = Number(q.dataset.idx);
          grid.querySelectorAll(".quad").forEach(x => x.classList.remove("selected"));
          q.classList.add("selected");
          renderAlcScenarioDetail(activeAlcIdx);
        }});
      }});
      renderAlcScenarioDetail(0);

      document.getElementById("sim-x").addEventListener("input", updateSimulator);
      document.getElementById("sim-y").addEventListener("input", updateSimulator);
      updateSimulator();
    }}

    function renderAlcScenarioDetail(idx) {{
      const s = DB.scenarios_alc_cr[idx];
      document.getElementById("alc-scenario-detail").innerHTML = `
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
          <h3 style="margin:0; font-size:1.15rem; color:var(--navy-dark);">${{s.scenario_id}} · ${{esc(s.nombre_escenario)}} (${{s.cuadrante}})</h3>
          <span class="pill gold">Horizontes: ${{esc(s.horizontes_clave)}}</span>
        </div>
        <div class="grid-2" style="margin-bottom:8px;">
          <div>
            <p><strong>Eje Global (X):</strong> ${{esc(s.eje_x_modelos_global)}}</p>
            <p><strong>Eje Regional/Local (Y):</strong> ${{esc(s.eje_y_apropiacion_alc_cr)}}</p>
            <p><strong>Referentes cruzados:</strong> ${{esc(s.referentes_globales_cruzados)}}</p>
            <p><strong>Evidencia ancla del corpus:</strong> ${{esc(s.evidencia_corpus_ancla)}}</p>
          </div>
          <div>
            <p><strong>Impacto en América Latina:</strong> ${{esc(s.impacto_esperado_alc)}}</p>
            <p><strong>Impacto específico en Costa Rica:</strong> ${{esc(s.impacto_especifico_costa_rica)}}</p>
            <p><strong>Capacidades IA dominantes:</strong> ${{esc(s.capacidades_ia_dominantes)}}</p>
          </div>
        </div>
        <div class="grid-2" style="margin-bottom:0;">
          <div style="background:#fff; padding:12px; border-radius:8px; border:1px solid var(--border);">
            <strong style="color:var(--warn);">🔔 Señales Tempranas de Monitoreo:</strong>
            <p style="font-size:0.84rem; margin:6px 0 0;">${{esc(s.senales_tempranas_monitoreo)}}</p>
          </div>
          <div style="background:#fff; padding:12px; border-radius:8px; border:1px solid var(--border);">
            <strong style="color:var(--ok);">🧭 Palancas de Política Prioritarias:</strong>
            <p style="font-size:0.84rem; margin:6px 0 0;">${{esc(s.palancas_politica_prioritarias)}}</p>
          </div>
        </div>
      `;
    }}

    function updateSimulator() {{
      const x = Number(document.getElementById("sim-x").value);
      const y = Number(document.getElementById("sim-y").value);
      document.getElementById("lbl-x").textContent = x >= 20 ? "X+ Gobernanza / Plan A (" + x + ")" : (x <= -20 ? "X− Aceleración / Carrera (" + x + ")" : "Transición (" + x + ")");
      document.getElementById("lbl-y").textContent = y >= 20 ? "Y+ Alta Apropiación (" + y + ")" : (y <= -20 ? "Y− Inercia / Sombra (" + y + ")" : "Intermedia (" + y + ")");

      let idx = 0;
      if (x >= 0 && y >= 0) idx = 0;
      else if (x < 0 && y >= 0) idx = 1;
      else if (x >= 0 && y < 0) idx = 2;
      else idx = 3;

      const s = DB.scenarios_alc_cr[idx];
      // Illustrative interpolation strictly bounded by BID Cuadro 2.2 (DOC-07): CR 0.27% to 5.57% GDP; ALC 0.25% to 5.13%
      const wY = (y + 100) / 200; // 0..1
      const stabilityFactor = 0.72 + 0.28 * ((x + 100) / 200);
      const crGdp = (0.27 + (5.57 - 0.27) * Math.pow(wY, 1.35) * stabilityFactor).toFixed(2);
      const alcGdp = (0.25 + (5.13 - 0.25) * Math.pow(wY, 1.35) * stabilityFactor).toFixed(2);
      const crPtf = (0.14 + (2.85 - 0.14) * Math.pow(wY, 1.35) * stabilityFactor).toFixed(2);

      document.getElementById("sim-output").innerHTML = `
        <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap:12px; margin-top:8px;">
          <div style="background:#fff; padding:12px; border-radius:10px; border:1px solid var(--border);">
            <div style="font-size:0.75rem; color:var(--muted); font-weight:700; text-transform:uppercase;">Escenario Activado</div>
            <div style="font-size:1rem; font-weight:800; color:var(--navy-dark); margin-top:4px;">${{s.scenario_id}}: ${{esc(s.nombre_escenario)}}</div>
            <div style="font-size:0.78rem; color:var(--muted); margin-top:2px;">Cuadrante ${{s.cuadrante}} · ${{s.horizontes_clave}}</div>
          </div>
          <div style="background:#fff; padding:12px; border-radius:10px; border:1px solid var(--border);">
            <div style="font-size:0.75rem; color:var(--muted); font-weight:700; text-transform:uppercase;">Corredor PIB 10 años · Costa Rica*</div>
            <div style="font-size:1.35rem; font-weight:800; color:var(--ok); margin-top:2px;">+${{crGdp}}% <span style="font-size:0.8rem; color:var(--muted);">(PTF +${{crPtf}}%)</span></div>
            <div style="font-size:0.73rem; color:var(--muted);">*Interpolación ilustrativa dentro del rango BID Cuadro 2.2 (0.27%–5.57%).</div>
          </div>
          <div style="background:#fff; padding:12px; border-radius:10px; border:1px solid var(--border);">
            <div style="font-size:0.75rem; color:var(--muted); font-weight:700; text-transform:uppercase;">Corredor PIB 10 años · Promedio ALC*</div>
            <div style="font-size:1.35rem; font-weight:800; color:var(--navy); margin-top:2px;">+${{alcGdp}}%</div>
            <div style="font-size:0.73rem; color:var(--muted);">*Dentro del rango BID Cuadro 2.2 (0.25%–5.13%).</div>
          </div>
        </div>
      `;
    }}

    // ---------------- TAB 4: GLOBAL SCENARIOS ----------------
    function initGlobalScenarios() {{
      document.getElementById("external-sources-cards").innerHTML = DB.external_sources.map(e => `
        <div class="card" style="margin-bottom:0; border-top:4px solid ${{e.external_id==='EXT-01'?'var(--danger)':'var(--ok)'}};">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="badge-gold">${{e.external_id}} · ${{e.horizon}}</span>
            <a href="${{e.url}}" target="_blank" rel="noopener noreferrer" style="font-size:0.82rem; font-weight:700;">${{e.url}} ↗</a>
          </div>
          <h3 style="margin-top:8px;">${{esc(e.title)}}</h3>
          <p style="font-size:0.83rem; color:var(--muted); margin:0 0 10px;">${{esc(e.core_premise)}}</p>
          <strong style="font-size:0.82rem;">Hitos de capacidades de modelos:</strong>
          <ul style="font-size:0.82rem; margin:4px 0 10px; padding-left:18px;">
            ${{e.model_capability_milestones.map(m => `<li>${{esc(m)}}</li>`).join("")}}
          </ul>
          <strong style="font-size:0.82rem;">Ramificaciones:</strong>
          <ul style="font-size:0.82rem; margin:4px 0 10px; padding-left:18px;">
            ${{e.branches.map(b => `<li><strong>${{esc(b.branch)}}:</strong> ${{esc(b.summary)}}</li>`).join("")}}
          </ul>
          <div style="background:var(--ice); padding:10px; border-radius:8px; font-size:0.82rem;">
            <strong>Puente ALC / Costa Rica:</strong> ${{esc(e.relevance_for_alc_cr)}}
          </div>
        </div>
      `).join("");

      const docs = [...new Set(DB.scenarios_corpus.map(s => s.document_id + " · " + s.source_short))];
      const sel = document.getElementById("scn-filter-doc");
      sel.innerHTML += docs.map(d => `<option value="${{d.split(' ')[0]}}">${{esc(d)}}</option>`).join("");
      sel.addEventListener("change", renderCorpusScenarios);
      document.getElementById("btn-export-scn").addEventListener("click", () => {{
        downloadCSV("escenarios_corpus.csv", Object.keys(DB.scenarios_corpus[0]), DB.scenarios_corpus);
      }});
      renderCorpusScenarios();
    }}

    function renderCorpusScenarios() {{
      const fd = document.getElementById("scn-filter-doc").value;
      const rows = DB.scenarios_corpus.filter(r => !fd || r.document_id === fd);
      document.getElementById("corpus-scenarios-table").innerHTML = `<table>
        <thead><tr><th>ID</th><th>Fuente</th><th>Escenario</th><th>Tipo</th><th>Horizonte</th><th>Estado / Prob.</th><th>Señal / Resultado Cuantitativo</th><th>Págs.</th></tr></thead>
        <tbody>${{rows.map(r => `<tr>
          <td><strong>${{r.scenario_id}}</strong></td>
          <td><span class="pill">${{r.document_id}}</span><br/><small>${{esc(r.source_short)}}</small></td>
          <td><strong>${{esc(r.scenario_name)}}</strong></td>
          <td>${{esc(r.scenario_type)}}</td>
          <td>${{esc(r.horizon)}}</td>
          <td>${{esc(r.probability_or_status)}}</td>
          <td>${{esc(r.key_quant_or_signal)}}</td>
          <td style="white-space:nowrap;">${{esc(r.page_ref)}}</td>
        </tr>`).join("")}}</tbody>
      </table>`;
    }}

    // ---------------- TAB 5: DATA & SURVEYS EXPLORER ----------------
    let currentExportData = {{ name: "indicadores.csv", headers: [], rows: [] }};

    function initDataExplorer() {{
      document.getElementById("dataset-selector").addEventListener("change", renderDataExplorer);
      document.getElementById("ind-filter-cap").addEventListener("change", renderDataExplorer);
      document.getElementById("data-search").addEventListener("input", renderDataExplorer);
      document.getElementById("btn-export-current").addEventListener("click", () => {{
        downloadCSV(currentExportData.name, currentExportData.headers, currentExportData.rows);
      }});
      renderDataExplorer();
    }}

    function renderBarsGeneric(title, items, maxVal, unit) {{
      return `<h3 style="margin:0 0 10px;">${{esc(title)}}</h3>` + items.map(it => `
        <div class="bar-row">
          <div>${{esc(it.label)}}</div>
          <div class="bar-track"><div class="bar-fill ${{it.cls||''}}" style="width:${{Math.min(100, (it.val/maxVal)*100).toFixed(1)}}%"></div></div>
          <div style="text-align:right; font-weight:800;">${{it.val}}${{unit}}</div>
        </div>
      `).join("");
    }}

    function renderDataExplorer() {{
      const ds = document.getElementById("dataset-selector").value;
      const cap = document.getElementById("ind-filter-cap").value;
      const q = document.getElementById("data-search").value.trim().toLowerCase();
      document.getElementById("wrap-cap-filter").style.display = ds === "indicators" ? "flex" : "none";

      const chartBox = document.getElementById("data-chart-area");
      const tableBox = document.getElementById("data-table-area");

      if (ds === "indicators") {{
        const rows = DB.indicators.filter(r =>
          (!cap || r.ai_capability_dim === cap) &&
          (!q || Object.values(r).join(" ").toLowerCase().includes(q))
        );
        currentExportData = {{ name: "datos_encuestas_e_indicadores_ia.csv", headers: Object.keys(DB.indicators[0]), rows }};
        const counts = Object.keys(CAP_META).map(c => ({{
          label: c + " · " + CAP_META[c].name.slice(0, 26),
          val: rows.filter(r => r.ai_capability_dim === c).length,
          cls: c === cap ? "cr" : ""
        }}));
        chartBox.innerHTML = renderBarsGeneric("Indicadores filtrados por Dimensión de Capacidad IA (" + rows.length + " registros)", counts, Math.max(8, ...counts.map(c=>c.val)), "");
        tableBox.innerHTML = `<table><thead><tr><th>ID</th><th>Cap.</th><th>Fuente</th><th>Indicador y Valor Verificado</th><th>Unidad / n</th><th>Geografía</th><th>Tipo</th><th>Pág.</th></tr></thead>
          <tbody>${{rows.map(r => `<tr class="${{r.geography.toLowerCase().includes('costa rica')?'highlight-cr':''}}">
            <td><strong>${{r.indicator_id}}</strong></td>
            <td><span class="badge-gold">${{r.ai_capability_dim}}</span></td>
            <td><strong>${{r.document_id}}</strong><br/><small>${{esc(r.source_short)}}</small></td>
            <td><strong>${{esc(r.indicator_name)}}</strong><br/><span style="color:var(--navy);">${{esc(r.value_text)}}</span><br/><small style="color:var(--muted);">${{esc(r.comparability_note)}}</small></td>
            <td>${{esc(r.unit)}}<br/><small>n=${{esc(r.sample_size_n)}}</small></td>
            <td>${{esc(r.geography)}}</td>
            <td><span class="pill">${{esc(r.epistemic_type)}}</span></td>
            <td style="white-space:nowrap;">p.${{r.pdf_page_index}} (impr. ${{esc(r.printed_page_label)}})</td>
          </tr>`).join("")}}</tbody></table>`;
      }} else if (ds === "aila_cr") {{
        const rows = DB.aila_cr.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_aila_cr_2026.csv", headers: Object.keys(DB.aila_cr[0]), rows }};
        const top12 = [...rows].sort((a,b) => Number(b.porcentaje) - Number(a.porcentaje)).slice(0, 12);
        chartBox.innerHTML = renderBarsGeneric("PNUD AILA Costa Rica (marzo 2026) — Principales Déficits Reportados por Personas Expertas y Partes Interesadas (%)",
          top12.map(r => ({{ label: r.indicador.slice(0, 48) + ` (${{r.conteo_k}}/${{r.respondientes_n}})`, val: Number(r.porcentaje), cls: Number(r.porcentaje)>=70?"danger":"cr" }})), 100, "%") +
          `<div style="font-size:0.75rem; color:var(--muted); margin-top:6px;">Advertencia: encuesta intencional no probabilística (n=36 expertos + n=45 partes interesadas). IC 95 % Wilson de referencia sobre el panel consultado. Barrera #1 PyME: falta de habilidades (66,7 %); factores de confianza: privacidad (73,3 %), seguridad (71,1 %) y transparencia (71,1 %).</div>`;
        tableBox.innerHTML = buildGenericTable(rows, ["id_aila","dimension","encuesta_submuestra","indicador","conteo_k","respondientes_n","porcentaje","ic95_wilson_inf","ic95_wilson_sup"],
          ["ID","Dimensión","Submuestra","Indicador","k","n","%","IC95 Inf","IC95 Sup"]);
      }} else if (ds === "gii_serie") {{
        const rows = DB.gii_serie.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_gii_2011_2026_cr.csv", headers: Object.keys(DB.gii_serie[0]), rows }};
        chartBox.innerHTML = renderBarsGeneric("OMPI Global Innovation Index (2011–2026) — Rango Percentil de Costa Rica (estimación propia 1−(r−1)/(N−1))",
          rows.map(r => ({{ label: `${{r.edicion}} (Puesto ${{r.cr_rango}}/${{r.economias_N}} · ALC ${{r.cr_pos_alc}})`, val: Number(r.cr_percentil), cls: Number(r.edicion)>=2022?"danger":"cr" }})), 100, " pct") +
          `<div style="font-size:0.75rem; color:var(--muted); margin-top:6px;">Regla GII: COMPARABILIDAD = limitada entre Período I (2011–2017) y Período II (2022–2026) por revisión metodológica 2022. IC de rango JRC 2026: [63, 75]. Medianas de grupo excluyen a Costa Rica; referencia europea = UE-27 constante.</div>`;
        tableBox.innerHTML = buildGenericTable(rows, ["edicion","economias_N","cr_rango","cr_percentil","cr_rango_insumos","cr_rango_productos","cr_pos_ca","cr_pos_alc","mediana_pct_alc_sin_cr","mediana_pct_ue27","cr_pct_de_usa","ic_rango_jrc"],
          ["Edición","N","Rango CR","Percentil","Insumos","Productos","CA","ALC","Med. ALC","Med. UE-27","% EE. UU.","IC JRC"]);
      }} else if (ds === "gii_perfil") {{
        const rows = DB.gii_perfil.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_gii_2026_pilares_perfil_cr.csv", headers: Object.keys(DB.gii_perfil[0]), rows }};
        const p26 = DB.gii_perfil.filter(r => r.tipo_registro === "Pilar GII" && r.edicion === "2026");
        chartBox.innerHTML = renderBarsGeneric("OMPI GII 2026 — Posición de Costa Rica en los 7 Pilares (de 139 economías · menor rango = mejor desempeño)",
          p26.map(r => ({{ label: r.indicador, val: Number(r.rango), cls: Number(r.rango)<=50?"ok":(Number(r.rango)>=85?"danger":"cr") }})), 139, "°") +
          `<div style="font-size:0.75rem; color:var(--muted); margin-top:6px;">Contraste dual 2026 (p. 169): Sofisticación empresarial (#40) e IED greenfield high-tech (#1 mundial) frente a Capital humano e investigación (#95), graduados STEM (#99) y vínculo universidad-industria (#96).</div>`;
        tableBox.innerHTML = buildGenericTable(rows, ["tipo_registro","edicion","codigo","indicador","valor","rango","clasificacion","nota"],
          ["Tipo","Edición","Cód.","Indicador / Pilar","Valor","Rango","Clasificación","Referencia"]);
      }} else if (ds === "pisa_cr") {{
        const rows = DB.pisa_cr_alc.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_pisa_2018_2025_cr_alc.csv", headers: Object.keys(DB.pisa_cr_alc[0]), rows }};
        const math25 = DB.pisa_cr_alc.filter(r => r.ciclo === "2025" && r.dominio_cod === "MATH").sort((a,b) => Number(b.media) - Number(a.media));
        chartBox.innerHTML = renderBarsGeneric("OCDE PISA 2025 — Matemática (Costa Rica vs Pares ALC y OCDE-35 · Media con IC 95 % BRR-Fay)",
          math25.map(r => ({{ label: r.pais + (r.ic95_inf ? ` [${{r.ic95_inf}}; ${{r.ic95_sup}}]` : ""), val: Number(r.media), cls: r.pais_iso==="CRI"?"cr":(r.pais_iso==="OCDE-35"?"ok":"") }})), 520, " pts") +
          `<div style="font-size:0.75rem; color:var(--muted); margin-top:6px;">Nota: En PISA 2025 Costa Rica también obtuvo 452 vs 500 en Mundo Digital y 50,06 % vs 45,52 % en uso semanal/diario de IA generativa (descriptivo sin EE covarianza). Sin datos ESCS post-2018 y sin aplicación del módulo FLA de inglés.</div>`;
        tableBox.innerHTML = buildGenericTable(rows, ["ciclo","pais","dominio","media","ee","ic95_inf","ic95_sup","pct_bajo_L2","pct_L2_mas","pct_L5_6","coverage_index_3_pct"],
          ["Ciclo","País","Dominio","Media","EE","IC95 Inf","IC95 Sup","% Bajo L2","% L2+","% L5–6","CI3 %"]);
      }} else if (ds === "ef_epi") {{
        const rows = DB.ef_epi_cr_alc.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_ef_epi_2020_2026_cr_alc_ocde.csv", headers: Object.keys(DB.ef_epi_cr_alc[0]), rows }};
        const sorted = [...rows].filter(r => r.puntaje_2026 !== "").sort((a,b) => Number(b.puntaje_2026) - Number(a.puntaje_2026));
        chartBox.innerHTML = renderBarsGeneric("EF EPI 2026 (Escala homogénea 1–800) — Costa Rica (488, −46 pts vs 2024) frente a Pares ALC y OCDE",
          sorted.map(r => ({{ label: r.pais + " (" + r.cambio_2024_2026 + " vs 2024)", val: Number(r.puntaje_2026), cls: r.iso3==="CRI"?"cr":(r.grupo.includes("OCDE Europa")?"ok":"") }})), 660, " pts") +
          `<div style="font-size:0.75rem; color:var(--muted); margin-top:6px;">Advertencia: prueba en línea autoseleccionada EF SET (sin IC muestral). En Costa Rica: Heredia = 562, San José = 542, Listening = 466 y brecha de género = 40 pts (3.ª mayor del mundo).</div>`;
        tableBox.innerHTML = buildGenericTable(sorted, ["pais","grupo","puntaje_2020","puntaje_2024","puntaje_2025","puntaje_2026","cambio_2024_2026","banda_2026","rank_panel94_2026","reading_2026","listening_2026","speaking_2026","writing_2026"],
          ["País","Grupo","2020","2024","2025","2026","Δ 24–26","Banda","Rank P94","Read","Listen","Speak","Write"]);
      }} else if (ds === "eag_cr") {{
        const rows = DB.eag_cr_ocde.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_eag_2026_cr_ocde.csv", headers: Object.keys(DB.eag_cr_ocde[0]), rows }};
        const pctRows = rows.filter(r => r.unidad === "%");
        chartBox.innerHTML = renderBarsGeneric("OCDE Education at a Glance 2026 — Indicadores Clave de Costa Rica (%) frente a Referencia OCDE",
          pctRows.map(r => ({{ label: r.indicador.slice(0, 44) + " (OCDE: " + r.ocde_promedio + "%)", val: Number(r.costa_rica), cls: r.id_eag==="EAG-02"||r.id_eag==="EAG-05"?"danger":"cr" }})), 100, "%") +
          `<div style="font-size:0.75rem; color:var(--muted); margin-top:6px;">Control QA: se excluye anomalía impresa Grado D de Tabla A2.2 mujeres 2025; comparaciones fiscales estrictamente sobre gasto público (USD 7.028 vs 13.601 PPA; 4,7 % PIB desde 6,4 % en 2015).</div>`;
        tableBox.innerHTML = buildGenericTable(rows, ["id_eag","dimension","indicador","anio_ref","costa_rica","ocde_promedio","unidad","brecha_cr_ocde","grado_qa","advertencia"],
          ["ID","Dimensión","Indicador","Año","Costa Rica","OCDE","Unidad","Brecha","QA","Advertencia metodológica"]);
      }} else if (ds === "wef_hab") {{
        const rows = DB.wef_alc_hab.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_wef_2023_2027_alc_habilidades.csv", headers: Object.keys(DB.wef_alc_hab[0]), rows }};
        const top12 = [...rows].sort((a,b) => Number(b.neto_alc_pp) - Number(a.neto_alc_pp)).slice(0, 12);
        chartBox.innerHTML = renderBarsGeneric("WEF Future of Jobs 2027 — Top 12 Habilidades con Mayor Crecimiento Neto en América Latina (pp netos, 2027–2032)",
          top12.map(r => ({{ label: r.habilidad_es + " (Difícil ALC: " + r.dificil_contratar_alc_pct + "%)", val: Number(r.neto_alc_pp), cls: Number(r.dificil_contratar_alc_pct)>=35?"cr":"" }})), 95, " pp") +
          `<div style="font-size:0.75rem; color:var(--muted); margin-top:6px;">Alertas WEF: Costa Rica no tiene perfil país; representa expectativas de grandes empleadores formales (sin IC). Multilingüismo: 21 % difícil de contratar en ALC (2× global de 11 %).</div>`;
        tableBox.innerHTML = buildGenericTable(rows, ["habilidad_es","area_nes","nucleo_global_pct","neto_global_pp","neto_alc_pp","dificil_contratar_global_pct","dificil_contratar_alc_pct"],
          ["Habilidad","Área NES","Núcleo Glob %","Neto Glob pp","Neto ALC pp","Difícil Glob %","Difícil ALC %"]);
      }} else if (ds === "ges_paises") {{
        const rows = DB.ges_ai_paises.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_ocde_ges_ai_paises_62.csv", headers: Object.keys(DB.ges_ai_paises[0]), rows }};
        const lacAndAgg = DB.ges_ai_paises.filter(r => r.grupo.includes("ALC") || r.grupo === "Agregado Regional")
          .sort((a,b) => Number(b.q2_uso_genai_total_pct) - Number(a.q2_uso_genai_total_pct));
        chartBox.innerHTML = renderBarsGeneric("OCDE GES-AI (n=71,652) — Uso de IA Generativa (Q2 % Ponderado): ALC-7 vs OCDE y Global",
          lacAndAgg.map(r => ({{ label: r.pais_o_grupo + (r.alerta_neff_lt100==='Sí'?' *':''), val: Number(r.q2_uso_genai_total_pct), cls: r.pais_o_grupo==='Costa Rica'?'cr':(r.grupo==='Agregado Regional'?'ok':'') }})), 90, "%") +
          `<div style="font-size:0.75rem; color:var(--muted); margin-top:6px;">*Alerta metodológica Codebook §4: tamaño efectivo Kish n_eff &lt; 100 (Brasil 98.7, Perú 78.1). Costa Rica n_eff = 251.8 (panel online ponderado).</div>`;
        tableBox.innerHTML = buildGenericTable(rows, ["pais_o_grupo","grupo","n_muestra","n_efectivo_kish","alerta_neff_lt100","q1_conoce_ia_pct","q2_uso_genai_total_pct","q3_1_uso_trabajo_en_ocupados_pct","q8_ayuda_parte_principal_o_ambas_pct","q6_entusiasmado_pct","q15_1_5a_mejora_trabajo_pct","q15_2_5a_mejora_ingresos_pct"],
          ["País / Agregado","Grupo","n","n_eff Kish","Alerta <100","Q1 Conoce %","Q2 GenAI %","Q3_1 Trabajo %","Q8 Core %","Q6 Entus. %","Q15 Trabajo 5a+ %","Q15 Ingresos 5a+ %"]);
      }} else if (ds === "ges_barreras") {{
        const rows = DB.ges_ai_barreras.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_ocde_ges_ai_barreras_q16.csv", headers: Object.keys(DB.ges_ai_barreras[0]), rows }};
        const crB = DB.ges_ai_barreras.find(r => r.pais_o_grupo === "Costa Rica") || DB.ges_ai_barreras[0];
        const bItems = [
          {{ label: "Falta de conocimiento/capacitación (Q16_2)", val: Number(crB.Q16_2_pct), cls: "cr" }},
          {{ label: "Riesgo de sesgo o manipulación (Q16_9)", val: Number(crB.Q16_9_pct), cls: "danger" }},
          {{ label: "Preocupación por privacidad de datos (Q16_6)", val: Number(crB.Q16_6_pct), cls: "danger" }},
          {{ label: "Miedo a pérdida de empleo (Q16_7)", val: Number(crB.Q16_7_pct), cls: "" }},
          {{ label: "Falta de acceso a herramientas/TI (Q16_3)", val: Number(crB.Q16_3_pct), cls: "" }},
          {{ label: "Falta de transparencia (Q16_8)", val: Number(crB.Q16_8_pct), cls: "" }},
          {{ label: "No relevante para mis tareas (Q16_1)", val: Number(crB.Q16_1_pct), cls: "" }},
          {{ label: "Calidad insuficiente de salidas (Q16_5)", val: Number(crB.Q16_5_pct), cls: "" }},
          {{ label: "Restricción del empleador (Q16_4)", val: Number(crB.Q16_4_pct), cls: "ok" }}
        ];
        chartBox.innerHTML = renderBarsGeneric("OCDE GES-AI (Q16) — Barreras Laborales en Costa Rica (n=434 usuarios laborales)", bItems, 45, "%");
        tableBox.innerHTML = buildGenericTable(rows, ["pais_o_grupo","n_usuarios_trabajo","Q16_2_pct","Q16_9_pct","Q16_6_pct","Q16_7_pct","Q16_3_pct","Q16_8_pct","Q16_1_pct","Q16_4_pct"],
          ["País / Grupo","n Trab.","Capacitación %","Sesgo/Manip %","Privacidad %","Miedo Empleo %","Acceso TI %","Transparencia %","No Relevante %","Restr. Empleador %"]);
      }} else if (ds === "ges_cr") {{
        const rows = DB.ges_ai_cr_disagg.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_ocde_ges_ai_costa_rica_desagregado.csv", headers: Object.keys(DB.ges_ai_cr_disagg[0]), rows }};
        const ageRows = DB.ges_ai_cr_disagg.filter(r => r.dimension === "Edad");
        chartBox.innerHTML = renderBarsGeneric("Costa Rica (GES-AI, n=1,000) — Temor a que la IA Empeore el Mundo en 5 Años por Edad (Q15_4 %)",
          ageRows.map(r => ({{ label: r.categoria + " (n=" + r.n_muestra + ")", val: Number(r.q15_4_5a_empeora_mundo_pct), cls: Number(r.q15_4_5a_empeora_mundo_pct)>=20?'danger':'ok' }})), 35, "%") +
          `<div style="font-size:0.75rem; color:var(--muted); margin-top:6px;">Nota metodológica: subgrupos con n_eff &lt; 30 (p.ej. Agricultura, Manuales, Suburbano) son estrictamente exploratorios.</div>`;
        tableBox.innerHTML = buildGenericTable(rows, ["dimension","categoria","n_muestra","n_efectivo_kish","q2_uso_genai_total_pct","q3_1_uso_trabajo_ocupados_pct","q6_entusiasmado_pct","q15_1_5a_mejora_trabajo_pct","q15_4_5a_empeora_mundo_pct"],
          ["Dimensión","Categoría","n","n_eff","Q2 GenAI %","Q3_1 Trabajo %","Q6 Entus. %","Q15 Trabajo 5a+ %","Q15 Mundo 5a− %"]);
      }} else if (ds === "bid_exp") {{
        const rows = DB.bid_exp_scen.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_bid_exposicion_y_escenarios_alc.csv", headers: Object.keys(DB.bid_exp_scen[0]), rows }};
        const withGdp = rows.filter(r => r.pib_10a_aaai_pct !== "").sort((a,b) => Number(b.pib_10a_aaai_pct) - Number(a.pib_10a_aaai_pct));
        chartBox.innerHTML = renderBarsGeneric("BID (DOC-07 Cuadro 2.2) — Ganancia Acumulada PIB a 10 Años en Escenario Alto (AA-AI, %)",
          withGdp.map(r => ({{ label: r.pais, val: Number(r.pib_10a_aaai_pct), cls: r.pais==='Costa Rica'?'cr':(r.pais.includes('América')?'ok':'') }})), 6.5, "%");
        tableBox.innerHTML = buildGenericTable(rows, ["pais","exposicion_total_ia_pct","exposicion_formal_pct","tasa_informalidad_pct","ptf_10a_aaai_pct","pib_10a_babi_pct","pib_10a_mami_pct","pib_10a_aaai_pct"],
          ["País","Exp. Total IA %","Exp. Formal %","Informalidad %","PTF 10a AA-AI %","PIB BA-BI %","PIB MA-MI %","PIB AA-AI %"]);
      }} else if (ds === "cepal_emp") {{
        const rows = DB.cepal_adoption.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "adopcion_ia_latam_cepal_2025.csv", headers: Object.keys(DB.cepal_adoption[0]), rows }};
        const sorted = [...rows].sort((a,b) => Number(b.promedio_nacional_pct) - Number(a.promedio_nacional_pct));
        chartBox.innerHTML = renderBarsGeneric("CEPAL (DOC-10 Cuadro A1.1) — Adopción Empresarial Estimada de IA en 2025 (% Nacional)",
          sorted.map(r => ({{ label: r.pais, val: Number(r.promedio_nacional_pct), cls: r.pais==='Costa Rica'?'cr':'' }})), 18, "%");
        tableBox.innerHTML = buildGenericTable(sorted, ["pais","promedio_nacional_pct","pequenas_pct","medianas_pct","grandes_pct","tic_pct","financiero_seguros_pct","profesional_cientifico_pct","industria_pct","construccion_pct"],
          ["País","Nac %","Peq %","Med %","Gran %","TIC %","Financ %","Prof/Cient %","Ind %","Const %"]);
      }} else if (ds === "cepal_prosp") {{
        const rows = DB.cepal_foresight_countries.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_cepal_prospectiva_paises.csv", headers: Object.keys(DB.cepal_foresight_countries[0]), rows }};
        chartBox.innerHTML = renderBarsGeneric("CEPAL-ILPES (DOC-14 Cuadro 6) — Uso de IA en Prospectiva Pública por País (Media ALC: 41.8%)",
          rows.map(r => ({{ label: r.pais + " (n=" + r.n_total + ")", val: Number(r.uso_ia_pct), cls: r.pais==='Costa Rica'?'cr':'' }})), 65, "%");
        tableBox.innerHTML = buildGenericTable(rows, ["pais","n_total","respuestas_si","uso_ia_pct","ic95_inf","ic95_sup"],
          ["País","N total","Sí","Uso IA %","IC95 Inf","IC95 Sup"]);
      }} else if (ds === "cepal_etapas") {{
        const rows = DB.cepal_foresight_stages.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_cepal_prospectiva_etapas_barreras.csv", headers: Object.keys(DB.cepal_foresight_stages[0]), rows }};
        chartBox.innerHTML = renderBarsGeneric("CEPAL-ILPES (DOC-14 Cuadros 25 y 27) — Etapas de Uso y Barreras (%)",
          rows.map(r => ({{ label: r.item, val: Number(r.porcentaje), cls: r.categoria.includes('Barrera')?'danger':'' }})), 75, "%");
        tableBox.innerHTML = buildGenericTable(rows, ["categoria","item","porcentaje","table_ref","pdf_page"],
          ["Categoría","Etapa / Barrera","Porcentaje %","Cuadro","Pág. PDF"]);
      }} else if (ds === "wef_lac") {{
        const rows = DB.wef_lac.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_wef_2027_alc_y_paises.csv", headers: Object.keys(DB.wef_lac[0]), rows }};
        chartBox.innerHTML = renderBarsGeneric("WEF Future of Jobs 2027 (DOC-21) — Disrupción Esperada de Habilidades al 2032 (%)",
          rows.map(r => ({{ label: r.economia_o_region, val: Number(r.disrupcion_habilidades_2032_pct), cls: r.economia_o_region.includes('América')?'cr':'' }})), 60, "%");
        tableBox.innerHTML = buildGenericTable(rows, ["economia_o_region","ia_gen_agentica_motor_pct","ciberseguridad_confianza_pct","disrupcion_habilidades_2032_pct","crecimiento_fuerza_laboral_pct","restriccion_capital_humano_pct","pdf_pages"],
          ["Economía / Región","IA Gen/Agéntica %","Ciberseguridad %","Disrupción Hab. %","Crec. Empleo %","Restricc. Cap. Hum. %","Págs."]);
      }} else if (ds === "unesco_ed") {{
        const rows = DB.unesco_spending.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_unesco_educacion_superior_alc.csv", headers: Object.keys(DB.unesco_spending[0]), rows }};
        chartBox.innerHTML = renderBarsGeneric("UNESCO IESALC (DOC-18 Figura 8) — Gasto Público en Educación Superior (% PIB, 2022 · Mediana 0.81%)",
          rows.map(r => ({{ label: r.pais, val: Number(r.gasto_publico_ed_superior_pib_pct_2022), cls: r.pais==='Costa Rica'?'cr':'' }})), 1.8, "%");
        tableBox.innerHTML = buildGenericTable(rows, ["pais","gasto_publico_ed_superior_pib_pct_2022","subregion","mediana_alc_pct","p75_alc_pct"],
          ["País","Gasto Ed. Sup. % PIB","Subregión","Mediana ALC","P75 ALC"]);
      }} else if (ds === "bid_types") {{
        const rows = DB.bid_ai_types.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_bid_tipos_ia_empresas_alc.csv", headers: Object.keys(DB.bid_ai_types[0]), rows }};
        chartBox.innerHTML = renderBarsGeneric("BID ConnectAmericas (DOC-07 Cuadro 13.1, n=1,549) — Uso por Tipo de IA en PyMEs (%)",
          rows.map(r => ({{ label: r.tipo_ia, val: Number(r.pymes_11_250_pct), cls: '' }})), 75, "%");
        tableBox.innerHTML = buildGenericTable(rows, ["tipo_ia","microempresas_lt11_pct","pymes_11_250_pct","grandes_gt250_pct","muestra_n"],
          ["Tipo de IA","Micro (<11) %","PyMEs (11–250) %","Grandes (>250) %","Muestra"]);
      }} else {{
        const rows = DB.oecd_ai_struct.filter(r => !q || Object.values(r).join(" ").toLowerCase().includes(q));
        currentExportData = {{ name: "extraccion_oecd_ai_index_estructura.csv", headers: Object.keys(DB.oecd_ai_struct[0]), rows }};
        chartBox.innerHTML = `<p style="margin:0; font-size:0.86rem;"><strong>OECD.AI Index (DOC-17):</strong> 5 componentes con igual peso, 28 indicadores específicos de IA (umbral de imputación 15%), cobertura países miembros OCDE (incluye Costa Rica) para 2023 y 2024.</p>`;
        tableBox.innerHTML = buildGenericTable(rows, ["componente","subcomponente","indicadores_y_fuentes","pdf_page"],
          ["Componente","Subcomponente","Indicadores y Fuentes","Pág."]);
      }}
    }}

    function buildGenericTable(rows, keys, labels) {{
      return `<table><thead><tr>${{labels.map(l => `<th>${{esc(l)}}</th>`).join("")}}</tr></thead><tbody>` +
        rows.map(r => {{
          const isCR = Object.values(r).some(v => String(v).toLowerCase().includes("costa rica"));
          return `<tr class="${{isCR ? 'highlight-cr' : ''}}">${{keys.map(k => `<td>${{esc(r[k])}}</td>`).join("")}}</tr>`;
        }}).join("") + `</tbody></table>`;
    }}

    // ---------------- TAB 6: LIBRARY ----------------
    function initLibrary() {{
      const axes = [...new Set(DB.catalog.map(c => c.macro_axis))].sort();
      document.getElementById("lib-axis").innerHTML += axes.map(a => `<option value="${{esc(a)}}">${{esc(a)}}</option>`).join("");
      ["lib-search","lib-axis","lib-lang","lib-emp"].forEach(id => {{
        document.getElementById(id).addEventListener("input", renderLibrary);
        document.getElementById(id).addEventListener("change", renderLibrary);
      }});
      renderLibrary();
    }}

    function renderLibrary() {{
      const q = document.getElementById("lib-search").value.trim().toLowerCase();
      const ax = document.getElementById("lib-axis").value;
      const lg = document.getElementById("lib-lang").value;
      const emp = document.getElementById("lib-emp").value;

      const items = DB.catalog.filter(d =>
        (!ax || d.macro_axis === ax) &&
        (!lg || d.language.toLowerCase().includes(lg)) &&
        (!emp || d.has_empirical_data.startsWith(emp)) &&
        (!q || Object.values(d).join(" ").toLowerCase().includes(q))
      );

      document.getElementById("library-cards").innerHTML = items.map(d => `
        <div class="card" style="margin-bottom:0;">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px;">
            <span class="badge-gold">${{d.document_id}} · ${{d.year}} · ${{d.language.toUpperCase()}}</span>
            <span style="font-size:0.78rem; color:var(--muted);">${{Number(d.page_count)>0 ? d.page_count + ' págs.' : 'Acervo estructurado'}} · Calidad ${{d.extraction_quality}}</span>
          </div>
          <h3 style="margin:8px 0 4px;">${{esc(d.title)}}</h3>
          <div style="font-size:0.8rem; color:var(--navy); font-weight:700; margin-bottom:6px;">${{esc(d.institution)}}</div>
          <p style="font-size:0.83rem; color:var(--text); margin:0 0 8px;">${{esc(d.scope_summary)}}</p>
          <div style="margin-bottom:8px;">
            <span class="pill">${{esc(d.macro_axis)}}</span>
            <span class="pill ${{d.has_empirical_data.startsWith('Sí')?'ok':''}}">Datos: ${{d.has_empirical_data.startsWith('Sí')?'Sí':(d.has_empirical_data.startsWith('Parcial')?'Parcial':'No')}}</span>
            <span class="pill ${{d.has_scenarios.startsWith('Sí')?'purple':''}}">Escenarios: ${{d.has_scenarios.startsWith('Sí')?'Sí':(d.has_scenarios.startsWith('Parcial')?'Parcial':'No')}}</span>
          </div>
          <div style="font-size:0.77rem; color:var(--muted); margin-bottom:8px;"><strong>Alcance:</strong> ${{esc(d.geo_scope)}} · <em>${{esc(d.temporal_scope)}}</em></div>
          <button class="btn btn-outline btn-sm" onclick='copyApa(${{JSON.stringify(d.apa7_reference)}})'>Copiar cita APA 7</button>
        </div>
      `).join("") || `<p style="color:var(--muted);">No se encontraron documentos con ese filtro.</p>`;
    }}

    window.copyApa = function(txt) {{
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(() => toast("Cita APA 7 copiada al portapapeles."));
      else toast(txt);
    }};

    // Boot
    renderOverview();
    initThemesTab();
    initAlcScenarios();
    initGlobalScenarios();
    initDataExplorer();
    initLibrary();
  </script>
</body>
</html>
"""

out_html = OUT_DIR / "repositorio_bibliografico.html"
out_html.write_text(HTML, encoding="utf-8")
print(f"Generated interactive bibliographic repository: {out_html} ({out_html.stat().st_size:,} bytes)")
