#!/usr/bin/env python3
"""
Genera la Plataforma Unificada Interactiva (Rediseño Visual Ligero estilo AI-2040 / AI-2027):
  - Salida principal: 06_documentos/tablero_interactivo_ia/index.html
  - Alias compatible: 06_documentos/tablero_interactivo_ia/prospectiva_cr_2030_2040.html

Características de arquitectura visual y rigor científico:
- Inspirado en ai-2027.com y ai-2040.com/?choices=plan-s-root:
  * Árbol interactivo de decisiones por 4 bifurcaciones (2026 -> 2030 -> 2040) con diagrama SVG en vivo,
    rutas compartibles por URL (?ruta=...) y sincronización directa con el Simulador de 8 palancas.
  * Lectura visual ligera por defecto (gráficos y tarjetas primero + bloques desplegables <details> para
    evidencia técnica) + conmutador instantáneo "Lectura visual" / "Detalle técnico completo".
- 52 indicadores verificados (INEC, MICITT, OCDE GES-AI, PISA 2025, EAG 2026, EF EPI 2026, WEF 2027,
  PNUD AILA Costa Rica 2026 y OMPI GII 2011-2026), 12 variables MICMAC legibles (cero códigos crípticos),
  48 términos en glosario interactivo (<dialog> + tooltips), 38 referencias APA 7.ª edición.
- Autoría: Agustín Gómez Meléndez — Centro de Investigación Observatorio del Desarrollo (CIOdD), UCR.
- Licenciamiento dual abierto: CC BY 4.0 (contenido/datos) + Licencia MIT (código fuente).
"""

import json
import os
from pathlib import Path

BASE = str(Path(__file__).resolve().parent.parent.parent)
DATA_JSON = os.path.join(BASE, "04_analysis", "prospectiva_cr_escenarios_2030_2040.json")
OUT_DIR = os.path.join(BASE, "06_documentos", "tablero_interactivo_ia")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_INDEX = os.path.join(OUT_DIR, "index.html")
OUT_ALIAS = os.path.join(OUT_DIR, "prospectiva_cr_2030_2040.html")

with open(DATA_JSON, "r", encoding="utf-8") as f:
    DATA = json.load(f)

DATA_SCRIPT = json.dumps(DATA, ensure_ascii=False)

HTML = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Costa Rica frente a la IA (2030–2040) · Recorrido Visual Interactivo y Repositorio Bibliográfico</title>
<meta name="author" content="Agustín Gómez Meléndez — Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica">
<meta name="description" content="Plataforma visual interactiva de prospectiva sobre Inteligencia Artificial en Costa Rica (2030–2040) con árbol divergente de decisiones, simulador de 8 palancas, 52 indicadores con IC 95 % y repositorio bibliográfico integrado. Autoría: Agustín Gómez Meléndez (CIOdD-UCR). Licencia CC BY 4.0 / MIT.">
<link rel="canonical" href="https://agmelendez.github.io/ia-2030-2040-costarica/">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2300205B'/%3E%3Crect x='4' y='52' width='56' height='6' rx='3' fill='%23FBB92C'/%3E%3Ctext x='32' y='40' font-family='Georgia,serif' font-size='26' font-weight='700' fill='%23FFFFFF' text-anchor='middle'%3EIA%3C/text%3E%3C/svg%3E">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_CR">
<meta property="og:url" content="https://agmelendez.github.io/ia-2030-2040-costarica/">
<meta property="og:title" content="Costa Rica frente a la IA (2030–2040) · Prospectiva Interactiva (CIOdD-UCR)">
<meta property="og:description" content="Análisis prospectivo mixto e interactivo sobre IA en Costa Rica (2030–2040): hipótesis, metodología, 52 indicadores con IC 95 %, árbol divergente de 5 destinos, simulador de 8 palancas y repositorio de 28 fuentes. Autor: Agustín Gómez Meléndez (CIOdD-UCR).">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="Costa Rica frente a la IA (2030–2040) · Prospectiva Interactiva">
<meta name="twitter:description" content="52 indicadores con IC 95 %, 5 destinos divergentes 2040, simulador de 8 palancas y repositorio de 28 fuentes. Agustín Gómez Meléndez (CIOdD-UCR).">
<style>
  :root {{
    --navy: #00205B;
    --navy-deep: #00153D;
    --cobalt: #003B7A;
    --sky: #1D4ED8;
    --gold: #FBB92C;
    --gold-ink: #4A3300;
    --bg: #F4F7FB;
    --paper: #FFFFFF;
    --ink: #0F172A;
    --ink-soft: #334155;
    --muted: #52637D;
    --border: #D9E2EF;
    --soft: #EEF3FA;
    --red: #B91C1C;
    --red-bg: #FEF2F2;
    --amber: #B45309;
    --amber-bg: #FFFBEB;
    --green: #047857;
    --green-bg: #ECFDF5;
    --blue-bg: #EFF6FF;
    --serif: Georgia, 'Iowan Old Style', 'Palatino Linotype', 'Book Antiqua', serif;
    --sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    --mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    --radius: 16px;
    --shadow: 0 4px 22px rgba(0, 32, 91, 0.06);
  }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0; font-family: var(--sans); background: var(--bg); color: var(--ink);
    line-height: 1.62; font-size: 16px;
  }}
  .skip-link {{
    position: absolute; left: -9999px; top: 8px; background: var(--gold); color: var(--gold-ink);
    font-weight: 800; padding: 10px 16px; border-radius: 8px; z-index: 9999; text-decoration: none;
  }}
  .skip-link:focus {{ left: 12px; }}
  a:focus-visible, button:focus-visible, input:focus-visible, select:focus-visible, summary:focus-visible {{
    outline: 3px solid var(--gold); outline-offset: 2px;
  }}

  /* ================= TOP PLATFORM BAR ================= */
  .platform-bar {{
    position: sticky; top: 0; z-index: 200;
    background: rgba(0, 21, 61, 0.98); color: #fff;
    border-bottom: 3px solid var(--gold);
    backdrop-filter: blur(10px);
  }}
  .progress-track {{ height: 3px; background: rgba(255,255,255,0.16); width: 100%; }}
  .progress-fill {{ height: 100%; width: 0%; background: var(--gold); transition: width 0.12s ease-out; }}
  .bar-inner {{
    max-width: 1280px; margin: 0 auto; padding: 9px 18px;
    display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
  }}
  .brand {{
    display: flex; align-items: center; gap: 9px; font-weight: 800; font-size: 0.92rem;
  }}
  .brand-pill {{
    background: var(--gold); color: var(--gold-ink); font-size: 0.71rem; font-weight: 800;
    padding: 3px 9px; border-radius: 999px; text-transform: uppercase; letter-spacing: 0.04em;
  }}
  .mode-switcher {{
    display: inline-flex; background: rgba(255,255,255,0.1); padding: 4px;
    border-radius: 10px; gap: 4px; border: 1px solid rgba(255,255,255,0.2);
  }}
  .mode-btn {{
    border: none; background: transparent; color: #DCE7F8; font-weight: 700;
    font-size: 0.82rem; padding: 7px 13px; border-radius: 7px; cursor: pointer; transition: all 0.15s;
  }}
  .mode-btn:hover {{ background: rgba(255,255,255,0.15); color: #fff; }}
  .mode-btn.active {{ background: var(--gold); color: var(--gold-ink); }}
  .bar-actions {{ display: inline-flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .gloss-open-btn {{
    background: rgba(255,255,255,0.13); color: #fff; border: 1px solid rgba(255,255,255,0.32);
    padding: 7px 12px; border-radius: 8px; font-weight: 700; font-size: 0.81rem; cursor: pointer;
    text-decoration: none; display: inline-flex; align-items: center; gap: 5px;
  }}
  .gloss-open-btn:hover {{ background: rgba(255,255,255,0.24); }}
  .gh-bar-link {{
    background: rgba(251, 185, 44, 0.16); color: #FFE39C; border: 1px solid rgba(251, 185, 44, 0.55);
    padding: 7px 12px; border-radius: 8px; font-weight: 700; font-size: 0.81rem;
    text-decoration: none; display: inline-flex; align-items: center; gap: 5px; transition: all 0.15s;
  }}
  .gh-bar-link:hover {{ background: var(--gold); color: var(--gold-ink); }}
  .repro-banner {{
    margin-top: 20px; padding: 20px 24px; border-radius: 16px;
    background: linear-gradient(135deg, #F4F8FF 0%, #FFFFFF 60%, #FFFDF5 100%);
    border: 1.5px solid #C7D8F2; box-shadow: 0 4px 16px rgba(7, 38, 110, 0.06);
  }}
  .repro-banner h3 {{ margin: 4px 0 8px; color: var(--navy); font-size: 1.12rem; }}
  .repro-banner p {{ margin: 0 0 12px; color: var(--ink-soft); font-size: 0.9rem; }}
  .repro-cmd {{
    background: #0B1936; color: #E8F1FF; padding: 11px 14px; border-radius: 10px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.81rem; overflow-x: auto; margin: 10px 0 14px;
    border: 1px solid rgba(255,255,255,0.12);
  }}
  .repro-links {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }}
  .repro-btn-main {{
    background: var(--navy); color: #fff; text-decoration: none; font-weight: 700;
    font-size: 0.84rem; padding: 9px 15px; border-radius: 9px; display: inline-flex; align-items: center; gap: 6px;
  }}
  .repro-btn-main:hover {{ background: var(--cobalt); }}
  .repro-btn-sec {{
    background: #fff; color: var(--navy); border: 1.5px solid #B7CBEB; text-decoration: none; font-weight: 700;
    font-size: 0.83rem; padding: 8px 13px; border-radius: 9px; display: inline-flex; align-items: center; gap: 6px;
  }}
  .repro-btn-sec:hover {{ background: var(--blue-bg); border-color: var(--cobalt); }}

  /* Subnav + Reading Density Toggle */
  .subnav {{
    background: rgba(255,255,255,0.97); border-bottom: 1px solid var(--border);
    position: sticky; top: 56px; z-index: 150; backdrop-filter: blur(8px);
  }}
  .subnav-inner {{
    max-width: 1280px; margin: 0 auto; padding: 8px 18px;
    display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
  }}
  .stepper {{ display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }}
  .step-link {{
    color: var(--ink-soft); text-decoration: none; font-size: 0.79rem; font-weight: 700;
    padding: 5px 11px; border-radius: 999px; border: 1px solid var(--border); background: #FAFBFD;
    transition: all 0.14s;
  }}
  .step-link:hover {{ border-color: var(--cobalt); color: var(--navy); background: var(--blue-bg); }}
  .step-link.active {{ background: var(--navy); color: #fff; border-color: var(--navy); }}

  .density-switch {{
    display: inline-flex; align-items: center; gap: 4px; background: var(--soft);
    padding: 3px; border-radius: 999px; border: 1px solid var(--border);
  }}
  .dens-btn {{
    border: none; background: transparent; color: var(--muted); font-size: 0.76rem; font-weight: 700;
    padding: 4px 10px; border-radius: 999px; cursor: pointer; transition: all 0.14s;
  }}
  .dens-btn.active {{ background: var(--navy); color: #fff; }}

  /* ================= COLLAPSIBLE TECHNICAL DRAWERS (<details>) ================= */
  details.tech-drawer {{
    margin-top: 14px; border: 1px solid var(--border); border-radius: 12px;
    background: #FAFBFD; overflow: hidden;
  }}
  details.tech-drawer summary {{
    list-style: none; cursor: pointer; padding: 11px 16px; font-weight: 700;
    font-size: 0.85rem; color: var(--cobalt); display: flex; align-items: center;
    justify-content: space-between; gap: 10px; user-select: none;
  }}
  details.tech-drawer summary::-webkit-details-marker {{ display: none; }}
  details.tech-drawer summary::after {{
    content: "＋ Expandir"; font-family: var(--mono); font-size: 0.74rem;
    color: var(--muted); background: #fff; border: 1px solid var(--border);
    padding: 2px 9px; border-radius: 999px;
  }}
  details.tech-drawer[open] summary {{
    background: var(--blue-bg); border-bottom: 1px solid var(--border);
  }}
  details.tech-drawer[open] summary::after {{ content: "− Ocultar"; color: var(--navy); }}
  .drawer-body {{ padding: 15px 18px; font-size: 0.89rem; color: var(--ink-soft); background: #fff; }}

  /* ================= GLOSSARY TOOLTIPS & MODAL ================= */
  .gloss-term {{
    appearance: none; background: transparent; border: none; padding: 0 2px; margin: 0;
    font: inherit; color: var(--cobalt); font-weight: 700; cursor: help;
    border-bottom: 1.5px dotted var(--cobalt); border-radius: 3px;
  }}
  .gloss-term:hover, .gloss-term:focus-visible {{ background: #DBEAFE; color: var(--navy); }}
  .hero .gloss-term {{ color: var(--gold); border-bottom-color: var(--gold); }}
  .hero .gloss-term:hover {{ background: rgba(251,185,44,0.2); color: #fff; }}

  .floating-tip {{
    position: fixed; z-index: 9990; max-width: 350px; min-width: 240px;
    background: #0F172A; color: #F8FAFC; border: 1px solid #334155;
    border-top: 3px solid var(--gold); border-radius: 10px; padding: 12px 14px;
    box-shadow: 0 12px 32px rgba(0,0,0,0.28); pointer-events: none; opacity: 0;
    transform: translateY(4px); transition: opacity 0.14s ease, transform 0.14s ease;
    font-size: 0.82rem; line-height: 1.5;
  }}
  .floating-tip.visible {{ opacity: 1; transform: translateY(0); }}
  .ft-cat {{ font-family: var(--mono); font-size: 0.68rem; color: var(--gold); text-transform: uppercase; }}
  .ft-full {{ font-weight: 800; font-size: 0.89rem; color: #fff; margin: 2px 0 5px; }}
  .ft-def {{ color: #CBD5E1; margin: 0; }}

  dialog.gloss-modal {{
    width: min(860px, 94vw); max-height: 86vh; border: none; border-radius: 16px;
    padding: 0; box-shadow: 0 24px 64px rgba(0,21,61,0.35); overflow: hidden; background: #fff;
  }}
  dialog.gloss-modal::backdrop {{ background: rgba(0,21,61,0.58); backdrop-filter: blur(3px); }}
  .gm-head {{
    background: var(--navy); color: #fff; padding: 16px 22px;
    display: flex; justify-content: space-between; align-items: center; gap: 12px;
    border-bottom: 3px solid var(--gold);
  }}
  .gm-head h2 {{ font-family: var(--serif); color: #fff; margin: 0; font-size: 1.28rem; }}
  .gm-close {{
    background: rgba(255,255,255,0.16); color: #fff; border: 1px solid rgba(255,255,255,0.3);
    border-radius: 8px; padding: 6px 12px; font-weight: 700; cursor: pointer;
  }}
  .gm-body {{ padding: 18px 22px 24px; overflow-y: auto; max-height: calc(86vh - 76px); }}
  .gm-list {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 12px; margin-top: 14px; }}
  .gm-item {{ border: 1px solid var(--border); border-radius: 10px; padding: 12px 14px; background: #FAFBFD; }}
  .gm-term {{ font-weight: 800; color: var(--navy); font-size: 0.94rem; }}
  .gm-full {{ font-size: 0.81rem; font-weight: 700; color: var(--cobalt); margin: 2px 0 5px; }}
  .gm-def {{ font-size: 0.82rem; color: var(--ink-soft); margin: 0; }}

  /* ================= CLEAN VISUAL HERO (AI-2027 / AI-2040 STYLE) ================= */
  .hero {{
    background: linear-gradient(135deg, #00153D 0%, #002A66 58%, #0E4D73 100%);
    color: #fff; padding: 42px 20px 38px;
  }}
  .hero-inner {{ max-width: 1180px; margin: 0 auto; }}
  .eyebrow {{
    font-family: var(--mono); font-size: 0.76rem; color: var(--gold);
    text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 10px;
  }}
  .hero h1 {{
    font-family: var(--serif); font-size: clamp(1.95rem, 3.6vw, 2.95rem);
    line-height: 1.15; margin: 0 0 12px; max-width: 920px; font-weight: 700;
  }}
  .hero-lead {{
    font-size: 1.07rem; color: #E2ECFA; max-width: 820px; margin: 0 0 18px; line-height: 1.58;
  }}
  .hero-cta-row {{ display: flex; gap: 10px; flex-wrap: wrap; align-items: center; margin-bottom: 22px; }}
  .hero-btn-primary {{
    background: var(--gold); color: var(--gold-ink); font-weight: 800; font-size: 0.9rem;
    padding: 11px 18px; border-radius: 10px; text-decoration: none; border: none; cursor: pointer;
    box-shadow: 0 4px 14px rgba(251,185,44,0.32);
  }}
  .hero-btn-sec {{
    background: rgba(255,255,255,0.14); color: #fff; font-weight: 700; font-size: 0.86rem;
    padding: 10px 15px; border-radius: 10px; border: 1px solid rgba(255,255,255,0.3); cursor: pointer;
    text-decoration: none;
  }}
  .hero-btn-sec:hover {{ background: rgba(255,255,255,0.24); }}

  .hero-kpi-strip {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(235px, 1fr)); gap: 12px;
    margin-bottom: 18px;
  }}
  .hero-kpi {{
    background: rgba(255,255,255,0.09); border: 1px solid rgba(255,255,255,0.2);
    border-radius: 12px; padding: 14px 16px;
  }}
  .hero-kpi .k-val {{ font-family: var(--mono); font-size: 1.65rem; font-weight: 800; color: var(--gold); line-height: 1.1; }}
  .hero-kpi .k-lbl {{ font-size: 0.86rem; color: #fff; margin-top: 5px; font-weight: 700; }}
  .hero-kpi .k-ci {{ font-family: var(--mono); font-size: 0.72rem; color: #CBD5E1; margin-top: 4px; }}

  .author-strip {{
    display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap;
    padding-top: 14px; border-top: 1px solid rgba(255,255,255,0.18); font-size: 0.83rem; color: #DCE7F8;
  }}
  .lic-pill {{
    display: inline-flex; align-items: center; font-family: var(--mono); font-size: 0.72rem; font-weight: 800;
    padding: 4px 10px; border-radius: 999px; background: rgba(255,255,255,0.16); color: #fff;
    text-decoration: none; border: 1px solid rgba(255,255,255,0.26); cursor: pointer;
  }}
  .lic-pill.gold {{ background: var(--gold); color: var(--gold-ink); border-color: var(--gold); }}

  /* ================= CHAPTER CONTAINERS ================= */
  .view-panel {{ display: none; }}
  .view-panel.active {{ display: block; }}
  main.prosp-main {{ max-width: 1180px; margin: 0 auto; padding: 26px 18px 64px; }}
  section.chapter {{
    background: var(--paper); border: 1px solid var(--border); border-radius: var(--radius);
    padding: 28px 30px; margin-bottom: 24px; box-shadow: var(--shadow);
    scroll-margin-top: 118px;
  }}
  @media (max-width: 720px) {{ section.chapter {{ padding: 20px 16px; }} }}
  .chapter-head {{
    display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; flex-wrap: wrap;
    margin-bottom: 14px;
  }}
  .chapter-num {{
    font-family: var(--mono); font-size: 0.74rem; font-weight: 800; color: var(--cobalt);
    background: var(--blue-bg); padding: 4px 10px; border-radius: 999px; text-transform: uppercase;
  }}
  h2 {{
    font-family: var(--serif); font-size: clamp(1.38rem, 2.3vw, 1.85rem);
    color: var(--navy); margin: 6px 0 4px; line-height: 1.22;
  }}
  h3 {{ font-size: 1.04rem; color: var(--navy); margin: 16px 0 8px; }}
  .punchline {{
    font-size: 0.98rem; color: var(--ink-soft); margin: 0 0 18px; max-width: 880px;
  }}
  .badge {{
    display: inline-block; font-family: var(--mono); font-size: 0.71rem; font-weight: 700;
    padding: 3px 9px; border-radius: 999px; vertical-align: middle;
  }}
  .badge.obs {{ background: #DCFCE7; color: #14532D; }}
  .badge.est {{ background: #DBEAFE; color: #1E3A8A; }}
  .badge.sim {{ background: #FEF3C7; color: #78350F; }}
  .badge.crit {{ background: #FEE2E2; color: #991B1B; }}

  /* ================= DECISION TREE SECTION (OPTIONS 1 & 2) ================= */
  .tree-chapter {{
    border: 2px solid var(--cobalt);
    background: linear-gradient(180deg, #FFFFFF 0%, #F7FAFF 100%);
  }}
  .tree-mode-bar {{
    display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap;
    margin-bottom: 16px; padding-bottom: 12px; border-bottom: 1px solid var(--border);
  }}
  .tree-tabs {{
    display: inline-flex; background: var(--soft); padding: 4px; border-radius: 10px;
    border: 1px solid var(--border); gap: 4px; flex-wrap: wrap;
  }}
  .tree-tab-btn {{
    border: none; background: transparent; color: var(--ink-soft); font-weight: 800;
    font-size: 0.83rem; padding: 8px 14px; border-radius: 8px; cursor: pointer; transition: all 0.14s;
  }}
  .tree-tab-btn:hover {{ background: #fff; color: var(--navy); }}
  .tree-tab-btn.active {{ background: var(--navy); color: #fff; box-shadow: 0 2px 8px rgba(0,32,91,0.18); }}

  .route-pills {{ display: flex; gap: 7px; flex-wrap: wrap; margin-bottom: 14px; }}
  .route-pill {{
    border: 1.5px solid var(--border); background: #fff; color: var(--ink); font-weight: 700;
    font-size: 0.8rem; padding: 7px 12px; border-radius: 999px; cursor: pointer;
    display: inline-flex; align-items: center; gap: 6px; transition: all 0.14s;
  }}
  .route-pill:hover {{ border-color: var(--cobalt); background: var(--blue-bg); }}
  .route-pill.active {{ background: var(--navy); color: #fff; border-color: var(--navy); }}
  .rp-dot {{ width: 9px; height: 9px; border-radius: 50%; display: inline-block; }}

  .tree-svg-box {{
    background: #fff; border: 1px solid var(--border); border-radius: 14px;
    padding: 14px 16px; margin-bottom: 16px;
  }}
  .svg-clickable {{ cursor: pointer; transition: opacity 0.15s; }}
  .svg-clickable:hover {{ opacity: 0.92; }}

  .guided-layout {{
    display: grid; grid-template-columns: 370px 1fr; gap: 18px; align-items: start;
    margin-bottom: 16px;
  }}
  @media (max-width: 960px) {{ .guided-layout {{ grid-template-columns: 1fr; }} }}
  .wizard-panel {{
    background: #fff; border: 1px solid var(--border); border-radius: 14px; padding: 16px 18px;
  }}
  .wiz-progress {{ display: flex; gap: 6px; margin-bottom: 12px; }}
  .wiz-pip {{
    flex: 1; height: 6px; border-radius: 999px; background: #E2E8F0; transition: background 0.2s;
  }}
  .wiz-pip.done {{ background: var(--cobalt); }}
  .wiz-pip.curr {{ background: var(--gold); }}
  .wiz-crumb {{
    display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 10px;
  }}
  .wiz-tag {{
    font-size: 0.72rem; font-weight: 700; background: var(--blue-bg); color: var(--navy);
    padding: 3px 9px; border-radius: 999px; border: 1px solid #BFDBFE;
  }}
  .choice-stack {{ display: flex; flex-direction: column; gap: 8px; margin-top: 8px; }}
  .choice-btn {{
    text-align: left; padding: 11px 13px; border-radius: 10px; border: 1.5px solid var(--border);
    background: #FAFBFD; color: var(--ink); cursor: pointer; transition: all 0.14s;
    font-size: 0.83rem; line-height: 1.38;
  }}
  .choice-btn:hover {{ border-color: var(--sky); background: var(--blue-bg); }}
  .choice-btn.selected {{ border-color: var(--navy); background: var(--navy); color: #fff; }}
  .choice-btn.blocked {{
    background: #F8FAFC; border: 1.5px dashed #CBD5E1; color: #94A3B8; cursor: not-allowed;
  }}
  .choice-btn small {{ display: block; opacity: 0.85; font-size: 0.74rem; margin-top: 3px; }}
  .path-note {{
    margin-top: 10px; padding: 9px 12px; border-radius: 9px; font-size: 0.79rem;
    background: var(--amber-bg); border-left: 3px solid var(--amber); color: #78350F;
  }}

  .route-outcome {{
    background: var(--navy); color: #fff; border-radius: 14px; padding: 20px 22px;
    border-left: 6px solid var(--gold);
    display: grid; grid-template-columns: 1.25fr 1fr; gap: 18px; align-items: center;
  }}
  @media (max-width: 860px) {{ .route-outcome {{ grid-template-columns: 1fr; }} }}
  .ro-title {{ font-family: var(--serif); font-size: 1.34rem; font-weight: 700; margin: 4px 0 6px; }}
  .ro-kpis {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }}
  .ro-kpi {{
    background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.18);
    border-radius: 10px; padding: 10px 12px;
  }}
  .ro-kpi .rk-l {{ font-size: 0.71rem; color: #CBD5E1; text-transform: uppercase; font-weight: 700; }}
  .ro-kpi .rk-v {{ font-family: var(--mono); font-size: 1.06rem; font-weight: 800; color: var(--gold); margin-top: 2px; }}

  /* ================= VISUAL HYPOTHESIS & FUNNEL ================= */
  .hyp-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(310px, 1fr)); gap: 14px; }}
  .hyp-card {{
    border: 1px solid var(--border); border-top: 4px solid var(--navy);
    border-radius: 12px; padding: 18px; background: #FCFDFF; display: flex; flex-direction: column; gap: 8px;
  }}
  .hyp-card.paradox {{ border-top-color: var(--amber); }}
  .hyp-card.models {{ border-top-color: var(--sky); }}
  .hyp-stat {{ font-family: var(--mono); font-size: 1.4rem; font-weight: 800; color: var(--navy); }}
  .hyp-verdict {{ font-size: 0.74rem; font-weight: 800; color: var(--green); background: var(--green-bg); padding: 3px 9px; border-radius: 999px; display: inline-block; width: fit-content; }}
  .hyp-short {{ font-size: 0.87rem; color: var(--ink-soft); margin: 0; }}

  .filter-row {{ display: flex; gap: 8px; flex-wrap: wrap; margin: 10px 0 16px; align-items: center; }}
  .pill-btn {{
    padding: 7px 14px; border-radius: 999px; border: 1px solid var(--border);
    background: #fff; color: var(--navy); font-weight: 700; font-size: 0.82rem; cursor: pointer;
  }}
  .pill-btn:hover {{ border-color: var(--cobalt); background: var(--soft); }}
  .pill-btn.active {{ background: var(--navy); color: #fff; border-color: var(--navy); }}
  .mini-btn {{
    font-size: 0.78rem; font-weight: 700; padding: 5px 10px; border-radius: 7px;
    border: 1px solid var(--border); background: #fff; color: var(--navy); cursor: pointer;
  }}
  .mini-btn.active {{ background: var(--navy); color: #fff; border-color: var(--navy); }}

  .bar-stack {{ display: flex; flex-direction: column; gap: 8px; }}
  .bar-row {{
    display: grid; grid-template-columns: 300px 1fr 155px; gap: 12px; align-items: center;
    padding: 9px 12px; border-radius: 10px; background: #FAFBFD; border: 1px solid #E5EAF2;
  }}
  @media (max-width: 820px) {{ .bar-row {{ grid-template-columns: 1fr; gap: 5px; }} }}
  .bar-lbl {{ font-size: 0.86rem; font-weight: 700; color: var(--ink); }}
  .bar-sub {{ font-size: 0.74rem; color: var(--muted); font-weight: 400; display: block; }}
  .bar-track {{ height: 20px; background: #E5E9F0; border-radius: 999px; overflow: hidden; }}
  .bar-fill {{ height: 100%; border-radius: 999px; transition: width 0.3s ease; }}
  .bar-val {{ font-family: var(--mono); font-weight: 800; font-size: 0.89rem; text-align: right; color: var(--navy); }}
  .bar-ci {{ font-family: var(--mono); font-weight: 500; font-size: 0.7rem; color: var(--muted); display: block; }}

  /* Two-column Evidence & Visual Cards */
  .two-col {{ display: grid; grid-template-columns: 1.22fr 0.95fr; gap: 20px; align-items: start; }}
  @media (max-width: 920px) {{ .two-col {{ grid-template-columns: 1fr; }} }}
  .svg-frame {{ width: 100%; background: #fff; border: 1px solid var(--border); border-radius: 12px; padding: 12px; }}
  svg {{ max-width: 100%; height: auto; display: block; }}
  .card-box {{ border: 1px solid var(--border); border-radius: 12px; padding: 16px 18px; background: #FCFDFE; }}
  .key-bullets {{ list-style: none; padding: 0; margin: 10px 0 0; display: flex; flex-direction: column; gap: 10px; }}
  .key-bullets li {{
    padding: 10px 12px; border-radius: 9px; background: #fff; border: 1px solid #E5EAF2;
    border-left: 4px solid var(--cobalt); font-size: 0.86rem; color: var(--ink);
  }}
  .key-bullets li.warn {{ border-left-color: var(--red); }}
  .key-bullets li.good {{ border-left-color: var(--green); }}

  /* MICMAC */
  .micmac-wrap {{ display: grid; grid-template-columns: 1.32fr 0.92fr; gap: 18px; align-items: start; }}
  @media (max-width: 960px) {{ .micmac-wrap {{ grid-template-columns: 1fr; }} }}
  .var-pill-list {{ display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }}

  /* Simulator */
  .preset-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 10px; margin-bottom: 18px; }}
  .preset-card {{
    text-align: left; padding: 13px 15px; border-radius: 12px;
    border: 2px solid var(--border); background: #fff; cursor: pointer; transition: all 0.14s;
  }}
  .preset-card:hover {{ border-color: var(--sky); }}
  .preset-card.active {{ border-color: var(--navy); background: #EFF6FF; }}
  .preset-id {{ font-family: var(--mono); font-size: 0.7rem; font-weight: 800; color: var(--cobalt); text-transform: uppercase; }}
  .preset-title {{ font-weight: 800; font-size: 0.93rem; color: var(--navy); margin: 3px 0; }}
  .preset-sub {{ font-size: 0.78rem; color: var(--muted); line-height: 1.35; }}

  .lab-grid {{ display: grid; grid-template-columns: 380px 1fr; gap: 20px; align-items: start; }}
  @media (max-width: 1000px) {{ .lab-grid {{ grid-template-columns: 1fr; }} }}
  .controls-panel {{ background: #fff; border: 1px solid var(--border); border-radius: 12px; padding: 16px; position: sticky; top: 116px; }}
  .ctrl-group {{ margin-bottom: 12px; padding-bottom: 10px; border-bottom: 1px dashed #E2E8F0; }}
  .ctrl-group:last-child {{ border-bottom: none; margin-bottom: 0; padding-bottom: 0; }}
  .ctrl-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 8px; margin-bottom: 2px; }}
  .ctrl-label {{ font-size: 0.83rem; font-weight: 700; color: var(--navy); }}
  .ctrl-val {{ font-family: var(--mono); font-size: 0.83rem; font-weight: 800; color: var(--cobalt); }}
  .ctrl-base {{ font-size: 0.72rem; color: var(--muted); margin-bottom: 4px; }}
  input[type="range"] {{ width: 100%; accent-color: var(--navy); cursor: pointer; }}
  .seg-group {{ display: grid; grid-template-columns: 1fr; gap: 5px; margin-top: 5px; }}
  .seg-opt {{
    display: flex; align-items: flex-start; gap: 7px; padding: 7px 10px;
    border: 1.5px solid var(--border); border-radius: 8px; cursor: pointer; font-size: 0.79rem; background: #FAFBFD;
  }}
  .seg-opt.active {{ border-color: var(--navy); background: #EFF6FF; }}

  .outputs-panel {{ display: flex; flex-direction: column; gap: 14px; }}
  .archetype-banner {{ background: var(--navy); color: #fff; border-radius: 12px; padding: 18px 20px; border-left: 6px solid var(--gold); }}
  .arch-top {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; flex-wrap: wrap; }}
  .arch-name {{ font-family: var(--serif); font-size: 1.32rem; font-weight: 700; margin: 5px 0; }}
  .config-chips {{ display: flex; gap: 6px; flex-wrap: wrap; margin: 6px 0; }}
  .cfg-chip {{ font-size: 0.72rem; font-weight: 700; padding: 3px 9px; border-radius: 999px; background: rgba(255,255,255,0.14); color: #FDE68A; }}
  .kpi-live-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(165px, 1fr)); gap: 10px; }}
  .kpi-live {{ background: #fff; border: 1px solid var(--border); border-radius: 10px; padding: 11px 13px; }}
  .kpi-live .kl-title {{ font-size: 0.72rem; font-weight: 700; color: var(--muted); text-transform: uppercase; }}
  .kpi-live .kl-nums {{ font-family: var(--mono); font-size: 1.08rem; font-weight: 800; color: var(--navy); margin: 4px 0 2px; }}
  .kpi-live .kl-sub {{ font-size: 0.71rem; color: var(--muted); }}
  .narrative-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
  @media (max-width: 720px) {{ .narrative-grid {{ grid-template-columns: 1fr; }} }}
  .nar-card {{ background: #fff; border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; }}
  .nar-card h4 {{ margin: 0 0 5px; font-size: 0.84rem; color: var(--cobalt); font-family: var(--mono); }}
  .nar-card p {{ margin: 0; font-size: 0.86rem; color: #1E293B; }}

  .btn-bar {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
  .action-btn {{
    padding: 8px 14px; border-radius: 9px; font-size: 0.82rem; font-weight: 700;
    cursor: pointer; border: 1px solid var(--navy); background: var(--navy); color: #fff;
  }}
  .action-btn.sec {{ background: #fff; color: var(--navy); }}
  .action-btn.gold {{ background: var(--gold); color: var(--gold-ink); border-color: #D99B16; }}

  /* Sentinels, Tables, APA & Footer */
  .sentinel-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(255px, 1fr)); gap: 10px; }}
  .sentinel {{ border: 1px solid var(--border); border-top: 4px solid var(--cobalt); border-radius: 10px; padding: 13px 15px; background: #fff; }}
  .sentinel .s-src {{ font-family: var(--mono); font-size: 0.69rem; font-weight: 800; color: var(--cobalt); }}
  .sentinel .s-q {{ font-weight: 700; font-size: 0.88rem; color: var(--navy); margin: 4px 0; }}
  .sentinel .s-b {{ font-size: 0.8rem; color: var(--muted); margin: 0; }}

  .table-wrap {{ overflow-x: auto; border: 1px solid var(--border); border-radius: 10px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.83rem; }}
  th, td {{ padding: 9px 11px; text-align: left; border-bottom: 1px solid #E5E9F0; vertical-align: top; }}
  th {{ background: var(--soft); color: var(--navy); font-weight: 800; position: sticky; top: 0; }}
  .search-input {{ padding: 8px 12px; border: 1px solid var(--border); border-radius: 9px; font-size: 0.86rem; min-width: 220px; flex: 1; }}
  .apa-list {{ list-style: none; padding: 0; margin: 10px 0 0; }}
  .apa-list li {{ padding-left: 24px; text-indent: -24px; margin-bottom: 8px; font-size: 0.84rem; color: #1E293B; }}

  /* ================= INICIO DEL PROYECTO & METODOLOGÍA VIEW ================= */
  .inicio-wrap {{ max-width: 1180px; margin: 0 auto; padding: 26px 18px 64px; }}
  .inicio-hero {{
    background: linear-gradient(135deg, #001847 0%, #003575 60%, #0F5C7E 100%);
    color: #fff; border-radius: 16px; padding: 30px 32px; margin-bottom: 24px;
    border-bottom: 4px solid var(--gold); box-shadow: var(--shadow);
  }}
  .inicio-hero h1 {{
    font-family: var(--serif); font-size: clamp(1.65rem, 3vw, 2.35rem);
    margin: 6px 0 10px; line-height: 1.18;
  }}
  .inicio-hero p {{ margin: 0 0 16px; color: #DCE7F8; max-width: 840px; font-size: 0.98rem; }}
  .stat-pill-row {{ display: flex; gap: 8px; flex-wrap: wrap; }}
  .stat-pill {{
    background: rgba(255,255,255,0.13); border: 1px solid rgba(255,255,255,0.24);
    color: #fff; font-family: var(--mono); font-size: 0.76rem; font-weight: 800;
    padding: 5px 11px; border-radius: 999px;
  }}
  .stat-pill strong {{ color: var(--gold); }}

  .hyp-origin-quote {{
    background: linear-gradient(135deg, #001A4B 0%, #003170 100%);
    color: #fff; border-radius: 14px; padding: 20px 24px; margin: 4px 0 18px;
    border-left: 6px solid var(--gold); box-shadow: 0 6px 20px rgba(0,32,91,0.12);
  }}
  .hyp-origin-quote .hq-kicker {{
    font-family: var(--mono); font-size: 0.72rem; font-weight: 800; color: var(--gold);
    text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 6px;
  }}
  .hyp-origin-quote blockquote {{
    margin: 0; font-family: var(--serif); font-size: 1.08rem; line-height: 1.52; color: #F8FAFC;
  }}
  .hyp-origin-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(295px, 1fr)); gap: 14px; }}
  .hyp-origin-card {{
    background: #FAFBFD; border: 1px solid var(--border); border-top: 4px solid var(--navy);
    border-radius: 12px; padding: 16px 18px; display: flex; flex-direction: column; gap: 8px;
  }}
  .hyp-origin-card.h2 {{ border-top-color: var(--amber); }}
  .hyp-origin-card.h3 {{ border-top-color: var(--sky); }}
  .hyp-origin-card .ho-num {{ font-family: var(--mono); font-size: 0.71rem; font-weight: 800; color: var(--cobalt); text-transform: uppercase; }}
  .hyp-origin-card h3 {{ margin: 0; font-size: 0.96rem; color: var(--navy); line-height: 1.3; }}
  .hyp-origin-card p {{ margin: 0; font-size: 0.84rem; color: var(--ink-soft); line-height: 1.5; }}
  .hyp-origin-verdict {{
    margin-top: auto; padding-top: 8px; border-top: 1px dashed var(--border);
    font-size: 0.79rem; font-weight: 700; color: var(--green);
  }}

  .layers-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 14px; margin-top: 12px; }}
  .layer-card {{
    background: #FAFBFD; border: 1px solid var(--border); border-top: 4px solid var(--cobalt);
    border-radius: 12px; padding: 15px 16px;
  }}
  .layer-card.c2 {{ border-top-color: #0F766E; }}
  .layer-card.c3 {{ border-top-color: #D97706; }}
  .layer-card.c4 {{ border-top-color: #7C3AED; }}
  .layer-num {{ font-family: var(--mono); font-size: 0.7rem; font-weight: 800; color: var(--muted); text-transform: uppercase; }}
  .layer-card h3 {{ margin: 4px 0 6px; font-size: 0.95rem; color: var(--navy); }}
  .layer-card ul {{ margin: 0; padding-left: 16px; font-size: 0.82rem; color: var(--ink-soft); }}
  .layer-card li {{ margin-bottom: 4px; }}

  .models-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; margin-top: 12px; }}
  .model-card {{
    background: #fff; border: 1px solid var(--border); border-radius: 12px; padding: 14px 15px;
    border-left: 4px solid var(--navy);
  }}
  .model-card .mc-tag {{ font-family: var(--mono); font-size: 0.69rem; font-weight: 800; color: var(--cobalt); text-transform: uppercase; }}
  .model-card h4 {{ margin: 4px 0 5px; font-size: 0.9rem; color: var(--navy); }}
  .model-card p {{ margin: 0; font-size: 0.81rem; color: var(--ink-soft); line-height: 1.48; }}

  .scope-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 12px; }}
  @media (max-width: 760px) {{ .scope-grid {{ grid-template-columns: 1fr; }} }}
  .scope-box {{ border-radius: 12px; padding: 16px 18px; border: 1px solid var(--border); }}
  .scope-box.yes {{ background: #F0FDF4; border-left: 5px solid var(--green); }}
  .scope-box.no  {{ background: #FFFBEB; border-left: 5px solid var(--amber); }}
  .scope-box h3 {{ margin: 0 0 8px; font-size: 0.96rem; }}
  .scope-box ul {{ margin: 0; padding-left: 18px; font-size: 0.84rem; color: var(--ink); }}
  .scope-box li {{ margin-bottom: 5px; }}

  .launch-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; margin-top: 14px; }}
  .launch-card {{
    text-align: left; background: #fff; border: 1.5px solid var(--border); border-radius: 12px;
    padding: 15px 16px; cursor: pointer; transition: all 0.15s;
    display: flex; flex-direction: column; gap: 5px;
  }}
  .launch-card:hover {{ border-color: var(--navy); background: var(--blue-bg); transform: translateY(-2px); box-shadow: 0 6px 18px rgba(0,32,91,0.1); }}
  .launch-card .lc-top {{ font-family: var(--mono); font-size: 0.71rem; font-weight: 800; color: var(--cobalt); }}
  .launch-card .lc-title {{ font-weight: 800; font-size: 0.95rem; color: var(--navy); }}
  .launch-card .lc-desc {{ font-size: 0.8rem; color: var(--muted); line-height: 1.4; }}

  .meth-bridge {{
    background: linear-gradient(135deg, #EFF6FF 0%, #FFFFFF 100%);
    border: 2px solid var(--cobalt); border-radius: 14px; padding: 22px 26px; margin-bottom: 22px;
    display: flex; justify-content: space-between; align-items: center; gap: 18px; flex-wrap: wrap;
  }}
  .meth-bridge h2 {{ margin: 0 0 5px; font-size: 1.32rem; color: var(--navy); }}
  .meth-bridge p {{ margin: 0; max-width: 680px; font-size: 0.9rem; color: var(--ink-soft); }}

  .repo-bridge {{
    background: linear-gradient(135deg, #00205B 0%, #0C4A6E 100%);
    color: #fff; border-radius: 14px; padding: 24px 28px; margin-bottom: 24px;
    display: flex; justify-content: space-between; align-items: center; gap: 18px; flex-wrap: wrap;
    border: 2px solid var(--gold);
  }}
  .repo-bridge h2 {{ color: #fff; margin: 0 0 5px; font-size: 1.4rem; }}
  .repo-bridge p {{ color: #DCE7F8; margin: 0; max-width: 660px; font-size: 0.91rem; }}

  .repo-view-wrap {{ max-width: 1360px; margin: 0 auto; padding: 18px 18px 40px; }}
  .repo-top-strip {{
    background: #fff; border: 1px solid var(--border); border-radius: 12px; padding: 14px 18px;
    display: flex; justify-content: space-between; align-items: center; gap: 14px; flex-wrap: wrap; margin-bottom: 14px;
  }}
  .repo-iframe {{ width: 100%; height: 85vh; min-height: 780px; border: 1px solid var(--border); border-radius: 12px; background: #fff; }}

  footer.legal-footer {{
    max-width: 1180px; margin: 0 auto 40px; padding: 22px 26px;
    background: var(--navy-deep); color: #DCE7F8; border-radius: 14px; font-size: 0.83rem;
    border-top: 4px solid var(--gold);
  }}
  footer.legal-footer h3 {{ color: var(--gold); margin-top: 0; font-size: 1rem; }}
  .legal-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; margin-top: 8px; }}
  .legal-box {{ background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.16); border-radius: 10px; padding: 13px 15px; }}
  .legal-box strong {{ color: #fff; }}
  .legal-box a {{ color: var(--gold); }}
</style>
</head>
<body>
<a class="skip-link" href="#contenido-principal">Saltar al contenido principal</a>

<!-- Floating Glossary Tooltip -->
<div id="floatingTip" class="floating-tip" role="tooltip" aria-hidden="true">
  <div class="ft-cat" id="ftCat"></div>
  <div class="ft-full" id="ftFull"></div>
  <p class="ft-def" id="ftDef"></p>
</div>

<!-- Native HTML5 Glossary Modal (<dialog>) -->
<dialog id="glossaryDialog" class="gloss-modal" aria-labelledby="glossaryTitle">
  <div class="gm-head">
    <h2 id="glossaryTitle">Glosario Interactivo (48 términos clave)</h2>
    <button type="button" class="gm-close" id="closeGlossaryBtn">Cerrar ✕</button>
  </div>
  <div class="gm-body">
    <p style="margin:0 0 10px;font-size:0.88rem;color:var(--muted);">
      Pase el cursor o haga clic en cualquier término subrayado del texto para ver su definición inmediata.
    </p>
    <div class="filter-row" style="margin:0 0 8px;">
      <input type="search" id="glossSearch" class="search-input" placeholder="Buscar término (INEC, PISA, NEET, EF EPI, AILA, GII, PIB, IC 95 %, MICMAC)..." aria-label="Buscar en el glosario">
      <select id="glossCatFilter" class="search-input" style="max-width:250px;" aria-label="Filtrar categoría del glosario">
        <option value="ALL">Todas las categorías (48)</option>
      </select>
    </div>
    <div class="gm-list" id="glossaryList"></div>
  </div>
</dialog>

<!-- TOP UNIFIED BAR -->
<header class="platform-bar" role="banner">
  <div class="progress-track"><div class="progress-fill" id="readProgress"></div></div>
  <div class="bar-inner">
    <div class="brand">
      <span class="brand-pill">Prospectiva IA · Costa Rica</span>
      <span>CIOdD · UCR</span>
    </div>
    <div class="mode-switcher" role="tablist" aria-label="Vistas principales de la plataforma">
      <button type="button" class="mode-btn active" id="btnModeInicio" role="tab" aria-selected="true">🏠 Inicio del Proyecto y Metodología</button>
      <button type="button" class="mode-btn" id="btnModeProsp" role="tab" aria-selected="false">🇨🇷 Prospectiva Costa Rica (2030–2040)</button>
      <button type="button" class="mode-btn" id="btnModeRepo" role="tab" aria-selected="false">📚 Repositorio (28 Fuentes)</button>
    </div>
    <div class="bar-actions">
      <a class="gh-bar-link" href="https://github.com/agmelendez/ia-2030-2040-costarica" target="_blank" rel="noopener" title="Abrir repositorio en GitHub para clonar, descargar datos CSV y replicar cálculos en Python">💻 GitHub · Clonar ↗</a>
      <button type="button" class="gloss-open-btn" id="openGlossaryBtn">📖 Glosario (48)</button>
    </div>
  </div>
</header>

<!-- ====================================================================== -->
<!-- VISTA 2: ANÁLISIS PROSPECTIVO VISUAL ESTILO AI-2040 (COSTA RICA)       -->
<!-- ====================================================================== -->
<div id="view-prospectiva" class="view-panel">
  <nav class="subnav" aria-label="Navegación y modo de lectura">
    <div class="subnav-inner">
      <div class="stepper">
        <a class="step-link active" href="#fase-arbol">1. Árbol de Decisiones</a>
        <a class="step-link" href="#fase-hipotesis">2. Hipótesis y Paradoja</a>
        <a class="step-link" href="#fase-evidencia">3. Gráficos de Evidencia</a>
        <a class="step-link" href="#fase-micmac">4. Fuerzas Motrices</a>
        <a class="step-link" href="#fase-simulador">5. Simulador 2030–2040</a>
        <a class="step-link" href="#fase-datos">6. Señales, Datos y APA 7</a>
      </div>
      <div class="density-switch" role="group" aria-label="Nivel de detalle de lectura">
        <button type="button" class="dens-btn active" id="btnDensLight">✨ Lectura visual</button>
        <button type="button" class="dens-btn" id="btnDensFull">🔬 Detalle técnico</button>
      </div>
    </div>
  </nav>

  <!-- CLEAN VISUAL HERO -->
  <section class="hero">
    <div class="hero-inner">
      <div class="eyebrow">Prospectiva Interactiva · Horizontes 2030 y 2040 · Inspirada en AI-2027 y AI-2040</div>
      <h1>Costa Rica frente a la IA (2030–2040): cuatro bifurcaciones decisivas</h1>
      <p class="hero-lead">
        Liderar el uso individual de chatbots no evita el rezago productivo. Recorra el <strong>árbol visual de decisiones</strong>, inspeccione la evidencia oficial (<button type="button" class="gloss-term" data-gloss="INEC">INEC</button>, <button type="button" class="gloss-term" data-gloss="MICITT">MICITT</button>, <button type="button" class="gloss-term" data-gloss="PISA">PISA 2025</button>, <button type="button" class="gloss-term" data-gloss="EAG">EAG 2026</button>, <button type="button" class="gloss-term" data-gloss="EF EPI">EF EPI</button>, <button type="button" class="gloss-term" data-gloss="WEF">WEF</button>, <button type="button" class="gloss-term" data-gloss="AILA">PNUD AILA</button> y <button type="button" class="gloss-term" data-gloss="GII">OMPI GII</button>) y simule sus propias rutas hacia 2040.
      </p>
      <div class="hero-cta-row">
        <a class="hero-btn-primary" href="#fase-arbol">🔀 Explorar Árbol de Decisiones 2026–2040 →</a>
        <a class="hero-btn-sec" href="#fase-simulador">🎛 Ir directo al Simulador</a>
        <button type="button" class="hero-btn-sec" id="btnCopyApaTop">📋 Copiar cita APA 7</button>
      </div>

      <div class="hero-kpi-strip">
        <div class="hero-kpi">
          <div class="k-val">79,8 % → 10,3 %</div>
          <div class="k-lbl">Uso individual vs adopción empresarial</div>
          <div class="k-ci">OCDE GES-AI IC 95 % [74,4; 84,3] vs CEPAL (pequeñas 8,1 %)</div>
        </div>
        <div class="hero-kpi">
          <div class="k-val">387,1 · 488</div>
          <div class="k-lbl">Matemática PISA 2025 e Inglés EF EPI 2026</div>
          <div class="k-ci">PISA IC [382,7; 391,5] (69,5 % bajo L2) · Inglés −46 pts en 2 años</div>
        </div>
        <div class="hero-kpi">
          <div class="k-val">#1 IED vs #95 Talento</div>
          <div class="k-lbl">Fractura dual en OMPI GII 2026 (70/139)</div>
          <div class="k-ci">IC JRC [63, 75] · PNUD AILA: 79,3 % sin marco ético y 63,6 % HPC pobre</div>
        </div>
        <div class="hero-kpi">
          <div class="k-val">+0,27 % a +5,57 %</div>
          <div class="k-lbl">Corredor PIB a 10 años según decisiones</div>
          <div class="k-ci">Brecha 20,6× (BID 2025) · Ventana demográfica −28 % matrícula</div>
        </div>
      </div>

      <div class="author-strip">
        <div>
          <strong>Agustín Gómez Meléndez</strong> · Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica (UCR) · Dic. 2026
        </div>
        <div style="display:flex;gap:7px;flex-wrap:wrap;">
          <a class="lic-pill gold" href="https://creativecommons.org/licenses/by/4.0/deed.es" target="_blank" rel="noopener">CC BY 4.0 (Contenido y datos)</a>
          <a class="lic-pill" href="#licencias-legales">Licencia MIT (Código)</a>
        </div>
      </div>
    </div>
  </section>

  <main id="contenido-principal" class="prosp-main">

    <!-- ==================== FASE 1: ÁRBOL DIVERGENTE (OPCIÓN 1 + OPCIÓN 2) ==================== -->
    <section class="chapter tree-chapter" id="fase-arbol">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">Fase 1 · Árbol Divergente de Decisiones (2026 → 2040)</span>
          <h2>Cinco destinos distintos según el entorno global y las decisiones país</h2>
        </div>
        <span class="badge sim">Dependencia de trayectoria · 5 destinos separados</span>
      </div>
      <p class="punchline">
        En prospectiva estratégica, <strong>no todos los caminos llegan al mismo destino</strong>: cada decisión país habilita o bloquea las rutas posteriores. Explore el mapa completo (predefinido) o recorra las decisiones paso a paso.
      </p>

      <!-- Separated Menu for Option 1 (Default) vs Option 2 -->
      <div class="tree-mode-bar">
        <div class="tree-tabs" role="tablist" aria-label="Modo de exploración del árbol de decisiones">
          <button type="button" class="tree-tab-btn active" id="tabTreeMap" role="tab" aria-selected="true">🌳 Mapa Divergente Completo (5 Destinos)</button>
          <button type="button" class="tree-tab-btn" id="tabTreeGuided" role="tab" aria-selected="false">🧭 Recorrido Guiado Paso a Paso (Estilo AI-2040)</button>
        </div>
        <span style="font-size:0.78rem;color:var(--muted);">💡 Haga clic en cualquier destino o nodo para iluminar su trayectoria causal</span>
      </div>

      <!-- OPTION 1 (DEFAULT): FULL DIVERGENT MAP -->
      <div id="panelTreeMap">
        <div class="route-pills" id="routePills"></div>
        <div class="tree-svg-box">
          <div id="decisionTreeSvg"></div>
          <div class="path-note" id="pathConstraintNote"></div>
        </div>
      </div>

      <!-- OPTION 2: STEP-BY-STEP GUIDED WIZARD + SYNCED DIVERGENT MAP -->
      <div id="panelTreeGuided" style="display:none;">
        <div class="guided-layout">
          <div class="wizard-panel">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
              <strong style="color:var(--navy);font-size:0.9rem;" id="wizStepHeader">Paso 1 de 3 · Entorno Global</strong>
              <button type="button" class="mini-btn" id="btnWizReset">↺ Reiniciar</button>
            </div>
            <div class="wiz-progress" id="wizProgress"></div>
            <div class="wiz-crumb" id="wizCrumb"></div>
            <div id="wizQuestion" style="font-weight:800;color:var(--navy);font-size:0.95rem;margin-bottom:4px;"></div>
            <div id="wizSub" style="font-size:0.81rem;color:var(--muted);margin-bottom:8px;"></div>
            <div class="choice-stack" id="wizChoices"></div>
            <div class="path-note" id="wizBlockNote" style="display:none;"></div>
          </div>
          <div class="tree-svg-box" style="margin-bottom:0;">
            <strong style="display:block;font-size:0.85rem;color:var(--navy);margin-bottom:6px;">Trayectoria en construcción hacia los 5 destinos 2040</strong>
            <div id="guidedTreeSvg"></div>
          </div>
        </div>
      </div>

      <!-- Live Outcome Banner of Selected Divergent Route -->
      <div class="route-outcome" aria-live="polite">
        <div>
          <span style="font-family:var(--mono);font-size:0.72rem;color:var(--gold);font-weight:800;" id="routeBadgeTop">RUTA ACTIVA · DESTINO 2030–2040</span>
          <div class="ro-title" id="routeTitle">Ruta A · Fractura Dual y Dependencia Algorítmica</div>
          <p id="routeDesc" style="margin:0 0 12px;font-size:0.88rem;color:#DCE7F8;"></p>
          <div class="btn-bar">
            <button type="button" class="action-btn gold" id="btnSyncToSim">⚡ Ajustar esta ruta en el Simulador (8 palancas) ↓</button>
            <button type="button" class="action-btn sec" id="btnCopyRouteUrl" style="background:rgba(255,255,255,0.14);color:#fff;border-color:rgba(255,255,255,0.34);">🔗 Copiar enlace (?ruta=...)</button>
            <span id="routeCopyMsg" style="font-size:0.78rem;color:var(--gold);font-weight:700;"></span>
          </div>
        </div>
        <div class="ro-kpis" id="routeKpis"></div>
      </div>
    </section>

    <!-- ==================== FASE 2: HIPÓTESIS Y CASCADA VISUAL ==================== -->
    <section class="chapter" id="fase-hipotesis">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">Fase 2 · Diagnóstico Visual en 60 Segundos</span>
          <h2>Por qué usar chatbots no significa adopción ni competitividad</h2>
        </div>
        <span class="badge obs">Datos observados con IC 95 %</span>
      </div>
      <p class="punchline">
        Tres veredictos empíricos sintetizan los <strong>52 indicadores verificados</strong> del país. Abra cualquier bloque desplegable si desea consultar los matices técnicos.
      </p>

      <div class="hyp-grid" id="hypGrid"></div>

      <h3 style="margin-top:24px;">La cascada de caída: del acceso a Internet (90 %) a la inversión en I+D (0,29 %)</h3>
      <div class="filter-row" role="group" aria-label="Filtrar cascada empírica">
        <button type="button" class="pill-btn active" data-funnel="top8">Vista esencial (8 saltos clave)</button>
        <button type="button" class="pill-btn" data-funnel="all">Ver toda la cascada (18 indicadores)</button>
        <button type="button" class="pill-btn" data-funnel="uso">Solo uso individual</button>
        <button type="button" class="pill-btn" data-funnel="capacidad">Solo talento y PISA</button>
        <button type="button" class="pill-btn" data-funnel="adopcion">Solo empresas e I+D</button>
      </div>
      <div class="bar-stack" id="funnelBars"></div>

      <details class="tech-drawer">
        <summary>Nota metodológica: ¿por qué OCDE GES-AI muestra 79,8 % de uso y MICITT 68,8 % de desconocimiento?</summary>
        <div class="drawer-body">
          Ambas encuestas son coherentes porque miden poblaciones y profundidades distintas: <button type="button" class="gloss-term" data-gloss="GES-AI">OCDE GES-AI</button> (2026) opera sobre un panel en línea (96,5 % con Internet en el hogar; <button type="button" class="gloss-term" data-gloss="n_eff">n_eff = 251,8</button>) y mide prueba individual de chatbots (<strong>79,8 %, IC 95 %: [74,4 %; 84,3 %]</strong>), mientras la encuesta <button type="button" class="gloss-term" data-gloss="PCYT">PCYT</button> del <button type="button" class="gloss-term" data-gloss="MICITT">MICITT</button> (2025) es presencial en hogares y mide conocimiento autodeclarado. En paralelo, <button type="button" class="gloss-term" data-gloss="OpenAI">OpenAI Signals</button> confirma que los mensajes laborales en ChatGPT cayeron de 43,8 % (2024) a <strong>31,8 % (2026)</strong>, y en <button type="button" class="gloss-term" data-gloss="PISA">PISA 2025</button> el 50,1 % de jóvenes de 15 años usa IA generativa semanal/diariamente pero puntúa 452 vs 500 en resolución computacional.
        </div>
      </details>
    </section>

    <!-- ==================== FASE 3: EXPLORADOR VISUAL DE EVIDENCIA (6 PESTAÑAS) ==================== -->
    <section class="chapter" id="fase-evidencia">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">Fase 3 · Radiografía Visual por Dimensión</span>
          <h2>Seis gráficos clave para entender el punto de partida de Costa Rica</h2>
        </div>
        <span class="badge obs">INEC · MICITT · OCDE · EF EPI · WEF · PNUD AILA · OMPI GII</span>
      </div>
      <p class="punchline">
        Elija un bloque para ver el gráfico comparado y los tres hallazgos centrales; los detalles metodológicos e intervalos completos quedan disponibles en el desplegable inferior.
      </p>
      <div class="filter-row" role="tablist" aria-label="Bloques visuales de evidencia">
        <button type="button" class="pill-btn active" data-evview="enaho" role="tab" aria-selected="true">A. Hogares y PC (INEC)</button>
        <button type="button" class="pill-btn" data-evview="micitt" role="tab" aria-selected="false">B. Habilidades IA (MICITT)</button>
        <button type="button" class="pill-btn" data-evview="ece" role="tab" aria-selected="false">C. Empleo y PyMEs (INEC)</button>
        <button type="button" class="pill-btn" data-evview="pisa_eag" role="tab" aria-selected="false">D. PISA 2025 y EAG 2026</button>
        <button type="button" class="pill-btn" data-evview="ef_wef" role="tab" aria-selected="false">E. Inglés EF EPI y WEF 2027</button>
        <button type="button" class="pill-btn" data-evview="aila_gii" role="tab" aria-selected="false">F. PNUD AILA y OMPI GII 2026</button>
      </div>
      <div id="evViewContainer"></div>
    </section>

    <!-- ==================== FASE 4: FUERZAS MOTRICES MICMAC (12 FACTORES) ==================== -->
    <section class="chapter" id="fase-micmac">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">Fase 4 · Mapa de Influencias Estructurales</span>
          <h2>¿Qué factores mueven realmente el sistema costarricense?</h2>
        </div>
        <span class="badge est"><button type="button" class="gloss-term" data-gloss="MICMAC">MICMAC</button> sobre 12 factores</span>
      </div>
      <p class="punchline">
        Haga clic en cualquier etiqueta o punto del plano para ver qué variables empujan al sistema (<strong>Fuerzas motrices</strong>) y cuáles son consecuencia (<strong>Resultados</strong>).
      </p>
      <div class="var-pill-list" id="micmacPills"></div>
      <div class="micmac-wrap">
        <div class="svg-frame" id="micmacChart"></div>
        <div class="card-box" id="micmacDetail">
          <div style="font-family:var(--mono);font-size:0.72rem;color:var(--cobalt);font-weight:800;">FACTOR SELECCIONADO</div>
          <h3 id="mdTitle" style="margin-top:4px;">Trayectoria global de modelos de IA</h3>
          <div id="mdBadge" style="margin-bottom:8px;"></div>
          <div id="mdScores" style="font-family:var(--mono);font-size:0.81rem;background:var(--soft);padding:9px 11px;border-radius:8px;margin-bottom:10px;"></div>
          <div style="font-size:0.83rem;font-weight:700;color:var(--navy);margin-bottom:5px;">Influencias directas fuertes sobre:</div>
          <ul id="mdLinks" style="margin:0 0 10px;padding-left:18px;font-size:0.83rem;color:#334155;"></ul>
          <details class="tech-drawer" style="margin-top:8px;">
            <summary>Ver ancla empírica detallada</summary>
            <div class="drawer-body" id="mdAnchor"></div>
          </details>
        </div>
      </div>
    </section>

    <!-- ==================== FASE 5: SIMULADOR INTERACTIVO DE 8 PALANCAS ==================== -->
    <section class="chapter" id="fase-simulador">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">Fase 5 · Laboratorio de Sensibilidad (8 Palancas)</span>
          <h2>Ajuste fino de variables para 2030, 2035 y 2040</h2>
        </div>
        <span class="badge sim">Trayectorias ilustrativas bajo supuestos explícitos</span>
      </div>
      <p class="punchline">
        Elija un arquetipo o mueva los controles para probar combinaciones propias (incluyendo el régimen global y la recuperación de PISA/inglés aprovechando la ventana demográfica de −28 %).
      </p>

      <div class="preset-grid" id="presetGrid"></div>

      <div class="lab-grid">
        <div class="controls-panel" aria-label="Palancas prospectivas modificables">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
            <strong style="color:var(--navy);font-size:0.93rem;">8 Palancas modificables</strong>
            <button type="button" class="mini-btn" id="btnResetBase">Restablecer inercia</button>
          </div>

          <div class="ctrl-group">
            <div class="ctrl-label">1. Régimen global de modelos de IA</div>
            <div class="seg-group" id="regimeGroup">
              <label class="seg-opt active" data-reg="ai2027_race">
                <input type="radio" name="regime" value="ai2027_race" checked>
                <span><strong>Carrera cerrada (<button type="button" class="gloss-term" data-gloss="AI-2027">AI-2027</button>)</strong> · alta presión sobre servicios exportables</span>
              </label>
              <label class="seg-opt" data-reg="small_ai_open">
                <input type="radio" name="regime" value="small_ai_open">
                <span><strong><button type="button" class="gloss-term" data-gloss="Small AI">Small AI abierta</button></strong> · modelos compactos en español para PyMEs</span>
              </label>
              <label class="seg-opt" data-reg="ai2040_plan_a">
                <input type="radio" name="regime" value="ai2040_plan_a">
                <span><strong>Gobernanza (<button type="button" class="gloss-term" data-gloss="AI-2040">AI-2040: Plan A</button>)</strong> · ventana 2030–2040 para converger</span>
              </label>
            </div>
          </div>

          <div class="ctrl-group">
            <div class="ctrl-head"><label class="ctrl-label" for="slAlfa">2. Alfabetización en IA y habilidades</label><span class="ctrl-val" id="valAlfa">25 / 100</span></div>
            <div class="ctrl-base">Base: 22,9/100 [20,4; 25,5] · 68,8 % desconoce IA.</div>
            <input type="range" id="slAlfa" min="15" max="95" step="1" value="25">
          </div>

          <div class="ctrl-group">
            <div class="ctrl-head"><label class="ctrl-label" for="slPc">3. Hogares con computadora (2040)</label><span class="ctrl-val" id="valPc">44 %</span></div>
            <div class="ctrl-base">Base: 43,8 % [42,6; 45,0] · Quintil I: 16,2 %.</div>
            <input type="range" id="slPc" min="40" max="85" step="1" value="44">
          </div>

          <div class="ctrl-group">
            <div class="ctrl-head"><label class="ctrl-label" for="slPyme">4. Adopción y formalización de <button type="button" class="gloss-term" data-gloss="PyME">PyMEs</button></label><span class="ctrl-val" id="valPyme">15 / 100</span></div>
            <div class="ctrl-base">Base: 8,1 % pequeñas adoptan · 69 % micro sin contabilidad.</div>
            <input type="range" id="slPyme" min="10" max="95" step="1" value="15">
          </div>

          <div class="ctrl-group">
            <div class="ctrl-head"><label class="ctrl-label" for="slGob">5. Gobernanza, agencia y privacidad IA</label><span class="ctrl-val" id="valGob">25 / 100</span></div>
            <div class="ctrl-base">Base PNUD AILA: 79,3 % sin marco ético · 72,4 % sin agencia.</div>
            <input type="range" id="slGob" min="15" max="95" step="1" value="25">
          </div>

          <div class="ctrl-group">
            <div class="ctrl-head"><label class="ctrl-label" for="slId">6. Meta de <button type="button" class="gloss-term" data-gloss="I+D">I+D</button> (% <button type="button" class="gloss-term" data-gloss="PIB">PIB</button>)</label><span class="ctrl-val" id="valId">0,32 %</span></div>
            <div class="ctrl-base">Base: 0,29 % PIB · GII Capital Humano #95/139.</div>
            <input type="range" id="slId" min="0.25" max="1.50" step="0.05" value="0.32">
          </div>

          <div class="ctrl-group">
            <div class="ctrl-head"><label class="ctrl-label" for="slLab">7. Reconversión laboral y formalidad</label><span class="ctrl-val" id="valLab">20 / 100</span></div>
            <div class="ctrl-base">Base: 36,7 % informalidad · 65/100 requieren formación (WEF ALC).</div>
            <input type="range" id="slLab" min="15" max="95" step="1" value="20">
          </div>

          <div class="ctrl-group">
            <div class="ctrl-head"><label class="ctrl-label" for="slEdu">8. Base PISA, inglés (EF EPI) y bono −28 %</label><span class="ctrl-val" id="valEdu">25 / 100</span></div>
            <div class="ctrl-base">Base: PISA Mat. 387,1 · EF EPI 488 · Gasto 4,7 % PIB.</div>
            <input type="range" id="slEdu" min="15" max="95" step="1" value="25">
          </div>
        </div>

        <div class="outputs-panel">
          <div class="archetype-banner" aria-live="polite">
            <div class="arch-top">
              <span style="font-family:var(--mono);font-size:0.72rem;color:var(--gold);font-weight:800;">ESCENARIO SIMULADO ACTIVO</span>
              <span class="badge sim" id="liveRiskBadge">Riesgo de dualización: 82/100</span>
            </div>
            <div class="arch-name" id="liveArchName">Inercia en la Sombra y Fractura Dual</div>
            <div class="config-chips" id="liveConfigChips"></div>
            <div id="liveHypVerdict" style="font-size:0.85rem;color:#E2ECFA;margin-top:4px;"></div>
          </div>

          <div class="kpi-live-grid" id="liveKpiGrid"></div>

          <div class="card-box">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
              <strong style="color:var(--navy);font-size:0.93rem;">Trayectoria 2026 → 2030 → 2035 → 2040</strong>
              <div class="filter-row" style="margin:0;" id="chartMetricBtns">
                <button type="button" class="mini-btn active" data-metric="adopcion">Empresas y PyMEs (%)</button>
                <button type="button" class="mini-btn" data-metric="habilidades">Habilidades (0–100)</button>
                <button type="button" class="mini-btn" data-metric="ingles">Inglés EF EPI (1–800)</button>
                <button type="button" class="mini-btn" data-metric="pib">Corredor PIB (%)</button>
                <button type="button" class="mini-btn" data-metric="barrera">Barrera Cap. (%)</button>
              </div>
            </div>
            <div id="trajectorySvg"></div>
          </div>

          <div class="narrative-grid">
            <div class="nar-card"><h4>HORIZONTE 2030</h4><p id="liveNar2030"></p></div>
            <div class="nar-card"><h4>HORIZONTE 2040</h4><p id="liveNar2040"></p></div>
          </div>

          <div class="btn-bar">
            <button type="button" class="action-btn gold" id="btnExportJson">Exportar JSON</button>
            <button type="button" class="action-btn sec" id="btnExportCsv">Exportar CSV</button>
            <button type="button" class="action-btn sec" id="btnCopySummary">Copiar resumen</button>
            <span id="copyFeedback" style="font-size:0.8rem;color:var(--green);font-weight:700;"></span>
          </div>
        </div>
      </div>
    </section>

    <!-- ==================== FASE 6: SEÑALES, BASE DE 52 INDICADORES Y 38 APA 7 ==================== -->
    <section class="chapter" id="fase-datos">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">Fase 6 · Vigilancia y Evidencia Auditable</span>
          <h2>Señales tempranas (2027–2030), 52 indicadores con IC 95 % y 38 referencias APA 7</h2>
        </div>
        <span class="badge obs">Desplegables técnicos bajo demanda</span>
      </div>

      <div class="sentinel-grid">
        <div class="sentinel"><div class="s-src">INEC ENAHO</div><div class="s-q">¿Supera la computadora en hogares el 43,8 %?</div><p class="s-b">IC 95 % [42,6; 45,0]. Clave cerrar brecha del Quintil I (16,2 %).</p></div>
        <div class="sentinel"><div class="s-src">OCDE PISA · EAG</div><div class="s-q">¿Se reinvierte la caída demográfica (−28 %) en STEM?</div><p class="s-b">Elevar Matemática (>410), recuperar ESCS y bajar NEET desde 20 %.</p></div>
        <div class="sentinel"><div class="s-src">EF EPI · WEF ALC</div><div class="s-q">¿Frena Costa Rica la caída de inglés (488)?</div><p class="s-b">Volver a banda Moderada (>525) ante 21 % de escasez bilingüe ALC.</p></div>
        <div class="sentinel"><div class="s-src">PNUD AILA · ESTADO</div><div class="s-q">¿Se aprueba ley de privacidad IA y agencia técnica?</div><p class="s-b">79,3 % sin marco ético y 78,6 % baja retención estatal de talento.</p></div>
        <div class="sentinel"><div class="s-src">OMPI GII · MICITT I+D</div><div class="s-q">¿Revierte I+D (0,29 %) y Capital Humano (#95)?</div><p class="s-b">Conectar el #1 mundial en IED high-tech con PyMEs y startups (#79).</p></div>
        <div class="sentinel"><div class="s-src">OPENAI · OCDE GES-AI</div><div class="s-q">¿Sale el uso laboral de la «IA en la sombra»?</div><p class="s-b">Subir uso laboral (>45 %) con protocolos y bajar barrera capacitación (37,3 %).</p></div>
      </div>

      <details class="tech-drawer">
        <summary>📊 Abrir tabla completa buscable de 52 indicadores verificados (con IC 95 %, advertencias y fuente APA 7)</summary>
        <div class="drawer-body">
          <div class="filter-row" style="margin-top:0;">
            <input type="search" id="indSearch" class="search-input" placeholder="Buscar indicador o fuente (INEC, MICITT, PISA, EAG, EF EPI, WEF, AILA, GII, CEPAL, BID)..." aria-label="Buscar indicadores">
            <select id="indDimFilter" class="search-input" style="max-width:290px;" aria-label="Filtrar dimensión">
              <option value="ALL">Todas las dimensiones (52)</option>
            </select>
          </div>
          <div class="table-wrap" style="max-height:460px;">
            <table>
              <thead>
                <tr><th>Dimensión</th><th>Indicador</th><th>Valor y Período</th><th>IC 95 % y brechas</th><th>APA 7 y advertencia</th></tr>
              </thead>
              <tbody id="indTableBody"></tbody>
            </table>
          </div>
        </div>
      </details>

      <details class="tech-drawer">
        <summary>📚 Abrir bibliografía completa en formato APA 7.ª edición (38 referencias verificadas)</summary>
        <div class="drawer-body">
          <ul class="apa-list" id="apaRefList"></ul>
        </div>
      </details>
    </section>

    <!-- BRIDGE TO METHODOLOGY & PROJECT OVERVIEW (RIGHT AFTER COSTA RICA) -->
    <section class="meth-bridge" aria-label="Metodología, fuentes, modelos y alcance del proyecto">
      <div>
        <span class="chapter-num" style="display:inline-block;margin-bottom:6px;">Transparencia científica · Paso siguiente</span>
        <h2>¿Cómo se construyó este análisis? Metodología, fuentes, modelos y alcance</h2>
        <p>
          Consulte de forma visual y sencilla el <strong>flujo metodológico en 5 pasos</strong>, las <strong>4 capas de fuentes consultadas</strong>, los <strong>modelos estadísticos y prospectivos utilizados</strong>, el <strong>esquema básico de decisiones</strong> y los límites epistemológicos del estudio.
        </p>
      </div>
      <button type="button" class="action-btn" id="btnGoToInicioAfterCR" style="padding:12px 18px;font-size:0.88rem;">🏠 Ver Inicio del Proyecto y Metodología →</button>
    </section>

    <!-- BRIDGE TO VIEW 3 (REPOSITORY) -->
    <section class="repo-bridge" aria-label="Acceso al repositorio bibliográfico">
      <div>
        <span class="brand-pill" style="margin-bottom:6px;display:inline-block;">Repositorio integrado</span>
        <h2>Explorar el Repositorio Bibliográfico y Tablas Comparadas (28 Fuentes)</h2>
        <p>Acceda a los 22 informes PDF (1.628 págs.), los 6 acervos estructurados (PISA, EAG, EF EPI, WEF, PNUD AILA y OMPI GII), los microdatos OCDE GES-AI (62 países) y el unificador interactivo de 28 subtemas.</p>
      </div>
      <button type="button" class="action-btn gold" id="btnGoToRepoBottom" style="padding:12px 18px;font-size:0.9rem;">Abrir Repositorio Bibliográfico →</button>
    </section>

    <!-- AUTHORSHIP & DUAL LICENSING FOOTER -->
    <footer class="legal-footer" id="licencias-legales" role="contentinfo">
      <h3>Autoría intelectual, filiación institucional y licenciamiento abierto dual</h3>
      <div class="legal-grid">
        <div class="legal-box">
          <strong>Autoría y filiación</strong><br>
          <strong>Agustín Gómez Meléndez</strong> · Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica (UCR).<br><br>
          <strong>Cita APA 7:</strong> <span id="apaSuggestedFooter" style="font-size:0.78rem;color:#CBD5E1;"></span>
        </div>
        <div class="legal-box">
          <strong>Contenido y datos: CC BY 4.0</strong><br>
          Textos, gráficos, árbol de decisiones, glosario y tablas derivadas bajo <a href="https://creativecommons.org/licenses/by/4.0/deed.es" target="_blank" rel="noopener"><strong>Creative Commons Atribución 4.0 Internacional (CC BY 4.0)</strong></a> (<a href="LICENSE-CC-BY-4.0.md" target="_blank" rel="noopener"><code>LICENSE-CC-BY-4.0.md</code></a>).
        </div>
        <div class="legal-box">
          <strong>Código fuente: Licencia MIT</strong><br>
          HTML5, CSS3, JavaScript y scripts Python bajo <a href="LICENSE-MIT.txt" target="_blank" rel="noopener"><strong>Licencia MIT</strong></a> (© 2026 Agustín Gómez Meléndez, CIOdD-UCR). Transparencia AID en <a href="bitacora_uso_ia.md" target="_blank" rel="noopener"><code>bitacora_uso_ia.md</code></a> · <a href="https://github.com/agmelendez/ia-2030-2040-costarica" target="_blank" rel="noopener">Repositorio GitHub ↗</a>.
        </div>
      </div>
    </footer>
  </main>
</div>

<!-- ====================================================================== -->
<!-- VISTA 1 (PREDEFINIDA): INICIO DEL PROYECTO, HIPÓTESIS Y METODOLOGÍA    -->
<!-- ====================================================================== -->
<div id="view-inicio" class="view-panel active">
  <div class="inicio-wrap">
    <section class="inicio-hero">
      <span class="brand-pill">Inicio del Proyecto · Hipótesis y Guía Metodológica Visual</span>
      <h1>Costa Rica frente a la inteligencia artificial (2030–2040): origen, método y hoja de ruta</h1>
      <p>
        Esta portada explica en lenguaje claro y visual las <strong>hipótesis de partida</strong> que desencadenaron la investigación, el <strong>proceso de métodos mixtos</strong>, las <strong>fuentes primarias e internacionales consultadas</strong>, los <strong>modelos analíticos empleados</strong>, cómo interpretar los <strong>diagramas de decisiones</strong> y el <strong>alcance exacto</strong> del estudio.
      </p>
      <div class="hero-cta-row" style="margin-bottom:18px;">
        <button type="button" class="hero-btn-primary" data-jump-view="prospectiva" data-jump-sec="fase-arbol" data-jump-tree="map">🇨🇷 Ir al Análisis Prospectivo de Costa Rica →</button>
        <button type="button" class="hero-btn-sec" data-jump-view="prospectiva" data-jump-sec="fase-simulador">🎛 Abrir Simulador 2030–2040</button>
        <button type="button" class="hero-btn-sec" data-jump-view="repositorio" data-jump-sec="">📚 Explorar Repositorio (28 Fuentes)</button>
        <a class="hero-btn-sec" href="https://github.com/agmelendez/ia-2030-2040-costarica" target="_blank" rel="noopener" style="text-decoration:none;border-color:rgba(251,185,44,0.65);color:#FFE8AE;">💻 GitHub · Clonar y Descargar Datos ↗</a>
      </div>
      <div class="stat-pill-row">
        <span class="stat-pill"><strong>28</strong> fuentes catalogadas</span>
        <span class="stat-pill"><strong>52</strong> indicadores CR/ALC con IC 95 %</span>
        <span class="stat-pill"><strong>12</strong> factores MICMAC</span>
        <span class="stat-pill"><strong>5</strong> destinos divergentes 2040</span>
        <span class="stat-pill"><strong>8</strong> palancas simulables</span>
        <span class="stat-pill"><strong>Autor:</strong> Agustín Gómez Meléndez (CIOdD-UCR)</span>
      </div>
    </section>

    <!-- 0. HIPÓTESIS DE PARTIDA QUE DESENCADENARON LA INVESTIGACIÓN -->
    <section class="chapter" id="inicio-hipotesis">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">0. Punto de partida · Hipótesis que originaron la investigación</span>
          <h2>La pregunta detonante y las tres hipótesis sometidas a prueba</h2>
        </div>
        <span class="badge obs">Contrastadas con 52 indicadores oficiales</span>
      </div>
      <p class="punchline">
        Todo este proyecto nace de una preocupación empírica concreta: evitar confundir la popularidad visible de los chatbots con una verdadera transformación productiva del país.
      </p>

      <div class="hyp-origin-quote">
        <div class="hq-kicker">Hipótesis central de partida (Agustín Gómez Meléndez · CIOdD-UCR)</div>
        <blockquote>
          «Costa Rica está llegando tarde al proceso de transformación digital productiva y al acceso equitativo a la alfabetización en inteligencia artificial en su población; el alto uso individual de herramientas de IA no significa adopción organizacional ni competencia técnica real, y la forma en que se desarrollen los modelos globales condicionará decisivamente las oportunidades y riesgos del país hacia 2030 y 2040.»
        </blockquote>
      </div>

      <div class="hyp-origin-grid">
        <article class="hyp-origin-card">
          <span class="ho-num">Hipótesis operativa 1 · Rezago estructural</span>
          <h3>Atraso acumulado en equipamiento, competencias base y talento</h3>
          <p>
            Se planteó que el país enfrenta la ola de la IA sobre brechas previas sin cerrar: hogares sin computadora (<strong>43,8 %</strong>, <button type="button" class="gloss-term" data-gloss="IC 95 %">IC 95 %</button> [42,6 %; 45,0 %]), bajas habilidades computacionales (<strong>22,9/100</strong>), rezago en Matemática <button type="button" class="gloss-term" data-gloss="PISA">PISA 2025</button> (<strong>387,1 pts</strong>; 69,5 % bajo Nivel 2), <strong>35 %</strong> de jóvenes sin secundaria, retroceso en inglés <button type="button" class="gloss-term" data-gloss="EF EPI">EF EPI</button> (<strong>488 pts</strong>, −46 pts en 2 años), baja I+D (<strong>0,29 % del PIB</strong>) y carencia de cómputo e institucionalidad estatal (<button type="button" class="gloss-term" data-gloss="AILA">PNUD AILA</button>).
          </p>
          <div class="hyp-origin-verdict">✓ Confirmada en toda la tubería (15 años a adultos) · Ventana demográfica −28 % aún abierta</div>
        </article>

        <article class="hyp-origin-card h2">
          <span class="ho-num">Hipótesis operativa 2 · Uso ≠ Adopción</span>
          <h3>Usar chatbots no equivale a adopción productiva ni gobernanza</h3>
          <p>
            Se propuso distinguir entre probar herramientas generativas y transformar empresas o servicios públicos. La evidencia confirma una brecha de <strong>7,7 veces</strong>: Costa Rica lidera el uso individual en línea de América Latina (<strong>79,8 %</strong> en <button type="button" class="gloss-term" data-gloss="GES-AI">OCDE GES-AI</button>; 50,1 % en adolescentes PISA), pero solo <strong>10,3 %</strong> de empresas adopta IA (<strong>8,1 %</strong> en pequeñas, CEPAL), apenas <strong>7,2 %</strong> tiene reglas laborales y <strong>79,3 %</strong> de personas expertas reporta ausencia de marco ético formal (PNUD AILA).
          </p>
          <div class="hyp-origin-verdict">✓ Confirmada (fractura dual: #1 mundial IED high-tech vs #95 Capital Humano en OMPI GII)</div>
        </article>

        <article class="hyp-origin-card h3">
          <span class="ho-num">Hipótesis operativa 3 · Condicionamiento externo</span>
          <h3>La trayectoria de los modelos globales definirá la ventana país</h3>
          <p>
            Se postuló que Costa Rica no decide en el vacío: el ritmo y arquitectura de los modelos globales —carrera cerrada rápida (<button type="button" class="gloss-term" data-gloss="AI-2027">AI-2027</button>), modelos livianos abiertos (<button type="button" class="gloss-term" data-gloss="Small AI">Small AI</button>) o gobernanza internacional (<button type="button" class="gloss-term" data-gloss="AI-2040">AI-2040: Plan A</button>)— interactúan con la disrupción regional de habilidades (<button type="button" class="gloss-term" data-gloss="WEF">WEF ALC</button>: +83 pp en IA y 21 % escasez bilingüe) y determinan un corredor macroeconómico de <strong>20,6×</strong> (+0,27 % a +5,57 % del PIB a 10 años, BID).
          </p>
          <div class="hyp-origin-verdict">✓ Respaldada estructuralmente (fuerza motriz #1 en MICMAC · Ventana crítica 2026–2030)</div>
        </article>
      </div>

      <div style="margin-top:14px;display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding-top:12px;border-top:1px solid var(--border);">
        <span style="font-size:0.83rem;color:var(--muted);">¿Desea ver el contraste completo con evidencia a favor, matices, contraevidencia y cascada de 18 indicadores?</span>
        <button type="button" class="mini-btn" data-jump-view="prospectiva" data-jump-sec="fase-hipotesis">Ver contraste empírico en Fase 2 →</button>
      </div>
    </section>

    <!-- 1. PIPELINE METODOLÓGICO VISUAL (SVG) -->
    <section class="chapter">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">1. Metodología paso a paso</span>
          <h2>Flujo de investigación de métodos mixtos (del dato crudo al escenario 2040)</h2>
        </div>
        <span class="badge obs">100 % reproducible y trazable</span>
      </div>
      <p class="punchline">
        Cada cifra de la plataforma sigue una cadena auditable en cinco fases —separando siempre los datos observados de las trayectorias prospectivas ilustrativas.
      </p>
      <div class="svg-frame">
        <svg viewBox="0 0 1120 212" role="img" aria-label="Diagrama metodológico en cinco pasos del proyecto prospectivo">
          <rect width="1120" height="212" fill="#FFFFFF"/>
          <!-- Connectors -->
          <g stroke="#003B7A" stroke-width="2.6" fill="none">
            <line x1="208" y1="96" x2="234" y2="96"/>
            <line x1="426" y1="96" x2="452" y2="96"/>
            <line x1="644" y1="96" x2="670" y2="96"/>
            <line x1="862" y1="96" x2="888" y2="96"/>
          </g>
          <g fill="#003B7A">
            <polygon points="236,96 227,91 227,101"/>
            <polygon points="454,96 445,91 445,101"/>
            <polygon points="672,96 663,91 663,101"/>
            <polygon points="890,96 881,91 881,101"/>
          </g>
          <!-- Step 1 -->
          <rect x="16" y="34" width="192" height="126" rx="12" fill="#EFF6FF" stroke="#003B7A" stroke-width="2"/>
          <rect x="16" y="34" width="192" height="26" rx="10" fill="#00205B"/>
          <text x="112" y="51" font-size="10.2" font-family="monospace" font-weight="800" fill="#FBB92C" text-anchor="middle">PASO 1 · CORPUS</text>
          <text x="112" y="82" font-size="11.5" font-weight="800" fill="#00205B" text-anchor="middle">Integración de fuentes</text>
          <text x="112" y="101" font-size="9.6" fill="#334155" text-anchor="middle">22 informes PDF (1.628 págs.)</text>
          <text x="112" y="117" font-size="9.6" fill="#334155" text-anchor="middle">+ 6 acervos (PISA, EAG, EF,</text>
          <text x="112" y="133" font-size="9.6" fill="#334155" text-anchor="middle">WEF, AILA, GII) + INEC/MICITT</text>

          <!-- Step 2 -->
          <rect x="236" y="34" width="190" height="126" rx="12" fill="#ECFDF5" stroke="#047857" stroke-width="2"/>
          <rect x="236" y="34" width="190" height="26" rx="10" fill="#047857"/>
          <text x="331" y="51" font-size="10.2" font-family="monospace" font-weight="800" fill="#FFFFFF" text-anchor="middle">PASO 2 · AUDITORÍA</text>
          <text x="331" y="82" font-size="11.5" font-weight="800" fill="#064E3B" text-anchor="middle">Limpieza e IC 95 %</text>
          <text x="331" y="101" font-size="9.6" fill="#334155" text-anchor="middle">Cálculo de EE, BRR-Fay, Kish,</text>
          <text x="331" y="117" font-size="9.6" fill="#334155" text-anchor="middle">IC Wilson e IC JRC. Exclusión</text>
          <text x="331" y="133" font-size="9.6" fill="#334155" text-anchor="middle">de anomalías QA y rupturas.</text>

          <!-- Step 3 -->
          <rect x="454" y="34" width="190" height="126" rx="12" fill="#FFFBEB" stroke="#B45309" stroke-width="2"/>
          <rect x="454" y="34" width="190" height="26" rx="10" fill="#B45309"/>
          <text x="549" y="51" font-size="10.2" font-family="monospace" font-weight="800" fill="#FFFFFF" text-anchor="middle">PASO 3 · ESTRUCTURA</text>
          <text x="549" y="82" font-size="11.5" font-weight="800" fill="#78350F" text-anchor="middle">Hipótesis y MICMAC</text>
          <text x="549" y="101" font-size="9.6" fill="#334155" text-anchor="middle">Contraste empírico (favor vs</text>
          <text x="549" y="117" font-size="9.6" fill="#334155" text-anchor="middle">matices) y matriz 12×12 de</text>
          <text x="549" y="133" font-size="9.6" fill="#334155" text-anchor="middle">fuerzas motrices vs resultados.</text>

          <!-- Step 4 -->
          <rect x="672" y="34" width="190" height="126" rx="12" fill="#F5F3FF" stroke="#6D28D9" stroke-width="2"/>
          <rect x="672" y="34" width="190" height="26" rx="10" fill="#6D28D9"/>
          <text x="767" y="51" font-size="10.2" font-family="monospace" font-weight="800" fill="#FFFFFF" text-anchor="middle">PASO 4 · BIFURCACIONES</text>
          <text x="767" y="82" font-size="11.5" font-weight="800" fill="#4C1D95" text-anchor="middle">Árbol Divergente</text>
          <text x="767" y="101" font-size="9.6" fill="#334155" text-anchor="middle">Dependencia de trayectoria</text>
          <text x="767" y="117" font-size="9.6" fill="#334155" text-anchor="middle">(bloquea saltos irreales) →</text>
          <text x="767" y="133" font-size="9.6" fill="#334155" text-anchor="middle">5 destinos separados (A–E).</text>

          <!-- Step 5 -->
          <rect x="890" y="34" width="212" height="126" rx="12" fill="#EFF6FF" stroke="#00205B" stroke-width="2.5"/>
          <rect x="890" y="34" width="212" height="26" rx="10" fill="#00205B"/>
          <text x="996" y="51" font-size="10.2" font-family="monospace" font-weight="800" fill="#FBB92C" text-anchor="middle">PASO 5 · SIMULACIÓN</text>
          <text x="996" y="82" font-size="11.5" font-weight="800" fill="#00205B" text-anchor="middle">8 Palancas y Vigilancia</text>
          <text x="996" y="101" font-size="9.6" fill="#334155" text-anchor="middle">Sensibilidad 2026→2040</text>
          <text x="996" y="117" font-size="9.6" fill="#334155" text-anchor="middle">acotada al corredor BID +</text>
          <text x="996" y="133" font-size="9.6" fill="#334155" text-anchor="middle">6 señales tempranas y APA 7.</text>

          <text x="560" y="192" font-size="9.6" font-family="monospace" fill="#475569" text-anchor="middle">Base relacional SQLite (28 tablas) · 83 registros de evidencia (EV-001 a EV-083) · 21 afirmaciones trazadas (CLM-001 a CLM-021)</text>
        </svg>
      </div>
    </section>

    <!-- 2. FUENTES CONSULTADAS (4 CAPAS DE EVIDENCIA) -->
    <section class="chapter">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">2. Fuentes consultadas</span>
          <h2>Cuatro capas de evidencia trianguladas (nacional, internacional y frontera)</h2>
        </div>
        <span class="badge est">28 fuentes catalogadas + encuestas nacionales</span>
      </div>
      <div class="layers-grid">
        <div class="layer-card">
          <div class="layer-num">Capa 1 · Evidencia Nacional Primaria</div>
          <h3>Encuestas y registros de Costa Rica</h3>
          <ul>
            <li><strong>INEC:</strong> ENAHO (2016–2025, <code>n = 10.588</code>), ECE (III-2026, 31 trimestres), ENIGH (2024) y ENAMEH (2025, 494.564 microempresas).</li>
            <li><strong>MICITT:</strong> Habilidades computacionales (2025), Usos de Internet (2025), Percepción CyT (2024), Indicadores CTI (2024) y <em>Del bit/s al PIB</em> (2026).</li>
            <li><strong>PNUD AILA Costa Rica (marzo 2026):</strong> Encuestas a personas expertas (<code>n = 36</code>) y partes interesadas (<code>n = 45</code>).</li>
            <li><strong>UCR / CONARE:</strong> Estudios CIOdD-UCR, serie PROSIC (2006–2025) e Informe Estado de la Nación (PEN 2026).</li>
          </ul>
        </div>
        <div class="layer-card c2">
          <div class="layer-num">Capa 2 · Evaluaciones Longitudinales</div>
          <h3>Capital humano, idiomas e innovación</h3>
          <ul>
            <li><strong>OCDE PISA 2018–2025:</strong> Microdatos auditados de Costa Rica (<code>n = 6.881</code>, 202 centros) + <em>Mundo Digital</em> e IA generativa.</li>
            <li><strong>OCDE Education at a Glance 2026:</strong> Escolaridad, NEET, financiamiento público y proyección demográfica 2024–2033 (<code>−28 %</code>).</li>
            <li><strong>EF EPI 2011–2026:</strong> Serie homogénea 1–800, paneles balanceados (94 y 41 países), 4 habilidades y subregiones CR.</li>
            <li><strong>OMPI Global Innovation Index (2011–2026):</strong> Auditoría CIOdD v2.1 (33/33 visual), UE-27 constante e IC JRC.</li>
            <li><strong>WEF Future of Jobs (2023–2027):</strong> Referencia regional ALC de habilidades y reconversión (CR ausente).</li>
          </ul>
        </div>
        <div class="layer-card c3">
          <div class="layer-num">Capa 3 · Encuesta Global IA y Telemetría</div>
          <h3>Laboratorios de IA y 22 informes PDF</h3>
          <ul>
            <li><strong>OCDE GES-AI (dic. 2026):</strong> Microdatos ponderados de 62 países (<code>n = 71.652</code>; CR <code>n = 1.000</code>, <code>n_eff = 251,8</code>).</li>
            <li><strong>Laboratorios de IA:</strong> <em>Anthropic Economic Index</em> (Claude), <em>OpenAI Signals v3.0</em> (ChatGPT) y <em>Microsoft AI Diffusion Q2 2026</em>.</li>
            <li><strong>Organismos regionales y globales:</strong> 22 informes PDF indexados (1.628 págs.): BID (corredor PIB), CEPAL (adopción empresarial), CEPAL-ILPES (prospectiva pública), Banco Mundial (<em>Small AI</em>) y UNESCO IESALC.</li>
          </ul>
        </div>
        <div class="layer-card c4">
          <div class="layer-num">Capa 4 · Frontera Prospectiva Global</div>
          <h3>Referentes externos de modelos</h3>
          <ul>
            <li><strong>AI 2027 (<code>ai-2027.com</code>):</strong> Modela una carrera acelerada hacia agentes autónomos cerrados (2026–2027) y compresión temporal.</li>
            <li><strong>AI 2040: Plan A (<code>ai-2040.com</code>):</strong> Modela acuerdos verificables de cómputo y transparencia (2030–2040) que amplían la ventana de convergencia.</li>
            <li><strong>Separación estricta:</strong> Registrados como insumos prospectivos externos, nunca confundidos con datos empíricos observados.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 3. MODELOS UTILIZADOS + DIAGRAMA BÁSICO DE DECISIONES -->
    <section class="chapter">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">3. Modelos y lógica de decisiones</span>
          <h2>Modelos analíticos utilizados y cómo leer las bifurcaciones</h2>
        </div>
        <span class="badge sim">Claridad conceptual sin cajas negras</span>
      </div>
      <div class="models-grid">
        <div class="model-card">
          <div class="mc-tag">Modelo 1 · Estadística compleja</div>
          <h4>Intervalos de confianza (IC 95 %)</h4>
          <p>Bootstrap de Rao-Wu (INEC ECE), réplicas BRR-Fay + 10 valores plausibles (PISA 2025), tamaño efectivo de Kish + Wilson (OCDE GES-AI y PNUD AILA) e IC de rango JRC (OMPI GII).</p>
        </div>
        <div class="model-card">
          <div class="mc-tag">Modelo 2 · Cuasiexperimento</div>
          <h4>Triple diferencia juvenil (DDD)</h4>
          <p>Réplica del <em>Stanford Canaries Dashboard</em> sobre 31 trimestres ECE (2019–2026) comparando empleo juvenil (22–25 años) en ocupaciones expuestas frente a poco expuestas, con cálculo de potencia (EMD).</p>
        </div>
        <div class="model-card">
          <div class="mc-tag">Modelo 3 · Estructural</div>
          <h4>Matriz MICMAC (12 factores)</h4>
          <p>Clasifica variables según su influencia emitida y dependencia recibida para identificar qué factores mueven el sistema (Modelos globales, PISA/educación y Gobernanza).</p>
        </div>
        <div class="model-card">
          <div class="mc-tag">Modelo 4 · Morfológico</div>
          <h4>Dependencia de trayectoria</h4>
          <p>Impide combinaciones incoherentes: sin base educativa ni gobernanza estatal (AILA), un país no salta a convergencia. Produce 5 destinos terminales excluyentes (Rutas A–E).</p>
        </div>
        <div class="model-card">
          <div class="mc-tag">Modelo 5 · Simulación acotada</div>
          <h4>Laboratorio de 8 palancas</h4>
          <p>Simula trayectorias ilustrativas 2026→2040 ancladas a líneas base observadas y acotadas al corredor PIB del BID (+0,27 % a +5,57 % a 10 años) con bandas de sensibilidad.</p>
        </div>
      </div>

      <h3 style="margin-top:22px;">Esquema básico: ¿por qué las decisiones país bifurcan el futuro hacia destinos distintos?</h3>
      <div class="svg-frame">
        <svg viewBox="0 0 1080 186" role="img" aria-label="Diagrama básico de cómo interactúan fuerza global y decisiones país para generar cinco destinos distintos">
          <rect width="1080" height="186" fill="#FFFFFF"/>
          <!-- Input A -->
          <rect x="16" y="22" width="230" height="58" rx="10" fill="#EFF6FF" stroke="#003B7A" stroke-width="2"/>
          <text x="131" y="45" font-size="10.8" font-weight="800" fill="#00205B" text-anchor="middle">A. Fuerza Externa Global</text>
          <text x="131" y="63" font-size="9.2" fill="#334155" text-anchor="middle">AI-2027 (rápido) · Small AI · Plan A</text>
          <!-- Input B -->
          <rect x="16" y="106" width="230" height="58" rx="10" fill="#FFFBEB" stroke="#B45309" stroke-width="2"/>
          <text x="131" y="129" font-size="10.8" font-weight="800" fill="#78350F" text-anchor="middle">B. Decisiones País (Costa Rica)</text>
          <text x="131" y="147" font-size="9.2" fill="#334155" text-anchor="middle">PISA/Inglés (−28%) · AILA · PyMEs/I+D</text>

          <!-- Merge into Filter -->
          <path d="M 246 51 C 290 51, 290 93, 336 93" fill="none" stroke="#003B7A" stroke-width="2.5"/>
          <path d="M 246 135 C 290 135, 290 93, 336 93" fill="none" stroke="#B45309" stroke-width="2.5"/>

          <!-- Filter Box -->
          <rect x="336" y="44" width="230" height="98" rx="12" fill="#00205B" stroke="#FBB92C" stroke-width="2.5"/>
          <text x="451" y="72" font-size="11" font-weight="800" fill="#FBB92C" text-anchor="middle">FILTRO DE CONSISTENCIA</text>
          <text x="451" y="92" font-size="9.6" fill="#FFFFFF" text-anchor="middle">Dependencia de trayectoria</text>
          <text x="451" y="110" font-size="9" fill="#CBD5E1" text-anchor="middle">Las decisiones previas habilitan</text>
          <text x="451" y="124" font-size="9" fill="#CBD5E1" text-anchor="middle">o bloquean las etapas siguientes</text>

          <!-- Diverging arrows to 3 families / 5 destinations -->
          <path d="M 566 93 C 625 93, 625 36, 686 36" fill="none" stroke="#991B1B" stroke-width="2.6"/>
          <path d="M 566 93 C 625 93, 625 93, 686 93" fill="none" stroke="#475569" stroke-width="2.6"/>
          <path d="M 566 93 C 625 93, 625 150, 686 150" fill="none" stroke="#047857" stroke-width="2.6"/>

          <!-- Outcome 1 -->
          <rect x="686" y="12" width="376" height="48" rx="10" fill="#FEF2F2" stroke="#991B1B" stroke-width="1.8"/>
          <text x="702" y="32" font-size="10.4" font-weight="800" fill="#991B1B">Choque sin reforma → Rutas A y B</text>
          <text x="702" y="48" font-size="9.1" fill="#475569">Fractura Dual o Enclave GAM aislado (riesgo 66–86/100)</text>

          <!-- Outcome 2 -->
          <rect x="686" y="69" width="376" height="48" rx="10" fill="#F8FAFC" stroke="#475569" stroke-width="1.8"/>
          <text x="702" y="89" font-size="10.4" font-weight="800" fill="#334155">Margen externo sin reformas → Ruta C</text>
          <text x="702" y="105" font-size="9.1" fill="#475569">Ventana Histórica Desaprovechada (estancamiento crónico)</text>

          <!-- Outcome 3 -->
          <rect x="686" y="126" width="376" height="48" rx="10" fill="#ECFDF5" stroke="#047857" stroke-width="1.8"/>
          <text x="702" y="146" font-size="10.4" font-weight="800" fill="#047857">Ventana + Pacto País → Rutas D y E</text>
          <text x="702" y="162" font-size="9.1" fill="#475569">Difusión Small AI o Convergencia 2040 (PIB +5,1 % a +6,4 %)</text>
        </svg>
      </div>
    </section>

    <!-- 4. ALCANCE Y LÍMITES EPISTEMOLÓGICOS -->
    <section class="chapter">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">4. Alcance y límites</span>
          <h2>Qué SÍ es y qué NO es este estudio</h2>
        </div>
        <span class="badge obs">Rigor científico y transparencia AID</span>
      </div>
      <div class="scope-grid">
        <div class="scope-box yes">
          <h3 style="color:var(--green);">✓ Qué SÍ ofrece esta plataforma</h3>
          <ul>
            <li><strong>Línea base oficial auditada (2011–2026):</strong> 52 indicadores verificados con IC 95 %, errores estándar y referencias APA 7.ª edición.</li>
            <li><strong>Exploración interactiva de escenarios:</strong> Permite contrastar cómo distintas decisiones país bifurcan el futuro hacia 5 destinos distintos en 2030 y 2040.</li>
            <li><strong>Trazabilidad completa:</strong> Cada afirmación clave está vinculada a su tabla, documento, base SQLite y bitácora transparente de apoyo de IA (Marco AID).</li>
            <li><strong>Ciencia abierta:</strong> Reutilizable y adaptable bajo doble licencia <strong>CC BY 4.0</strong> (análisis y datos) y <strong>MIT</strong> (código fuente).</li>
          </ul>
        </div>
        <div class="scope-box no">
          <h3 style="color:var(--amber);">⚠ Qué NO es (límites explícitos)</h3>
          <ul>
            <li><strong>No son pronósticos deterministas:</strong> Las curvas 2030–2040 del simulador son <em>trayectorias ilustrativas bajo supuestos explícitos</em>, no predicciones exactas del futuro.</li>
            <li><strong>No atribuye causalidad espuria:</strong> Índices compuestos (GII, EF EPI) o expectativas empresariales (WEF) no prueban causalidad directa de una política aislada.</li>
            <li><strong>Vacíos estadísticos declarados:</strong> Costa Rica no tiene perfil país en WEF, carece de ESCS en PISA post-2018 y no aplicó inglés FLA en PISA 2025; PNUD AILA es muestra intencional; EF SET es autoseleccionado; GII tiene comparabilidad limitada por quiebre 2022; EAG A2.2 mujeres 2025 fue excluida (Grado D).</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 5. ACCESO DIRECTO A LAS FUNCIONALIDADES -->
    <section class="chapter">
      <div class="chapter-head">
        <div>
          <span class="chapter-num">5. Ir a las funcionalidades</span>
          <h2>Seleccione por dónde desea navegar la plataforma</h2>
        </div>
        <span class="badge est">6 módulos interactivos listos</span>
      </div>
      <div class="launch-grid">
        <button type="button" class="launch-card" data-jump-view="prospectiva" data-jump-sec="fase-arbol" data-jump-tree="map">
          <span class="lc-top">MÓDULO 1 · PREDEFINIDO</span>
          <span class="lc-title">🌳 Árbol Divergente Completo (5 Destinos)</span>
          <span class="lc-desc">Compare las 5 trayectorias causales (Rutas A–E) y sus reglas de dependencia de trayectoria.</span>
        </button>
        <button type="button" class="launch-card" data-jump-view="prospectiva" data-jump-sec="fase-arbol" data-jump-tree="guided">
          <span class="lc-top">MÓDULO 2 · PASO A PASO</span>
          <span class="lc-title">🧭 Recorrido Guiado (Estilo AI-2040)</span>
          <span class="lc-desc">Responda decisión por decisión viendo qué rutas se habilitan o se bloquean en el mapa.</span>
        </button>
        <button type="button" class="launch-card" data-jump-view="prospectiva" data-jump-sec="fase-evidencia">
          <span class="lc-top">MÓDULO 3 · EVIDENCIA VISUAL</span>
          <span class="lc-title">📊 Seis Gráficos de Diagnóstico Nacional</span>
          <span class="lc-desc">Explore INEC, MICITT, PISA 2025, EAG 2026, EF EPI, WEF, PNUD AILA y OMPI GII.</span>
        </button>
        <button type="button" class="launch-card" data-jump-view="prospectiva" data-jump-sec="fase-micmac">
          <span class="lc-top">MÓDULO 4 · ESTRUCTURAL</span>
          <span class="lc-title">🕸 Plano de Fuerzas Motrices (MICMAC)</span>
          <span class="lc-desc">Inspeccione los 12 factores estructurales que comandan el ecosistema costarricense.</span>
        </button>
        <button type="button" class="launch-card" data-jump-view="prospectiva" data-jump-sec="fase-simulador">
          <span class="lc-top">MÓDULO 5 · SENSIBILIDAD</span>
          <span class="lc-title">🎛 Simulador de 8 Palancas (2030–2040)</span>
          <span class="lc-desc">Modifique variables en vivo y exporte su propio escenario en JSON o CSV.</span>
        </button>
        <button type="button" class="launch-card" data-jump-view="repositorio" data-jump-sec="">
          <span class="lc-top">MÓDULO 6 · INSUMOS Y DATOS</span>
          <span class="lc-title">📚 Repositorio Bibliográfico (28 Fuentes)</span>
          <span class="lc-desc">Busque los 22 PDFs, 6 acervos, microdatos OCDE GES-AI (62 países) y 28 subtemas.</span>
        </button>
      </div>

      <div class="repro-banner" id="inicio-reproducibilidad">
        <span class="brand-pill">Ciencia Abierta y Reproducibilidad · GitHub</span>
        <h3>Clonar el repositorio, descargar los datos CSV y replicar todos los resultados paso a paso</h3>
        <p>
          Todo el paquete científico —protocolo (<code>01_charter/</code>), bibliografía APA 7 y BibTeX (<code>02_corpus/</code>), matrices de evidencia (<code>03_evidence/</code>), <strong>25 archivos CSV procesados y 11 scripts en Python 3 estándar</strong> sin dependencias externas (<code>04_analysis/</code>), bitácora de IA (<code>05_ia_registro/</code>) y auditoría (<code>07_auditoria/</code>)— está disponible públicamente en GitHub para inspección, descarga y replicación completa en un solo comando:
        </p>
        <div class="repro-cmd">git clone https://github.com/agmelendez/ia-2030-2040-costarica.git &amp;&amp; cd ia-2030-2040-costarica &amp;&amp; python3 reproducir_todo.py</div>
        <div class="repro-links">
          <a class="repro-btn-main" href="https://github.com/agmelendez/ia-2030-2040-costarica" target="_blank" rel="noopener">💻 Ir al Repositorio en GitHub ↗</a>
          <a class="repro-btn-sec" href="https://github.com/agmelendez/ia-2030-2040-costarica/archive/refs/heads/main.zip" target="_blank" rel="noopener">⬇ Descargar proyecto completo (.ZIP)</a>
          <a class="repro-btn-sec" href="https://github.com/agmelendez/ia-2030-2040-costarica#3-gu%C3%ADa-paso-a-paso-para-clonar-y-replicar-los-resultados" target="_blank" rel="noopener">📋 Guía paso a paso (README) ↗</a>
          <a class="repro-btn-sec" href="https://github.com/agmelendez/ia-2030-2040-costarica/blob/main/02_corpus/referencias_proyecto.bib" target="_blank" rel="noopener">📎 Bibliografía BibTeX (.bib) ↗</a>
          <a class="repro-btn-sec" href="https://github.com/agmelendez/ia-2030-2040-costarica/tree/main/04_analysis" target="_blank" rel="noopener">📊 Carpeta CSV y Scripts Python ↗</a>
        </div>
      </div>
    </section>

    <footer class="legal-footer" style="margin-bottom:0;" role="contentinfo">
      <h3>Autoría intelectual, filiación institucional y licenciamiento abierto dual</h3>
      <div class="legal-grid">
        <div class="legal-box">
          <strong>Autoría y filiación</strong><br>
          <strong>Agustín Gómez Meléndez</strong> · Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica (UCR) · Diciembre de 2026.
        </div>
        <div class="legal-box">
          <strong>Contenido y datos: CC BY 4.0</strong><br>
          Textos, gráficos, diagramas, glosario y datos derivados bajo <a href="https://creativecommons.org/licenses/by/4.0/deed.es" target="_blank" rel="noopener"><strong>CC BY 4.0 Internacional</strong></a> (<a href="LICENSE-CC-BY-4.0.md" target="_blank" rel="noopener">ver licencia</a>).
        </div>
        <div class="legal-box">
          <strong>Código y transparencia AID</strong><br>
          Código fuente bajo <a href="LICENSE-MIT.txt" target="_blank" rel="noopener"><strong>Licencia MIT</strong></a> · Bitácora AID en <a href="bitacora_uso_ia.md" target="_blank" rel="noopener"><code>bitacora_uso_ia.md</code></a> · <a href="https://github.com/agmelendez/ia-2030-2040-costarica" target="_blank" rel="noopener">GitHub ↗</a>.
        </div>
      </div>
    </footer>
  </div>
</div>

<!-- ====================================================================== -->
<!-- VISTA 3 (INTEGRADA): REPOSITORIO BIBLIOGRÁFICO (28 FUENTES)            -->
<!-- ====================================================================== -->
<div id="view-repositorio" class="view-panel">
  <div class="repo-view-wrap">
    <div class="repo-top-strip">
      <div>
        <strong style="color:var(--navy);font-size:1.03rem;">Repositorio Bibliográfico e Insumos Internacionales y Regionales</strong>
        <div style="font-size:0.82rem;color:var(--muted);">28 fuentes catalogadas (22 PDFs + PISA, EAG, EF EPI, WEF, PNUD AILA y OMPI GII) · OCDE GES-AI (n=71.652) · Autoría: Agustín Gómez Meléndez (CIOdD-UCR)</div>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button type="button" class="action-btn sec" id="btnBackToProsp">← Volver al Recorrido Prospectivo</button>
        <a class="action-btn gold" href="repositorio_bibliografico.html" target="_blank" rel="noopener" style="text-decoration:none;">Abrir en pestaña aparte ↗</a>
      </div>
    </div>
    <iframe id="repoIframe" class="repo-iframe" title="Repositorio Bibliográfico e Insumos"></iframe>
  </div>
</div>

<script>
const DATA = {DATA_SCRIPT};

// ==================== 1. VIEW SWITCHER (3 VIEWS) & READING DENSITY ====================
let repoLoaded = false;
function switchPlatformView(viewName, scrollToSection) {{
  const views = {{ inicio: 'view-inicio', prospectiva: 'view-prospectiva', repositorio: 'view-repositorio' }};
  const btns  = {{ inicio: 'btnModeInicio', prospectiva: 'btnModeProsp', repositorio: 'btnModeRepo' }};
  Object.keys(views).forEach(k => {{
    const isAct = k === viewName;
    document.getElementById(views[k]).classList.toggle('active', isAct);
    document.getElementById(btns[k]).classList.toggle('active', isAct);
    document.getElementById(btns[k]).setAttribute('aria-selected', String(isAct));
  }});
  if (viewName === 'repositorio' && !repoLoaded) {{
    document.getElementById('repoIframe').src = 'repositorio_bibliografico.html';
    repoLoaded = true;
  }}
  if (scrollToSection) {{
    setTimeout(() => {{
      const el = document.getElementById(scrollToSection);
      if (el) el.scrollIntoView({{ behavior: 'smooth' }});
    }}, 60);
  }} else {{
    window.scrollTo({{ top: 0, behavior: 'smooth' }});
  }}
}}
document.getElementById('btnModeInicio').addEventListener('click', () => switchPlatformView('inicio'));
document.getElementById('btnModeProsp').addEventListener('click', () => switchPlatformView('prospectiva'));
document.getElementById('btnModeRepo').addEventListener('click', () => switchPlatformView('repositorio'));
document.getElementById('btnGoToInicioAfterCR').addEventListener('click', () => switchPlatformView('inicio'));
document.getElementById('btnGoToRepoBottom').addEventListener('click', () => switchPlatformView('repositorio'));
document.getElementById('btnBackToProsp').addEventListener('click', () => switchPlatformView('prospectiva'));

document.querySelectorAll('[data-jump-view]').forEach(card => {{
  card.addEventListener('click', () => {{
    const v = card.dataset.jumpView, sec = card.dataset.jumpSec, tr = card.dataset.jumpTree;
    if (tr) switchTreeMode(tr);
    switchPlatformView(v, sec || null);
  }});
}});

// Visual Light vs Full Technical Detail Switcher
function setDensity(fullMode) {{
  document.getElementById('btnDensLight').classList.toggle('active', !fullMode);
  document.getElementById('btnDensFull').classList.toggle('active', fullMode);
  document.querySelectorAll('details.tech-drawer').forEach(d => {{ d.open = fullMode; }});
}}
document.getElementById('btnDensLight').addEventListener('click', () => setDensity(false));
document.getElementById('btnDensFull').addEventListener('click', () => setDensity(true));

// Scroll progress & stepper
window.addEventListener('scroll', () => {{
  const h = document.documentElement;
  document.getElementById('readProgress').style.width = Math.min(100, Math.max(0, (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) * 100)) + '%';
  if (!document.getElementById('view-prospectiva').classList.contains('active')) return;
  const sections = ['fase-arbol','fase-hipotesis','fase-evidencia','fase-micmac','fase-simulador','fase-datos'];
  let active = sections[0];
  for (const id of sections) {{
    const el = document.getElementById(id);
    if (el && el.getBoundingClientRect().top <= 165) active = id;
  }}
  document.querySelectorAll('.step-link').forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + active));
}});

// ==================== 2. GLOSSARY TOOLTIPS + MODAL ====================
const GLOSS_MAP = {{}};
DATA.glosario.forEach(g => {{ GLOSS_MAP[g.key] = g; }});
const tipEl = document.getElementById('floatingTip');
function showTooltip(target) {{
  const g = GLOSS_MAP[target.dataset.gloss];
  if (!g) return;
  document.getElementById('ftCat').textContent = g.cat;
  document.getElementById('ftFull').textContent = `${{g.term}} — ${{g.full}}`;
  document.getElementById('ftDef').textContent = g.def;
  tipEl.classList.add('visible');
  tipEl.setAttribute('aria-hidden', 'false');
  const r = target.getBoundingClientRect();
  const tw = tipEl.offsetWidth || 320, th = tipEl.offsetHeight || 110;
  let left = Math.max(12, Math.min(window.innerWidth - tw - 12, r.left + r.width / 2 - tw / 2));
  let top = r.top - th - 10;
  if (top < 66) top = r.bottom + 10;
  tipEl.style.left = left + 'px'; tipEl.style.top = top + 'px';
}}
function hideTooltip() {{ tipEl.classList.remove('visible'); tipEl.setAttribute('aria-hidden', 'true'); }}
function bindTooltips(root) {{
  (root || document).querySelectorAll('.gloss-term').forEach(btn => {{
    if (btn.dataset.bound) return;
    btn.dataset.bound = '1';
    btn.addEventListener('mouseenter', () => showTooltip(btn));
    btn.addEventListener('mouseleave', hideTooltip);
    btn.addEventListener('focus', () => showTooltip(btn));
    btn.addEventListener('blur', hideTooltip);
    btn.addEventListener('click', e => {{ e.preventDefault(); e.stopPropagation(); openGlossaryWithTerm(btn.dataset.gloss); }});
  }});
}}
const glossDialog = document.getElementById('glossaryDialog');
function renderGlossaryModal() {{
  const q = document.getElementById('glossSearch').value.trim().toLowerCase();
  const cat = document.getElementById('glossCatFilter').value;
  const items = DATA.glosario.filter(g => (cat === 'ALL' || g.cat === cat) && (!q || (g.term + ' ' + g.full + ' ' + g.def).toLowerCase().includes(q)));
  document.getElementById('glossaryList').innerHTML = items.map(g => `
    <div class="gm-item"><div style="font-family:var(--mono);font-size:0.67rem;color:var(--muted);text-transform:uppercase;">${{g.cat}}</div>
    <div class="gm-term">${{g.term}}</div><div class="gm-full">${{g.full}}</div><p class="gm-def">${{g.def}}</p></div>
  `).join('') || '<p style="color:var(--muted);">Sin resultados.</p>';
}}
function openGlossaryWithTerm(key) {{
  hideTooltip();
  document.getElementById('glossCatFilter').value = 'ALL';
  document.getElementById('glossSearch').value = key && GLOSS_MAP[key] ? GLOSS_MAP[key].term : '';
  renderGlossaryModal();
  if (typeof glossDialog.showModal === 'function') glossDialog.showModal();
}}
document.getElementById('openGlossaryBtn').addEventListener('click', () => openGlossaryWithTerm(''));
document.getElementById('closeGlossaryBtn').addEventListener('click', () => glossDialog.close());
glossDialog.addEventListener('click', e => {{ if (e.target === glossDialog) glossDialog.close(); }});
document.getElementById('glossSearch').addEventListener('input', renderGlossaryModal);
document.getElementById('glossCatFilter').addEventListener('change', renderGlossaryModal);
[...new Set(DATA.glosario.map(g => g.cat))].forEach(cat => {{
  const opt = document.createElement('option'); opt.value = cat; opt.textContent = cat;
  document.getElementById('glossCatFilter').appendChild(opt);
}});
document.getElementById('apaSuggestedFooter').textContent = DATA.meta.cita_sugerida_apa7;
document.getElementById('btnCopyApaTop').addEventListener('click', () => {{
  navigator.clipboard?.writeText(DATA.meta.cita_sugerida_apa7).then(() => {{
    const b = document.getElementById('btnCopyApaTop'); b.textContent = '✓ Cita copiada';
    setTimeout(() => b.textContent = '📋 Copiar cita APA 7', 2400);
  }});
}});

// ==================== 3. TRUE DIVERGENT DECISION TREE (OPTION 1 + OPTION 2) ====================
const ROUTES_DEF = {{
  A: {{
    code: 'A', idx: 0, color: '#991B1B', short: 'Ruta A · Fractura Dual',
    title: 'Ruta A · Fractura Dual y Dependencia Algorítmica',
    nodes: ['root', 'g_race', 'm_race_inercia', 'p_fractura', 'dest_A'],
    constraint: 'Dependencia de trayectoria: bajo carrera cerrada (AI-2027) e inercia educativa/regulatoria, NO es estructuralmente viable saltar a un ecosistema PyME e I+D convergente; el choque externo erosiona incluso el sector bilingüe.',
    desc: 'Choque rápido de agentes propietarios (AI-2027) combinado con recorte educativo (4,7 % PIB, PISA 387), caída de inglés (EF EPI <475) y vacío ético/cómputo (PNUD AILA). Se amplía la fractura social y cae la atracción de inversión.'
  }},
  B: {{
    code: 'B', idx: 1, color: '#B45309', short: 'Ruta B · Enclave Dual',
    title: 'Ruta B · Enclave Exportador Automatizado (Dos Velocidades)',
    nodes: ['root', 'g_race', 'm_race_enclave', 'p_enclave', 'dest_B'],
    constraint: 'Dependencia de trayectoria: bajo AI-2027, la compresión temporal impide arrastrar a tiempo a las PyMEs y la periferia; incluso con defensa competente del enclave GAM (#1 IED y Heredia 562), Costa Rica queda en un equilibrio dual distinto al de AI-2040.',
    desc: 'Las multinacionales y polos de la GAM absorben IA agéntica con capacitación privada, pero el tejido PyME local (8,1 % adopción), el 35 % de jóvenes sin secundaria y las regiones fuera del Valle Central quedan rezagados.'
  }},
  C: {{
    code: 'C', idx: 2, color: '#475569', short: 'Ruta C · Ventana Perdida',
    title: 'Ruta C · Ventana Histórica Desaprovechada',
    nodes: ['root', 'g_plan_a', 'm_open_inercia', 'p_estanca', 'dest_C'],
    altGlobal: 'g_small',
    constraint: 'Dependencia de trayectoria: aunque el entorno global dé tiempo (Plan A AI-2040 o Small AI), si Costa Rica desperdicia el bono demográfico (−28 %) y mantiene 79 % sin marco ético AILA, el destino es estancamiento crónico — distinto tanto del shock (Ruta A) como de la convergencia (Ruta E).',
    desc: 'El mundo ofrece herramientas accesibles y margen temporal, pero la inercia interna cronifica la «IA en la sombra» y desperdicia más de 4 puntos porcentuales del PIB potencial modelado por el BID.'
  }},
  D: {{
    code: 'D', idx: 3, color: '#0F766E', short: 'Ruta D · Difusión Small AI',
    title: 'Ruta D · Difusión Pragmática con Small AI Abierta',
    nodes: ['root', 'g_small', 'm_small_pacto', 'p_difusion', 'dest_D'],
    constraint: 'Dependencia de trayectoria: la reinversión del bono demográfico (−28 %) en STEM/inglés junto con modelos compactos abiertos en español y extensión PyME habilita un salto inclusivo del mercado interno aunque la I+D de frontera siga moderada.',
    desc: 'Modelos livianos en español + sandbox regulatorio + extensión tecnológica elevan la adopción PyME por encima de 40 %, recuperan el inglés sobre 540 pts y reducen fuertemente la dualización.'
  }},
  E: {{
    code: 'E', idx: 4, color: '#047857', short: 'Ruta E · Convergencia 2040',
    title: 'Ruta E · Convergencia Institucional y Soberanía Aplicada',
    nodes: ['root', 'g_plan_a', 'm_plana_pacto', 'p_salto', 'dest_E'],
    constraint: 'Dependencia de trayectoria: única ruta hacia el techo estructural. Exige coincidencia entre ventana global (AI-2040: Plan A) y pacto país completo (reinversión PISA/inglés −28 %, agencia IA/privacidad AILA y salto PyME/I+D >1 % PIB).',
    desc: 'Costa Rica conecta su enclave #1 mundial en IED high-tech con un ecosistema local fortalecido en talento STEM, bilingüismo equitativo (>565 pts), agencia técnica de IA e inversión sostenida en I+D.'
  }}
}};

let activeRouteKey = 'A';
let activeTreeMode = 'map'; // 'map' (Option 1 default) | 'guided' (Option 2)
let wizStep = 1;
let wizChoice = {{ global: null, pais: null, prod: null }};

function parseRouteFromUrl() {{
  try {{
    const r = (new URLSearchParams(window.location.search).get('ruta') || '').toUpperCase();
    if (ROUTES_DEF[r]) {{
      activeRouteKey = r;
      switchPlatformView('prospectiva', 'fase-arbol');
    }}
  }} catch (e) {{}}
}}

function setActiveRoute(key, updateUrl) {{
  if (!ROUTES_DEF[key]) return;
  activeRouteKey = key;
  if (updateUrl) {{
    try {{ window.history.replaceState(null, '', '?ruta=' + key + '#fase-arbol'); }} catch (e) {{}}
  }}
  renderDivergentMap();
  renderRouteOutcome();
}}

function switchTreeMode(mode) {{
  activeTreeMode = mode;
  const isMap = mode === 'map';
  document.getElementById('panelTreeMap').style.display = isMap ? 'block' : 'none';
  document.getElementById('panelTreeGuided').style.display = isMap ? 'none' : 'block';
  document.getElementById('tabTreeMap').classList.toggle('active', isMap);
  document.getElementById('tabTreeMap').setAttribute('aria-selected', String(isMap));
  document.getElementById('tabTreeGuided').classList.toggle('active', !isMap);
  document.getElementById('tabTreeGuided').setAttribute('aria-selected', String(!isMap));
  if (!isMap) renderGuidedWizard();
}}
document.getElementById('tabTreeMap').addEventListener('click', () => switchTreeMode('map'));
document.getElementById('tabTreeGuided').addEventListener('click', () => switchTreeMode('guided'));

function buildDivergentSvg(highlightNodes, highlightColor, clickableMap) {{
  // Clean spacious coordinates: 1160 x 440, left edge >= 14, right edge <= 1146 (ZERO clipping!)
  const pos = {{
    root:           [92,  222, 156, 54],
    g_race:         [296,  95, 162, 50],
    g_small:        [296, 225, 162, 50],
    g_plan_a:       [296, 355, 162, 50],
    m_race_inercia: [534,  56, 186, 48],
    m_race_enclave: [534, 136, 186, 48],
    m_open_inercia: [534, 225, 186, 48],
    m_small_pacto:  [534, 308, 186, 48],
    m_plana_pacto:  [534, 390, 186, 48],
    p_fractura:     [774,  56, 182, 48],
    p_enclave:      [774, 136, 182, 48],
    p_estanca:      [774, 225, 182, 48],
    p_difusion:     [774, 308, 182, 48],
    p_salto:        [774, 390, 182, 48],
    dest_A:         [1030,  56, 224, 52],
    dest_B:         [1030, 136, 224, 52],
    dest_C:         [1030, 225, 224, 52],
    dest_D:         [1030, 308, 224, 52],
    dest_E:         [1030, 390, 224, 52]
  }};

  const hSet = new Set(highlightNodes);
  // Causal, path-dependent edge list (NO all-to-all mesh, NO converging back to 1 box!)
  const EDGES = [
    ['root','g_race'], ['root','g_small'], ['root','g_plan_a'],
    ['g_race','m_race_inercia'], ['g_race','m_race_enclave'],
    ['g_small','m_open_inercia'], ['g_small','m_small_pacto'],
    ['g_plan_a','m_open_inercia'], ['g_plan_a','m_plana_pacto'],
    ['m_race_inercia','p_fractura'], ['m_race_enclave','p_enclave'],
    ['m_open_inercia','p_estanca'], ['m_small_pacto','p_difusion'],
    ['m_plana_pacto','p_salto'],
    ['p_fractura','dest_A'], ['p_enclave','dest_B'], ['p_estanca','dest_C'],
    ['p_difusion','dest_D'], ['p_salto','dest_E']
  ];

  function edgePath(a, b, isAct) {{
    const p1 = pos[a], p2 = pos[b];
    const x1 = p1[0] + p1[2]/2, y1 = p1[1];
    const x2 = p2[0] - p2[2]/2, y2 = p2[1];
    const mx = (x1 + x2) / 2;
    const stroke = isAct ? highlightColor : '#CBD5E1';
    const w = isAct ? 4.2 : 1.7;
    const op = isAct ? 1 : 0.55;
    return `<path d="M ${{x1}} ${{y1}} C ${{mx}} ${{y1}}, ${{mx}} ${{y2}}, ${{x2}} ${{y2}}" fill="none" stroke="${{stroke}}" stroke-width="${{w}}" opacity="${{op}}"/>`;
  }}

  const dimEdges = EDGES.filter(([a,b]) => !(hSet.has(a) && hSet.has(b))).map(([a,b]) => edgePath(a,b,false)).join('');
  const actEdges = EDGES.filter(([a,b]) => (hSet.has(a) && hSet.has(b))).map(([a,b]) => edgePath(a,b,true)).join('');

  // Compute live 2040 metrics for each of the 5 destinations so every terminal box displays its real distinct outcome
  const mA = computeTrajectory(DATA.escenarios_referencia[0].supuestos_palancas);
  const mB = computeTrajectory(DATA.escenarios_referencia[1].supuestos_palancas);
  const mC = computeTrajectory(DATA.escenarios_referencia[2].supuestos_palancas);
  const mD = computeTrajectory(DATA.escenarios_referencia[3].supuestos_palancas);
  const mE = computeTrajectory(DATA.escenarios_referencia[4].supuestos_palancas);

  const NODES = [
    ['root',           'Costa Rica 2026',      '10,3% emp · 488 EF',         null, '#00205B', true],
    ['g_race',         'Carrera AI-2027',      'Modelos cerrados rápidos',   'A',  '#003B7A', false],
    ['g_small',        'Small AI abierta',     'Modelos livianos español',   'D',  '#003B7A', false],
    ['g_plan_a',       'Plan A (AI-2040)',     'Ventana gobernanza 10a',     'E',  '#003B7A', false],
    ['m_race_inercia', 'Inercia + Vacío AILA', 'PISA 387 · 79% sin ética',   'A',  '#991B1B', false],
    ['m_race_enclave', 'Defensa Enclave GAM',  'Zonas francas · Heredia 562','B',  '#B45309', false],
    ['m_open_inercia', 'Inercia desperdicia',  'No reinvierte bono −28%',    'C',  '#475569', false],
    ['m_small_pacto',  'Reinversión −28%',     'STEM, inglés + sandbox',     'D',  '#0F766E', false],
    ['m_plana_pacto',  'Pacto Nacional IA',    'Bono −28% + Agencia + HPC',  'E',  '#047857', false],
    ['p_fractura',     'Erosión bilingüe/PyME','EF EPI <475 · I+D ~0,32%',   'A',  '#991B1B', false],
    ['p_enclave',      'GAM vs Periferia',     '#1 IED pero #95 Talento',    'B',  '#B45309', false],
    ['p_estanca',      'IA en la sombra',      'Pilotos aislados sin escala','C',  '#475569', false],
    ['p_difusion',     'Extensión PyME',       'Small AI local · I+D 0,75%', 'D',  '#0F766E', false],
    ['p_salto',        'Salto PyME e I+D',     'Formalización · I+D >1,0%',  'E',  '#047857', false],
    ['dest_A',         'A. Fractura Dual',     `PIB +${{mA.series.pib[3]}}% · Riesgo ${{mA.dualRisk}}`, 'A', '#991B1B', true],
    ['dest_B',         'B. Enclave Dual',      `PIB +${{mB.series.pib[3]}}% · Riesgo ${{mB.dualRisk}}`, 'B', '#B45309', true],
    ['dest_C',         'C. Ventana Perdida',   `PIB +${{mC.series.pib[3]}}% · Riesgo ${{mC.dualRisk}}`, 'C', '#475569', true],
    ['dest_D',         'D. Difusión Small AI', `PIB +${{mD.series.pib[3]}}% · Riesgo ${{mD.dualRisk}}`, 'D', '#0F766E', true],
    ['dest_E',         'E. Convergencia 2040', `PIB +${{mE.series.pib[3]}}% · Riesgo ${{mE.dualRisk}}`, 'E', '#047857', true]
  ];

  const nodeMarkup = NODES.map(([id, title, sub, rKey, col, isTerm]) => {{
    const [cx, cy, w, h] = pos[id];
    const isAct = hSet.has(id);
    const fill = isAct ? col : (isTerm ? '#FFFFFF' : '#F8FAFC');
    const stroke = isAct ? '#FBB92C' : (isTerm ? col : '#CBD5E1');
    const sw = isAct ? 3 : (isTerm ? 2 : 1.2);
    const tCol = isAct ? '#FFFFFF' : (isTerm ? col : '#475569');
    const sCol = isAct ? '#FDE68A' : '#64748B';
    const cls = (clickableMap && rKey) ? 'svg-clickable' : '';
    const attr = (clickableMap && rKey) ? `data-pick-route="${{rKey}}"` : '';
    return `<g class="${{cls}}" ${{attr}}>
      <rect x="${{cx - w/2}}" y="${{cy - h/2}}" width="${{w}}" height="${{h}}" rx="10" fill="${{fill}}" stroke="${{stroke}}" stroke-width="${{sw}}"/>
      <text x="${{cx}}" y="${{cy - 3}}" font-size="10.6" font-weight="800" fill="${{tCol}}" text-anchor="middle">${{title}}</text>
      <text x="${{cx}}" y="${{cy + 13}}" font-size="8.8" font-family="monospace" fill="${{sCol}}" text-anchor="middle">${{sub}}</text>
    </g>`;
  }}).join('');

  return `<svg viewBox="0 0 1160 440" role="img" aria-label="Árbol divergente de 5 destinos prospectivos para Costa Rica 2026 a 2040">
    <rect width="1160" height="440" fill="#FFFFFF"/>
    <g font-family="monospace" font-size="9.4" font-weight="800" fill="#64748B" text-anchor="middle">
      <text x="92" y="18">2026 BASE</text>
      <text x="296" y="18">1. ENTORNO GLOBAL</text>
      <text x="534" y="18">2. TALENTO Y ESTADO</text>
      <text x="774" y="18">3. TEJIDO PRODUCTIVO</text>
      <text x="1030" y="18">5 DESTINOS DISTINTOS (2040)</text>
    </g>
    ${{dimEdges}}
    ${{actEdges}}
    ${{nodeMarkup}}
  </svg>`;
}}

function renderDivergentMap() {{
  const r = ROUTES_DEF[activeRouteKey];
  document.getElementById('routePills').innerHTML = Object.values(ROUTES_DEF).map(rt => `
    <button type="button" class="route-pill ${{rt.code===activeRouteKey?'active':''}}" data-rpill="${{rt.code}}">
      <span class="rp-dot" style="background:${{rt.color}};"></span>${{rt.short}}
    </button>
  `).join('');
  document.querySelectorAll('[data-rpill]').forEach(b => b.addEventListener('click', () => setActiveRoute(b.dataset.rpill, true)));

  document.getElementById('decisionTreeSvg').innerHTML = buildDivergentSvg(r.nodes, r.color, true);
  document.querySelectorAll('#decisionTreeSvg [data-pick-route]').forEach(el => {{
    el.addEventListener('click', () => setActiveRoute(el.dataset.pickRoute, true));
  }});
  document.getElementById('pathConstraintNote').innerHTML = `<strong>Regla de dependencia de trayectoria:</strong> ${{r.constraint}}`;
}}

function renderRouteOutcome() {{
  const r = ROUTES_DEF[activeRouteKey];
  const res = computeTrajectory(DATA.escenarios_referencia[r.idx].supuestos_palancas);
  document.getElementById('routeBadgeTop').textContent = `DESTINO SELECCIONADO · ${{r.short.toUpperCase()}}`;
  document.getElementById('routeTitle').textContent = r.title;
  document.getElementById('routeDesc').textContent = r.desc;
  document.getElementById('routeKpis').innerHTML = `
    <div class="ro-kpi"><div class="rk-l">Empresas · PyMEs (2040)</div><div class="rk-v">${{String(res.series.adopcion[3]).replace('.',',')}}% · ${{String(res.series.pyme[3]).replace('.',',')}}%</div></div>
    <div class="ro-kpi"><div class="rk-l">Inglés EF EPI (2040)</div><div class="rk-v">${{res.series.ingles[3]}} pts</div></div>
    <div class="ro-kpi"><div class="rk-l">Corredor PIB Acum.*</div><div class="rk-v">+${{String(res.series.pib[1]).replace('.',',')}}% → +${{String(res.series.pib[3]).replace('.',',')}}%</div></div>
    <div class="ro-kpi"><div class="rk-l">Riesgo Dualización</div><div class="rk-v">${{res.dualRisk}} / 100</div></div>
  `;
}}

// Option 2: Step-by-step guided path-dependent wizard
function renderGuidedWizard() {{
  const pips = [1,2,3].map(n => `<div class="wiz-pip ${{n < wizStep ? 'done' : (n === wizStep ? 'curr' : '')}}"></div>`).join('');
  document.getElementById('wizProgress').innerHTML = pips;

  const crumbs = [];
  if (wizChoice.global) crumbs.push(`1. ${{wizChoice.global === 'race' ? 'Carrera AI-2027' : (wizChoice.global === 'small' ? 'Small AI abierta' : 'Plan A AI-2040')}}`);
  if (wizChoice.pais) crumbs.push(`2. ${{wizChoice.paisLabel}}`);
  if (wizChoice.prod) crumbs.push(`3. ${{wizChoice.prodLabel}}`);
  document.getElementById('wizCrumb').innerHTML = crumbs.map(c => `<span class="wiz-tag">${{c}}</span>`).join('');

  const blockNote = document.getElementById('wizBlockNote');
  blockNote.style.display = 'none';

  let hNodes = ['root'], hCol = '#003B7A';

  if (wizStep === 1) {{
    document.getElementById('wizStepHeader').textContent = 'Paso 1 de 3 · Entorno Global (2026–2027)';
    document.getElementById('wizQuestion').textContent = '¿Qué trayectoria siguen los modelos globales de IA?';
    document.getElementById('wizSub').textContent = 'Esta fuerza externa fija el tiempo disponible para las reformas de Costa Rica.';
    document.getElementById('wizChoices').innerHTML = `
      <button type="button" class="choice-btn" data-w1="race"><strong>A. Carrera cerrada (AI-2027)</strong><small>Agentes rápidos propietarios; comprime la ventana nacional y presiona servicios exportables.</small></button>
      <button type="button" class="choice-btn" data-w1="small"><strong>B. Small AI abierta (Banco Mundial)</strong><small>Modelos compactos abiertos en español ejecutables localmente a bajo costo.</small></button>
      <button type="button" class="choice-btn" data-w1="plan_a"><strong>C. Gobernanza global (AI-2040: Plan A)</strong><small>Acuerdo verificable de cómputo y transparencia (2030–2040); abre ventana de 10 años.</small></button>
    `;
    document.querySelectorAll('[data-w1]').forEach(b => b.addEventListener('click', () => {{
      wizChoice = {{ global: b.dataset.w1, pais: null, prod: null }};
      wizStep = 2; renderGuidedWizard();
    }}));
  }} else if (wizStep === 2) {{
    const g = wizChoice.global;
    hNodes = ['root', 'g_' + g];
    document.getElementById('wizStepHeader').textContent = 'Paso 2 de 3 · Decisión País en Talento y Estado (2027–2031)';
    document.getElementById('wizQuestion').textContent = '¿Cómo responde Costa Rica en educación (PISA/inglés) y gobernanza (PNUD AILA)?';
    if (g === 'race') {{
      document.getElementById('wizSub').textContent = 'Bajo carrera cerrada AI-2027, el tiempo es insuficiente para completar una reforma educativa y estatal total antes del choque.';
      document.getElementById('wizChoices').innerHTML = `
        <button type="button" class="choice-btn" data-w2="race_inercia" data-lbl="Inercia + Vacío AILA"><strong>Inercia educativa y vacío regulatorio</strong><small>Mantiene 4,7 % PIB en educación, caída de inglés (488) y 79 % sin marco ético.</small></button>
        <button type="button" class="choice-btn" data-w2="race_enclave" data-lbl="Defensa Enclave GAM"><strong>Respuesta defensiva concentrada en enclave GAM</strong><small>Protege zonas francas (#1 IED GII y Heredia 562), sin lograr arrastrar a la periferia.</small></button>
        <button type="button" class="choice-btn blocked" disabled><strong>🔒 Pacto Nacional Integral antes de 2030 (bloqueado)</strong><small>Incompatible con la velocidad de choque de AI-2027 dada la línea base PISA 387 y déficit estatal AILA.</small></button>
      `;
    }} else if (g === 'small') {{
      document.getElementById('wizSub').textContent = 'Los modelos compactos abiertos permiten elegir entre permanecer en inercia o activar un pacto pragmático.';
      document.getElementById('wizChoices').innerHTML = `
        <button type="button" class="choice-btn" data-w2="open_inercia" data-lbl="Inercia desperdicia bono"><strong>Inercia institucional (desperdicia el bono −28 %)</strong><small>No reinvierte el ahorro demográfico ni crea agencia reguladora ni guías públicas.</small></button>
        <button type="button" class="choice-btn" data-w2="small_pacto" data-lbl="Reinversión −28% + Sandbox"><strong>Reinversión demográfica (−28 %) + Sandbox y PyMEs</strong><small>Reentrena docentes jóvenes en STEM/inglés y crea protocolos simples para PyMEs.</small></button>
      `;
    }} else {{
      document.getElementById('wizSub').textContent = 'AI-2040: Plan A abre una ventana de 10 años: Costa Rica puede desperdiciarla o ejecutar un pacto integral.';
      document.getElementById('wizChoices').innerHTML = `
        <button type="button" class="choice-btn" data-w2="open_inercia" data-lbl="Inercia desperdicia ventana"><strong>Inercia política (desperdicia la ventana 2030–2040)</strong><small>Mantiene recortes educativos, ausencia de agencia IA y baja I+D (0,29 % PIB).</small></button>
        <button type="button" class="choice-btn" data-w2="plana_pacto" data-lbl="Pacto Nacional Integral"><strong>Pacto Nacional Integral (PISA + Inglés + Agencia + HPC)</strong><small>Reinvierte bono −28 %, crea agencia IA/privacidad, datos interoperables y cómputo compartido.</small></button>
      `;
    }}
    document.querySelectorAll('[data-w2]').forEach(b => b.addEventListener('click', () => {{
      wizChoice.pais = b.dataset.w2; wizChoice.paisLabel = b.dataset.lbl;
      wizStep = 3; renderGuidedWizard();
    }}));
  }} else {{
    const g = wizChoice.global, ps = wizChoice.pais;
    const mapToRoute = {{ race_inercia:'A', race_enclave:'B', open_inercia:'C', small_pacto:'D', plana_pacto:'E' }};
    const rKey = mapToRoute[ps];
    const rt = ROUTES_DEF[rKey];
    hNodes = ['root', 'g_' + g, 'm_' + ps, rt.nodes[3], rt.nodes[4]];
    hCol = rt.color;
    setActiveRoute(rKey, true);

    document.getElementById('wizStepHeader').textContent = `Paso 3 de 3 · Destino Alcanzado (${{rt.short}})`;
    document.getElementById('wizQuestion').textContent = rt.title;
    document.getElementById('wizSub').textContent = rt.desc;
    document.getElementById('wizChoices').innerHTML = `
      <button type="button" class="choice-btn selected"><strong>✓ Ruta causal confirmada: ${{rt.short}}</strong><small>El panel inferior muestra los indicadores 2030–2040 exactos de este destino.</small></button>
      <button type="button" class="choice-btn" id="btnWizRestartInner"><strong>↺ Probar otra decisión desde el Paso 1</strong><small>Compare cómo cambia el destino al modificar el entorno global o la decisión país.</small></button>
    `;
    blockNote.style.display = 'block';
    blockNote.innerHTML = `<strong>Por qué se llega aquí (y no a otro destino):</strong> ${{rt.constraint}}`;
    document.getElementById('btnWizRestartInner').addEventListener('click', () => {{ wizStep = 1; wizChoice = {{ global:null, pais:null, prod:null }}; renderGuidedWizard(); }});
  }}

  document.getElementById('guidedTreeSvg').innerHTML = buildDivergentSvg(hNodes, hCol, false);
}}

document.getElementById('btnWizReset').addEventListener('click', () => {{ wizStep = 1; wizChoice = {{ global:null, pais:null, prod:null }}; renderGuidedWizard(); }});
document.getElementById('btnSyncToSim').addEventListener('click', () => {{
  const r = ROUTES_DEF[activeRouteKey];
  applyPreset(r.idx);
  document.getElementById('fase-simulador').scrollIntoView({{ behavior: 'smooth' }});
}});
document.getElementById('btnCopyRouteUrl').addEventListener('click', () => {{
  const url = window.location.href.split('?')[0].split('#')[0] + '?ruta=' + activeRouteKey;
  navigator.clipboard?.writeText(url).then(() => {{
    document.getElementById('routeCopyMsg').textContent = '✓ Enlace copiado (?ruta=' + activeRouteKey + ')';
    setTimeout(() => document.getElementById('routeCopyMsg').textContent = '', 2600);
  }});
}});

// ==================== 4. COMPACT VISUAL HYPOTHESIS CARDS (FASE 2) ====================
function renderHypotheses() {{
  const visualMeta = [
    {{ cls: '', stat: '387,1 PISA · 488 EF · 68,8 %', short: 'Rezago en toda la tubería de capital humano (PISA, 35 % sin secundaria, inglés −46 pts, habilidades 22,9/100, I+D 0,29 % y 63,6 % cómputo pobre AILA).' }},
    {{ cls: 'paradox', stat: '79,8 % uso vs 10,3 % empresas', short: 'Liderar el uso individual (adulto y adolescente 50,1 % en PISA) convive con «IA en la sombra» (solo 7,2 % con reglas) y una fractura dual entre #1 IED high-tech y #95 Capital Humano.' }},
    {{ cls: 'models', stat: '+83 pp IA · 20,6× brecha PIB', short: 'Los modelos globales, la escasez ALC en IA (44 %) y multilingüismo (21 %), y el vacío regulatorio local (79,3 % sin ética AILA) condicionan la ventana 2026–2030.' }}
  ];
  document.getElementById('hypGrid').innerHTML = DATA.hipotesis_central.subhipotesis.map((h, i) => `
    <article class="hyp-card ${{visualMeta[i].cls}}">
      <span class="hyp-verdict">${{h.veredicto}}</span>
      <div class="hyp-stat">${{visualMeta[i].stat}}</div>
      <h3 style="margin:0;font-size:0.98rem;">${{h.titulo}}</h3>
      <p class="hyp-short">${{visualMeta[i].short}}</p>
      <details class="tech-drawer" style="margin-top:auto;">
        <summary>Evidencia (${{h.evidencia_a_favor.length}}) y matices (${{h.matices_y_contraevidencia.length}})</summary>
        <div class="drawer-body">
          <strong>A favor:</strong>
          <ul style="padding-left:16px;margin:4px 0 8px;">${{h.evidencia_a_favor.map(x => `<li style="margin-bottom:5px;">${{x}}</li>`).join('')}}</ul>
          <strong>Matices y contraevidencia:</strong>
          <ul style="padding-left:16px;margin:4px 0 0;">${{h.matices_y_contraevidencia.map(x => `<li style="margin-bottom:5px;">${{x}}</li>`).join('')}}</ul>
        </div>
      </details>
    </article>
  `).join('');
}}

// ==================== 5. VISUAL FUNNEL (DEFAULT TOP 8 SHARPS) ====================
const FUNNEL_ITEMS = [
  {{ top:true,  cat:'uso',       lbl:'Uso de Internet (5+ años)', sub:'INEC ENAHO (julio 2025)', val:90.0, max:100, unit:'%', ci:'IC 95 % [89,4; 90,5]', color:'#1E5AA8' }},
  {{ top:false, cat:'uso',       lbl:'Hogares con servicio de Internet', sub:'INEC ENAHO (julio 2025)', val:87.3, max:100, unit:'%', ci:'IC 95 % [86,5; 88,1]', color:'#1E5AA8' }},
  {{ top:true,  cat:'uso',       lbl:'Uso individual de IA generativa (panel en línea)', sub:'OCDE GES-AI (dic. 2026 · #1 ALC)', val:79.8, max:100, unit:'%', ci:'IC 95 % [74,4; 84,3]', color:'#0284C7' }},
  {{ top:false, cat:'uso',       lbl:'Uso de IA en el trabajo (solo 7,2 % con reglas)', sub:'OCDE GES-AI (dic. 2026)', val:53.2, max:100, unit:'%', ci:'IC 95 % [46,5; 59,8]', color:'#0284C7' }},
  {{ top:true,  cat:'uso',       lbl:'Estudiantes de 15 años que usan IA generativa', sub:'OCDE PISA 2025 (vs 45,5 % OCDE)', val:50.1, max:100, unit:'%', ci:'Suma descriptiva (sin EE)', color:'#0284C7' }},
  {{ top:true,  cat:'capacidad', lbl:'Hogares con computadora', sub:'INEC ENAHO (brecha Q5−Q1: 61,1 pp)', val:43.8, max:100, unit:'%', ci:'IC 95 % [42,6; 45,0]', color:'#D97706' }},
  {{ top:false, cat:'capacidad', lbl:'Adultos en perfil «Usuario intensivo»', sub:'MICITT Usos de Internet 2025', val:38.5, max:100, unit:'%', ci:'K-medias (Brunca 20,3 %)', color:'#D97706' }},
  {{ top:false, cat:'capacidad', lbl:'Uso productivo de Internet (0–100)', sub:'MICITT (vs 70,9 interacción social)', val:37.4, max:100, unit:'pts', ci:'DE = 28,5', color:'#D97706' }},
  {{ top:false, cat:'uso',       lbl:'Mensajes laborales en ChatGPT', sub:'OpenAI Signals (cayó de 43,8 % en 2024)', val:31.8, max:100, unit:'%', ci:'Telemetría OpenAI', color:'#0369A1' }},
  {{ top:false, cat:'capacidad', lbl:'Conocimiento regular/alto de IA (presencial)', sub:'MICITT PCYT (68,8 % sabe poco/nada)', val:31.2, max:100, unit:'%', ci:'Encuesta presencial', color:'#EA580C' }},
  {{ top:true,  cat:'capacidad', lbl:'Estudiantes sobre Nivel 2 en Matemática', sub:'OCDE PISA 2025 (69,5 % bajo mínimo)', val:30.5, max:100, unit:'%', ci:'EE = 1,3 pp (n=6.881)', color:'#DC2626' }},
  {{ top:false, cat:'adopcion',  lbl:'Difusión poblacional de herramientas IA', sub:'Microsoft AI Diffusion (Q2 2026 · #1 ALC)', val:29.7, max:100, unit:'%', ci:'Telemetría Microsoft', color:'#0F766E' }},
  {{ top:false, cat:'capacidad', lbl:'Adultos 25–64 con educación terciaria', sub:'OCDE EAG 2026 (vs 43,0 % OCDE)', val:28.0, max:100, unit:'%', ci:'Indicador armonizado', color:'#EA580C' }},
  {{ top:true,  cat:'capacidad', lbl:'Escala nacional habilidades computacionales', sub:'MICITT 2025 (0–100 puntos)', val:22.9, max:100, unit:'pts', ci:'IC 95 % [20,4; 25,5]', color:'#DC2626' }},
  {{ top:true,  cat:'adopcion',  lbl:'Adopción empresarial efectiva de IA', sub:'CEPAL 2025 (#7/17 ALC · Peq. 8,1 %)', val:10.3, max:100, unit:'%', ci:'Estimación empresarial', color:'#B91C1C' }},
  {{ top:false, cat:'adopcion',  lbl:'Pequeñas empresas que adoptan IA', sub:'CEPAL 2025 (vs 33,0 % grandes)', val:8.1, max:100, unit:'%', ci:'Brecha 4,1× vs grandes', color:'#991B1B' }},
  {{ top:false, cat:'capacidad', lbl:'Población que escribe código', sub:'MICITT 2025 (hombres 12,1 % vs mujeres 3,3 %)', val:7.5, max:100, unit:'%', ci:'Encuesta EAU 2025', color:'#991B1B' }},
  {{ top:true,  cat:'adopcion',  lbl:'Inversión nacional en I+D (% del PIB)', sub:'MICITT CTI 2024 (OCDE 2,70 % · 9,3× menos)', val:0.29, max:10, unit:'% PIB', ci:'Estadística OCDE/RICYT', color:'#7F1D1D', customPct:2.9 }}
];
function renderFunnel(filter) {{
  const items = filter === 'top8' ? FUNNEL_ITEMS.filter(x => x.top) : (filter === 'all' ? FUNNEL_ITEMS : FUNNEL_ITEMS.filter(x => x.cat === filter));
  document.getElementById('funnelBars').innerHTML = items.map(it => {{
    const w = it.customPct !== undefined ? it.customPct : Math.min(100, (it.val / it.max) * 100);
    return `<div class="bar-row"><div class="bar-lbl">${{it.lbl}}<span class="bar-sub">${{it.sub}}</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:${{w}}%;background:${{it.color}};"></div></div>
      <div class="bar-val">${{String(it.val).replace('.',',')}} ${{it.unit}}<span class="bar-ci">${{it.ci}}</span></div></div>`;
  }}).join('');
}}
document.querySelectorAll('[data-funnel]').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('[data-funnel]').forEach(b => b.classList.remove('active'));
    btn.classList.add('active'); renderFunnel(btn.dataset.funnel);
  }});
}});

// ==================== 6. SIX VISUAL EVIDENCE TABS (FASE 3) ====================
function renderEvView(view) {{
  const c = document.getElementById('evViewContainer');
  if (view === 'enaho') {{
    c.innerHTML = `<div class="two-col">
      <div class="svg-frame"><strong style="font-size:0.89rem;color:var(--navy);display:block;margin-bottom:6px;">INEC ENAHO (2016–2025): Internet vs Computadora (%)</strong>
        <svg viewBox="0 0 540 265"><rect width="540" height="265" fill="#fff"/>
          <g stroke="#E5E9F0"><line x1="48" y1="26" x2="515" y2="26"/><line x1="48" y1="71" x2="515" y2="71"/><line x1="48" y1="116" x2="515" y2="116"/><line x1="48" y1="161" x2="515" y2="161"/><line x1="48" y1="206" x2="515" y2="206"/></g>
          <line x1="158" y1="20" x2="158" y2="210" stroke="#B45309" stroke-dasharray="4 3" stroke-width="1.5"/>
          <text x="163" y="34" font-size="9.5" fill="#B45309" font-family="monospace">Ruptura 2018→19 (+13,2 pp)</text>
          <g font-size="10" fill="#4B5563" text-anchor="end" font-family="monospace"><text x="42" y="30">100%</text><text x="42" y="75">75%</text><text x="42" y="120">50%</text><text x="42" y="165">25%</text><text x="42" y="210">0%</text></g>
          <g font-size="10" fill="#4B5563" text-anchor="middle" font-family="monospace"><text x="65" y="224">2016</text><text x="175" y="224">2019</text><text x="285" y="224">2022</text><text x="360" y="224">2023</text><text x="435" y="224">2024</text><text x="505" y="224">2025</text></g>
          <polyline fill="none" stroke="#003B7A" stroke-width="3" points="65,89 175,50 285,56 360,59 435,52 505,49"/>
          <text x="498" y="42" font-size="10.2" font-weight="bold" fill="#003B7A" text-anchor="end">Internet: 87,3 % [86,5; 88,1]</text>
          <polyline fill="none" stroke="#B91C1C" stroke-width="3" points="65,122 175,121 285,121 360,126 435,125 505,127"/>
          <text x="498" y="119" font-size="10.2" font-weight="bold" fill="#B91C1C" text-anchor="end">Computadora: 43,8 % [42,6; 45,0]</text>
          <polyline fill="none" stroke="#D97706" stroke-width="2.8" stroke-dasharray="6 3" points="65,170 175,138 285,142 360,139 435,133 505,130"/>
          <text x="498" y="149" font-size="9.8" font-weight="bold" fill="#B45309" text-anchor="end">Internet sin PC/tableta: 42,1 %</text>
          <text x="48" y="252" font-size="9" fill="#64748B">Fuente: INEC ENAHO 2016–2025 (n=10.588 hogares; procesamiento CIOdD-UCR).</text>
        </svg></div>
      <div class="card-box"><h3 style="margin-top:0;">Tres claves de acceso y equipo</h3>
        <ul class="key-bullets">
          <li class="warn"><strong>42,1 % conectado sin computadora</strong> (se duplicó desde 20,2 % en 2016; 57,7 % en Quintil I).</li>
          <li class="warn"><strong>Brecha de 61,1 pp en PC:</strong> Quintil V (77,3 %) frente a Quintil I (16,2 %).</li>
          <li><strong>Costo (42,6 %) y uso (18,8 %)</strong> explican la desconexión, no la falta de cobertura (4,3 %).</li>
        </ul>
        <details class="tech-drawer"><summary>Ver IC 95 % y advertencia de serie</summary><div class="drawer-body">IC 95 % Internet sin PC: [40,9 %; 43,3 %]; solo celular/SIM: 16,3 % [15,4; 17,3] (32,8 % Huetar Norte). Ruptura metodológica 2018→2019 por Módulo N TIC; serie de motivos corregida en 2023–2025.</div></details>
      </div></div>`;
  }} else if (view === 'micitt') {{
    c.innerHTML = `<div class="two-col">
      <div class="svg-frame"><strong style="font-size:0.89rem;color:var(--navy);display:block;margin-bottom:6px;">MICITT (2026): Escalas de Uso y Habilidades Computacionales (0–100)</strong>
        <svg viewBox="0 0 540 262"><rect width="540" height="262" fill="#fff"/>
          ${{[['Interacción social',70.9,'#0284C7',''],['Uso informativo',56.9,'#1E5AA8',''],['Índice global Uso',43.0,'#00205B',''],['Productividad',37.4,'#D97706',''],['Habilitación ciudadana',25.2,'#EA580C',''],['Habilidades computacionales',22.9,'#B91C1C',' [20,4; 25,5]'],['Escribe código (%)',7.5,'#7F1D1D','']].map((r,i)=>{{
            const y=18+i*31, w=r[1]*2.95;
            return `<text x="188" y="${{y+14}}" font-size="10.5" fill="#1E293B" text-anchor="end" font-weight="600">${{r[0]}}</text>
              <rect x="196" y="${{y+2}}" width="295" height="16" rx="4" fill="#EEF2F7"/>
              <rect x="196" y="${{y+2}}" width="${{w.toFixed(1)}}" height="16" rx="4" fill="${{r[2]}}"/>
              <text x="${{(202+w).toFixed(1)}}" y="${{y+14}}" font-size="10.2" font-family="monospace" font-weight="800" fill="${{r[2]}}">${{String(r[1]).replace('.',',')}}${{r[3]}}</text>`;
          }}).join('')}}
          <text x="14" y="252" font-size="9" fill="#64748B">Fuente: MICITT (2026b, 2026c) — Encuesta de Acceso y Uso (EAU 2025).</text>
        </svg></div>
      <div class="card-box"><h3 style="margin-top:0;">Tres claves de habilidades y percepción</h3>
        <ul class="key-bullets">
          <li class="warn"><strong>Habilidades en 22,9/100</strong> (Central 25,9 vs Brunca 15,1; hombres 27,9 vs mujeres 18,4).</li>
          <li class="warn"><strong>68,8 % declara poco o nada de conocimiento</strong> sobre IA en encuesta presencial (75,3 % mujeres).</li>
          <li class="good"><strong>73,0 % apoya enseñar IA</strong> desde temprana edad, pese al temor laboral (63,5 %) y privacidad (53,6 %).</li>
        </ul>
        <details class="tech-drawer"><summary>Ver IC 95 % y perfiles K-medias</summary><div class="drawer-body">Solo 38,5 % es usuario intensivo (44,2 % Central vs 20,3 % Brunca, donde 55,1 % es uso mínimo). Confianza en regulación MICITT: 38,0 %; sector privado: 32,2 %.</div></details>
      </div></div>`;
  }} else if (view === 'ece') {{
    c.innerHTML = `<div class="two-col">
      <div class="svg-frame"><strong style="font-size:0.89rem;color:var(--navy);display:block;margin-bottom:6px;">Mercado Laboral, Concentración de IA y PyMEs (2024–2026)</strong>
        <svg viewBox="0 0 540 264"><rect width="540" height="264" fill="#fff"/>
          ${{[['Microempresas sin contabilidad',69.0,'#991B1B',''],['Empleo informal (ECE III-2026)',36.7,'#B91C1C',''],['Alta conc. IA · OpenAI',27.5,'#003B7A',' [25,3; 30,0]'],['Alta conc. IA · Anthropic',24.1,'#1E5AA8',' [22,2; 26,3]'],['Empleo formal en mipymes',24.0,'#D97706',''],['Exposición salarial IA (BID)',18.2,'#0F766E',''],['Teletrabajo asalariado',9.5,'#475569',''],['Empleo sector TIC',2.5,'#64748B',' [1,9; 3,4]']].map((r,i)=>{{
            const y=14+i*28, w=r[1]*3.0;
            return `<text x="215" y="${{y+13}}" font-size="10.2" fill="#1E293B" text-anchor="end" font-weight="600">${{r[0]}}</text>
              <rect x="222" y="${{y+2}}" width="215" height="15" rx="4" fill="#EEF2F7"/>
              <rect x="222" y="${{y+2}}" width="${{w.toFixed(1)}}" height="15" rx="4" fill="${{r[2]}}"/>
              <text x="${{(228+w).toFixed(1)}}" y="${{y+13}}" font-size="9.7" font-family="monospace" font-weight="800" fill="${{r[2]}}">${{String(r[1]).replace('.',',')}}%${{r[3]}}</text>`;
          }}).join('')}}
          <text x="14" y="254" font-size="9" fill="#64748B">Fuentes: INEC (ECE III-2026, ENAMEH 2025), Gómez Meléndez (2026b, 2026c) y BID (2025).</text>
        </svg></div>
      <div class="card-box"><h3 style="margin-top:0;">Tres claves de empleo y PyMEs</h3>
        <ul class="key-bullets">
          <li><strong>24,1 %–27,5 % en tareas de alta concentración IA</strong> (11,6× más en Quintil V que en I; 120.949 sin PC en casa).</li>
          <li class="warn"><strong>Multinacionales frenan empleo neto (−82,8 %):</strong> de 18.988 puestos (2022) a 3.259 (2025; PEN 2026).</li>
          <li class="good"><strong>Ventana aún abierta:</strong> efecto juvenil 22–25 años inconcluso (−1,5 pp/año; p = 0,814; EMD = 14,4 pp).</li>
        </ul>
        <details class="tech-drawer"><summary>Ver detalles ENAMEH y triple diferencia</summary><div class="drawer-body">494.564 microempresas de hogares son 96,8 % informales y 69,0 % sin contabilidad (solo 13,2 % espera contratar). Mipymes son 98,7 % del parque formal pero solo 24,0 % del empleo registrado.</div></details>
      </div></div>`;
  }} else if (view === 'pisa_eag') {{
    c.innerHTML = `<div class="two-col">
      <div class="svg-frame"><strong style="font-size:0.89rem;color:var(--navy);display:block;margin-bottom:6px;">OCDE PISA 2025 y Education at a Glance 2026 (CR vs OCDE)</strong>
        <svg viewBox="0 0 540 278"><rect width="540" height="278" fill="#fff"/>
          <text x="14" y="16" font-size="10" font-weight="800" fill="#00205B">A. PISA 2025 (rojo: Costa Rica · gris: OCDE-35)</text>
          ${{[['Matemática PISA 2025',387.1,465.5,'[382,7; 391,5]'],['Lectura PISA 2025',416.0,463.0,'[410,6; 421,4]'],['Ciencias (+13 vs 2022)',424.0,483.9,'[418,9; 429,0]'],['Mundo Digital (Comp.)',452.0,500.0,'−48 vs OCDE']].map((r,i)=>{{
            const y=24+i*30, wCr=(r[1]/560)*250, wOc=(r[2]/560)*250;
            return `<text x="165" y="${{y+14}}" font-size="9.8" fill="#1E293B" text-anchor="end" font-weight="700">${{r[0]}}</text>
              <rect x="172" y="${{y+2}}" width="${{wOc.toFixed(1)}}" height="9" rx="3" fill="#CBD5E1"/>
              <rect x="172" y="${{y+12}}" width="${{wCr.toFixed(1)}}" height="10" rx="3" fill="#B91C1C"/>
              <text x="${{(178+wOc).toFixed(1)}}" y="${{y+10}}" font-size="8.8" font-family="monospace" fill="#475569">OCDE ${{String(r[2]).replace('.',',')}}</text>
              <text x="${{(178+wCr).toFixed(1)}}" y="${{y+21}}" font-size="9.2" font-family="monospace" font-weight="800" fill="#B91C1C">CR ${{String(r[1]).replace('.',',')}} ${{r[3]}}</text>`;
          }}).join('')}}
          <line x1="14" y1="150" x2="526" y2="150" stroke="#E2E8F0"/>
          <text x="14" y="166" font-size="10" font-weight="800" fill="#00205B">B. Education at a Glance 2026 (% — CR vs OCDE)</text>
          ${{[['25–34 sin secundaria superior',35,12,'#B91C1C'],['Jóvenes 18–24 NEET',20,13,'#D97706'],['Adultos 25–64 con terciaria',28,43,'#003B7A'],['Primera infancia (3–5 años)',72,90,'#0F766E']].map((r,i)=>{{
            const y=174+i*22, wCr=(r[1]/100)*230, wOc=(r[2]/100)*230;
            return `<text x="190" y="${{y+12}}" font-size="9.6" fill="#1E293B" text-anchor="end" font-weight="600">${{r[0]}}</text>
              <rect x="196" y="${{y+1}}" width="${{wOc.toFixed(1)}}" height="7" rx="2" fill="#CBD5E1"/>
              <rect x="196" y="${{y+9}}" width="${{wCr.toFixed(1)}}" height="8" rx="2" fill="${{r[3]}}"/>
              <text x="${{(202+Math.max(wCr,wOc)).toFixed(1)}}" y="${{y+13}}" font-size="9.2" font-family="monospace" font-weight="800" fill="${{r[3]}}">CR ${{r[1]}}% vs OCDE ${{r[2]}}%</text>`;
          }}).join('')}}
          <text x="14" y="270" font-size="8.9" fill="#64748B">Fuentes: OCDE PISA 2025 (n=6.881; BRR-Fay CIOdD-UCR) y OCDE EAG 2026 (Nota País CR).</text>
        </svg></div>
      <div class="card-box"><h3 style="margin-top:0;">Tres claves de la cohorte 2030</h3>
        <ul class="key-bullets">
          <li class="warn"><strong>69,5 % bajo Nivel 2 en Matemática</strong> y 27 % fuera del universo PISA (CI3 = 73,0 %).</li>
          <li class="warn"><strong>Gasto público educativo cayó de 6,4 % a 4,7 % PIB</strong> (USD 7.028 vs 13.601 PPA OCDE).</li>
          <li class="good"><strong>Ventana fiscal única:</strong> −28 % niños 5–14 años (2024–2033) + planta docente joven (9 % ≥55a vs 25 % OCDE).</li>
        </ul>
        <details class="tech-drawer"><summary>Alertas obligatorias PISA y EAG</summary><div class="drawer-body">Uso adolescente de GenAI (50,06 % vs 45,52 %) es suma descriptiva sin EE de covarianza. Sin datos ESCS post-2018; CR no aplicó módulo inglés FLA. En EAG se excluye la anomalía Grado D de Tabla A2.2 mujeres 2025 y solo se compara gasto público.</div></details>
      </div></div>`;
  }} else if (view === 'ef_wef') {{
    c.innerHTML = `<div class="two-col">
      <div class="svg-frame"><strong style="font-size:0.89rem;color:var(--navy);display:block;margin-bottom:6px;">Inglés EF EPI 2026 (1–800) y Escasez Laboral ALC (WEF 2027)</strong>
        <svg viewBox="0 0 540 278"><rect width="540" height="278" fill="#fff"/>
          <text x="14" y="16" font-size="10" font-weight="800" fill="#00205B">A. EF EPI 2026: Costa Rica cayó −46 pts en 2 años (534 → 488)</text>
          ${{[['Heredia (enclave GAM)',562,'#047857'],['OCDE no angloparlante',556.5,'#003B7A'],['San José (capital)',542,'#0F766E'],['América Latina (bal.)',504.8,'#64748B'],['Costa Rica 2026 (Baja)',488,'#B91C1C'],['CR Listening (−30 pts)',466,'#7F1D1D']].map((r,i)=>{{
            const y=23+i*20, w=Math.max(10,((r[1]-350)/260)*250);
            return `<text x="175" y="${{y+11}}" font-size="9.5" fill="#1E293B" text-anchor="end" font-weight="700">${{r[0]}}</text>
              <rect x="182" y="${{y+1}}" width="250" height="12" rx="3" fill="#EEF2F7"/>
              <rect x="182" y="${{y+1}}" width="${{w.toFixed(1)}}" height="12" rx="3" fill="${{r[2]}}"/>
              <text x="${{(188+w).toFixed(1)}}" y="${{y+11}}" font-size="9.4" font-family="monospace" font-weight="800" fill="${{r[2]}}">${{String(r[1]).replace('.',',')}}</text>`;
          }}).join('')}}
          <line x1="14" y1="150" x2="526" y2="150" stroke="#E2E8F0"/>
          <text x="14" y="166" font-size="10" font-weight="800" fill="#00205B">B. Demanda grandes empleadores ALC (WEF 2027 — CR ausente)</text>
          ${{[['Aplicación IA (+neto ALC)',83,'pp','#003B7A'],['Requieren capacitación',65,'/100','#0F766E'],['Disrupción habilidades ALC',45,'%','#D97706'],['Escasez: Aplicación IA',44,'%','#B91C1C'],['Escasez: Multilingüismo (2×)',21,'%','#991B1B']].map((r,i)=>{{
            const y=173+i*19, w=(r[1]/100)*235;
            return `<text x="200" y="${{y+11}}" font-size="9.4" fill="#1E293B" text-anchor="end" font-weight="600">${{r[0]}}</text>
              <rect x="206" y="${{y+1}}" width="235" height="11" rx="3" fill="#EEF2F7"/>
              <rect x="206" y="${{y+1}}" width="${{w.toFixed(1)}}" height="11" rx="3" fill="${{r[3]}}"/>
              <text x="${{(212+w).toFixed(1)}}" y="${{y+11}}" font-size="9.2" font-family="monospace" font-weight="800" fill="${{r[3]}}">${{r[1]}} ${{r[2]}}</text>`;
          }}).join('')}}
          <text x="14" y="272" font-size="8.8" fill="#64748B">Fuentes: EF EPI 2011–2026 (prueba en línea sin IC) y WEF Future of Jobs 2027 (ALC sin perfil CR).</text>
        </svg></div>
      <div class="card-box"><h3 style="margin-top:0;">Tres claves de bilingüismo y demanda</h3>
        <ul class="key-bullets">
          <li class="warn"><strong>Caída real en inglés (−23 puestos panel 94):</strong> #14/20 en ALC y brecha de género de <strong>40 pts</strong> (3.ª mundial).</li>
          <li><strong>Enclave GAM resiste:</strong> Heredia (562) y San José (542) rinden a nivel OCDE mientras el país cae a 488.</li>
          <li class="warn"><strong>Doble escasez WEF ALC:</strong> 44 % en IA y 21 % en multilingüismo (2× global); roles administrativos caen −18 %.</li>
        </ul>
        <details class="tech-drawer"><summary>Alertas obligatorias EF EPI y WEF</summary><div class="drawer-body">EF SET es autoseleccionado (sin IC); nunca mezclar escala 0–100 con 1–800 (impacto cambio 2025 en CR = 0 pts, Apéndice E). En WEF, CR no tiene perfil país, la muestra cubre grandes empleadores y nunca debe mezclarse ALC 2023 con 2025/2027.</div></details>
      </div></div>`;
  }} else {{
    c.innerHTML = `<div class="two-col">
      <div class="svg-frame"><strong style="font-size:0.89rem;color:var(--navy);display:block;margin-bottom:6px;">PNUD AILA Costa Rica (2026) y Fractura Dual OMPI GII 2026</strong>
        <svg viewBox="0 0 540 282"><rect width="540" height="282" fill="#fff"/>
          <text x="14" y="16" font-size="10" font-weight="800" fill="#00205B">A. PNUD AILA Costa Rica (marzo 2026 · % informantes clave)</text>
          ${{[['Sin marco ético formal (23/29)',79.3,'#7F1D1D'],['Baja retención talento estatal (22/28)',78.6,'#991B1B'],['Sin agencia ni eval. impacto (21/29)',72.4,'#B91C1C'],['Barrera #1 PyME: habilidades (30/45)',66.7,'#D97706'],['Cómputo HPC pobre/muy pobre (21/33)',63.6,'#EA580C']].map((r,i)=>{{
            const y=23+i*21, w=(r[1]/100)*235;
            return `<text x="225" y="${{y+12}}" font-size="9.4" fill="#1E293B" text-anchor="end" font-weight="600">${{r[0]}}</text>
              <rect x="232" y="${{y+2}}" width="235" height="12" rx="3" fill="#EEF2F7"/>
              <rect x="232" y="${{y+2}}" width="${{w.toFixed(1)}}" height="12" rx="3" fill="${{r[2]}}"/>
              <text x="${{(238+w).toFixed(1)}}" y="${{y+12}}" font-size="9.3" font-family="monospace" font-weight="800" fill="${{r[2]}}">${{String(r[1]).replace('.',',')}}%</text>`;
          }}).join('')}}
          <line x1="14" y1="138" x2="526" y2="138" stroke="#E2E8F0"/>
          <text x="14" y="154" font-size="10" font-weight="800" fill="#00205B">B. OMPI GII 2026 (puesto de 139 economías · menor = mejor)</text>
          ${{[['IED greenfield I+D/High-tech',1,'#047857','Fortaleza mundial'],['Exportaciones servicios TIC',14,'#0F766E','Fortaleza enclave'],['Sofisticación empresarial',40,'#003B7A','Pilar fuerte'],['GII Global (IC JRC [63, 75])',70,'#D97706','Percentil 50,0'],['Capital Humano e Investigación',95,'#B91C1C','Cayó desde #61 (2021)'],['Graduados STEM / Vínculo U-Ind.',99,'#7F1D1D','Debilidad crítica']].map((r,i)=>{{
            const y=161+i*18.5, w=Math.max(8,(r[1]/139)*185);
            return `<text x="195" y="${{y+11}}" font-size="9.3" fill="#1E293B" text-anchor="end" font-weight="600">${{r[0]}}</text>
              <rect x="202" y="${{y+2}}" width="185" height="10" rx="3" fill="#EEF2F7"/>
              <rect x="202" y="${{y+2}}" width="${{w.toFixed(1)}}" height="10" rx="3" fill="${{r[2]}}"/>
              <text x="${{(208+w).toFixed(1)}}" y="${{y+11}}" font-size="9.1" font-family="monospace" font-weight="800" fill="${{r[2]}}">#${{r[1]}}/139 · ${{r[3]}}</text>`;
          }}).join('')}}
          <text x="14" y="276" font-size="8.7" fill="#64748B">Fuentes: PNUD AILA CR (marzo 2026; muestra intencional) y OMPI GII 2026 (v2.1 CIOdD-UCR, 33/33 visual).</text>
        </svg></div>
      <div class="card-box"><h3 style="margin-top:0;">Tres claves institucionales y de innovación</h3>
        <ul class="key-bullets">
          <li class="warn"><strong>Vacío estatal y de cómputo (<button type="button" class="gloss-term" data-gloss="AILA">PNUD AILA</button>):</strong> 79,3 % sin marco ético, 78,6 % baja retención de talento público y 63,6 % HPC pobre.</li>
          <li class="warn"><strong>Paradoja dual (<button type="button" class="gloss-term" data-gloss="GII">OMPI GII 2026</button>):</strong> #1 mundial en IED high-tech coexistiendo con Capital Humano #95, STEM #99 y startups #79.</li>
          <li class="good"><strong>Ruta de confianza clara:</strong> privacidad (73,3 %), seguridad (71,1 %) y transparencia (71,1 %) son las 3 llaves de confianza en IA.</li>
        </ul>
        <details class="tech-drawer"><summary>Alertas metodológicas AILA y GII</summary><div class="drawer-body">PNUD AILA (n=36 expertos + n=45 partes interesadas) es una muestra intencional no probabilística (IC Wilson de referencia sobre respondientes). En OMPI GII, COMPARABILIDAD = limitada entre 2011–2017 y 2022–2026 por quiebre 2022; las oscilaciones 2022–2026 caen dentro del IC de rango JRC [63, 75]; medianas excluyen a CR y referencia europea es UE-27 constante.</div></details>
      </div></div>`;
  }}
  bindTooltips(c);
}}
document.querySelectorAll('[data-evview]').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('[data-evview]').forEach(b => {{ b.classList.remove('active'); b.setAttribute('aria-selected','false'); }});
    btn.classList.add('active'); btn.setAttribute('aria-selected','true');
    renderEvView(btn.dataset.evview);
  }});
}});

// ==================== 7. HUMAN-READABLE MICMAC CHART (12 FACTORS) ====================
let selectedVarIdx = 0;
function renderMicmac() {{
  const vars = DATA.micmac.variables, mat = DATA.micmac.matriz_influencia_directa;
  const meanM = DATA.micmac.mean_motricidad, meanD = DATA.micmac.mean_dependencia;
  document.getElementById('micmacPills').innerHTML = vars.map((v, i) =>
    `<button type="button" class="mini-btn ${{i===selectedVarIdx?'active':''}}" data-vidx="${{i}}">${{v.etiqueta_corta}}</button>`
  ).join('');
  document.querySelectorAll('#micmacPills .mini-btn').forEach(b => b.addEventListener('click', () => {{ selectedVarIdx = Number(b.dataset.vidx); renderMicmac(); }}));

  const W = 590, H = 405, padL = 52, padR = 26, padT = 26, padB = 44;
  const maxD = 33, maxM = 28;
  const sx = d => padL + (d / maxD) * (W - padL - padR);
  const sy = m => (H - padB) - (m / maxM) * (H - padT - padB);
  const mx = sx(meanD), my = sy(meanM);
  const qColor = q => q.includes('motriz') ? '#003B7A' : q.includes('bisagra') ? '#B45309' : q.includes('resultado') ? '#B91C1C' : '#047857';
  const labelOffsets = {{
    'trayectoria_modelos': [12, 4, 'start'], 'base_educativa_pisa': [-12, -8, 'end'],
    'gobernanza_protocolos': [12, 12, 'start'], 'alfabetizacion_habilidades': [12, -6, 'start'],
    'dominio_ingles_bilingue': [12, 12, 'start'], 'equipamiento_conectividad': [12, -6, 'start'],
    'inversion_id_cti': [-12, 14, 'end'], 'adopcion_pymes': [-12, -9, 'end'],
    'capacitacion_sombra': [-12, 14, 'end'], 'mercado_laboral_mnc': [10, 4, 'start'],
    'confianza_territorio': [-12, 14, 'end'], 'productividad_equidad': [-12, 4, 'end']
  }};

  let svg = `<svg viewBox="0 0 ${{W}} ${{H}}" role="img" aria-label="Plano MICMAC de 12 factores estructurales">
    <rect width="${{W}}" height="${{H}}" fill="#fff"/>
    <rect x="${{padL}}" y="${{padT}}" width="${{mx-padL}}" height="${{my-padT}}" fill="#EFF6FF" opacity="0.65"/>
    <rect x="${{mx}}" y="${{padT}}" width="${{W-padR-mx}}" height="${{my-padT}}" fill="#FFFBEB" opacity="0.8"/>
    <rect x="${{padL}}" y="${{my}}" width="${{mx-padL}}" height="${{H-padB-my}}" fill="#ECFDF5" opacity="0.6"/>
    <rect x="${{mx}}" y="${{my}}" width="${{W-padR-mx}}" height="${{H-padB-my}}" fill="#FEF2F2" opacity="0.65"/>
    <line x1="${{mx}}" y1="${{padT}}" x2="${{mx}}" y2="${{H-padB}}" stroke="#94A3B8" stroke-dasharray="5 4" stroke-width="1.3"/>
    <line x1="${{padL}}" y1="${{my}}" x2="${{W-padR}}" y2="${{my}}" stroke="#94A3B8" stroke-dasharray="5 4" stroke-width="1.3"/>
    <text x="${{padL+8}}" y="${{padT+15}}" font-size="9.5" font-weight="800" fill="#003B7A">FUERZAS MOTRICES</text>
    <text x="${{W-padR-6}}" y="${{padT+15}}" font-size="9.5" font-weight="800" fill="#B45309" text-anchor="end">BISAGRA</text>
    <text x="${{padL+8}}" y="${{H-padB-8}}" font-size="9.5" font-weight="800" fill="#047857">HABILITADORAS</text>
    <text x="${{W-padR-6}}" y="${{H-padB-8}}" font-size="9.5" font-weight="800" fill="#B91C1C" text-anchor="end">RESULTADOS</text>
    <line x1="${{padL}}" y1="${{H-padB}}" x2="${{W-padR}}" y2="${{H-padB}}" stroke="#334155" stroke-width="1.5"/>
    <line x1="${{padL}}" y1="${{padT}}" x2="${{padL}}" y2="${{H-padB}}" stroke="#334155" stroke-width="1.5"/>
    <text x="${{(padL+W-padR)/2}}" y="${{H-12}}" font-size="10.4" font-weight="700" fill="#1E293B" text-anchor="middle">DEPENDENCIA →</text>
    <text x="16" y="${{(padT+H-padB)/2}}" font-size="10.4" font-weight="700" fill="#1E293B" text-anchor="middle" transform="rotate(-90 16 ${{(padT+H-padB)/2}})">INFLUENCIA →</text>`;

  const selX = sx(vars[selectedVarIdx].dependencia), selY = sy(vars[selectedVarIdx].motricidad_influencia);
  mat[selectedVarIdx].forEach((val, j) => {{
    if (val === 3 && j !== selectedVarIdx) svg += `<line x1="${{selX}}" y1="${{selY}}" x2="${{sx(vars[j].dependencia)}}" y2="${{sy(vars[j].motricidad_influencia)}}" stroke="#F59E0B" stroke-width="2" stroke-dasharray="4 3" opacity="0.85"/>`;
  }});
  vars.forEach((v, i) => {{
    const cx = sx(v.dependencia), cy = sy(v.motricidad_influencia), col = qColor(v.cuadrante_micmac), isSel = i === selectedVarIdx;
    const [dx, dy, anc] = labelOffsets[v.slug] || [10, 4, 'start'];
    svg += `<g class="mic-node" data-idx="${{i}}" style="cursor:pointer;">
      ${{isSel ? `<circle cx="${{cx}}" cy="${{cy}}" r="15" fill="${{col}}" opacity="0.22"/>` : ''}}
      <circle cx="${{cx}}" cy="${{cy}}" r="${{isSel?9:6.6}}" fill="${{col}}" stroke="#fff" stroke-width="2"/>
      <text x="${{cx+dx}}" y="${{cy+dy}}" font-size="${{isSel?'10.4':'9.4'}}" font-weight="${{isSel?'800':'700'}}" fill="${{isSel?'#00205B':'#1E293B'}}" text-anchor="${{anc}}">${{v.etiqueta_corta}}</text></g>`;
  }});
  svg += '</svg>';
  document.getElementById('micmacChart').innerHTML = svg;
  document.querySelectorAll('.mic-node').forEach(g => g.addEventListener('click', () => {{ selectedVarIdx = Number(g.dataset.idx); renderMicmac(); }}));

  const v = vars[selectedVarIdx];
  document.getElementById('mdTitle').textContent = v.variable;
  document.getElementById('mdBadge').innerHTML = `<span class="badge est">${{v.cuadrante_micmac}}</span>`;
  document.getElementById('mdAnchor').textContent = v.ancla_empirica;
  document.getElementById('mdScores').textContent = `Influencia: ${{v.motricidad_influencia}}/33 (media ${{meanM}}) · Dependencia: ${{v.dependencia}}/33 (media ${{meanD}})`;
  const strongOut = [];
  mat[selectedVarIdx].forEach((val, j) => {{ if (val === 3) strongOut.push(`<li><strong>${{vars[j].variable}}</strong></li>`); }});
  document.getElementById('mdLinks').innerHTML = strongOut.length ? strongOut.join('') : '<li>Opera principalmente como factor resultado o habilitador transversal.</li>';
}}

// ==================== 8. INTERACTIVE SIMULATOR (8 LEVERS + 5 METRICS) ====================
const REGIME_PARAMS = {{
  ai2027_race:   {{ label:'Carrera cerrada (AI-2027)', speedMult:1.12, pymeCostPenalty:0.80, dualPressure:18, gdpCeiling2030:2.35, gdpCeiling2040:5.95, windowBonus:0.0 }},
  small_ai_open: {{ label:'Small AI abierta',          speedMult:1.05, pymeCostPenalty:1.24, dualPressure:-10, gdpCeiling2030:2.50, gdpCeiling2040:6.30, windowBonus:0.10 }},
  ai2040_plan_a: {{ label:'Gobernanza (AI-2040)',      speedMult:0.96, pymeCostPenalty:1.12, dualPressure:-14, gdpCeiling2030:2.75, gdpCeiling2040:7.10, windowBonus:0.16 }}
}};
let activeChartMetric = 'adopcion';
let lastComputed = null;

function getParamsFromUI() {{
  return {{
    modelo_global: document.querySelector('input[name="regime"]:checked').value,
    alfabetizacion_ia: Number(document.getElementById('slAlfa').value),
    equipamiento_pc: Number(document.getElementById('slPc').value),
    adopcion_pyme_politica: Number(document.getElementById('slPyme').value),
    gobernanza_protocolos: Number(document.getElementById('slGob').value),
    id_pib_meta: Number(document.getElementById('slId').value),
    formalizacion_reconversion: Number(document.getElementById('slLab').value),
    ingles_y_base_pisa: Number(document.getElementById('slEdu').value)
  }};
}}

function computeTrajectory(p) {{
  const reg = REGIME_PARAMS[p.modelo_global];
  const nAlfa = (p.alfabetizacion_ia - 15) / 80;
  const nPc   = (p.equipamiento_pc - 40) / 45;
  const nPyme = (p.adopcion_pyme_politica - 10) / 85;
  const nGob  = (p.gobernanza_protocolos - 15) / 80;
  const nId   = (p.id_pib_meta - 0.25) / 1.25;
  const nLab  = (p.formalizacion_reconversion - 15) / 80;
  const nEdu  = ((p.ingles_y_base_pisa !== undefined ? p.ingles_y_base_pisa : 25) - 15) / 80;

  const absorb = 0.21*nAlfa + 0.12*nPc + 0.20*nPyme + 0.14*nGob + 0.09*nId + 0.11*nLab + 0.13*nEdu;
  const adopt2030 = Math.min(48, +(10.3 + (4.0 + 20.5*absorb + 4.0*reg.windowBonus) * reg.speedMult).toFixed(1));
  const adopt2035 = Math.min(62, +(adopt2030 + (3.8 + 13.5*absorb + 2.5*reg.windowBonus)).toFixed(1));
  const adopt2040 = Math.min(72, +(adopt2035 + (3.0 + 10.5*absorb + 2.2*reg.windowBonus)).toFixed(1));

  const pymeFactor = (0.42*nPyme + 0.22*nAlfa + 0.14*nPc + 0.12*nLab + 0.10*nEdu) * reg.pymeCostPenalty;
  const pyme2030 = Math.min(42, +(8.1 + 1.9 + 19.5 * pymeFactor).toFixed(1));
  const pyme2035 = Math.min(55, +(pyme2030 + 2.4 + 12.2 * pymeFactor).toFixed(1));
  const pyme2040 = Math.min(64, +(pyme2035 + 2.1 + 9.8 * pymeFactor).toFixed(1));

  const habFactor = 0.48*nAlfa + 0.20*nPc + 0.12*nLab + 0.20*nEdu;
  const hab2030 = Math.min(64, +(22.9 + 2.2 + 27.8 * habFactor).toFixed(1));
  const hab2035 = Math.min(76, +(hab2030 + 2.0 + 14.0 * habFactor).toFixed(1));
  const hab2040 = Math.min(85, +(hab2035 + 1.8 + 10.8 * habFactor).toFixed(1));

  const eng2030 = Math.round(Math.max(462, Math.min(555, 488 - 18 + 64 * nEdu + 12 * nAlfa)));
  const eng2035 = Math.round(Math.max(460, Math.min(572, eng2030 - 6 + 32 * nEdu + 6 * nGob)));
  const eng2040 = Math.round(Math.max(458, Math.min(585, eng2035 - 4 + 24 * nEdu + 6 * nId)));

  const capFactor = 0.45*nAlfa + 0.25*nLab + 0.15*nGob + 0.15*nEdu;
  const bar2030 = Math.max(12, +(37.3 - 1.6 - 19.5 * capFactor).toFixed(1));
  const bar2035 = Math.max(9,  +(bar2030 - 1.3 - 6.2 * capFactor).toFixed(1));
  const bar2040 = Math.max(7,  +(bar2035 - 1.0 - 4.0 * capFactor).toFixed(1));

  const effMacro = Math.pow(Math.max(0.04, 0.23*nAlfa + 0.21*nPyme + 0.15*nId + 0.13*nGob + 0.13*nLab + 0.15*nEdu), 1.05);
  const pib2030 = +(0.25 + (reg.gdpCeiling2030 - 0.25) * effMacro).toFixed(2);
  const pib2035 = +(0.65 + (reg.gdpCeiling2040 * 0.68 - 0.65) * effMacro).toFixed(2);
  const pib2040 = +(0.95 + (reg.gdpCeiling2040 - 0.95) * effMacro).toFixed(2);

  const dualRaw = 79 + reg.dualPressure - (19*nAlfa + 16*nPyme + 12*nPc + 12*nGob + 12*nLab + 13*nEdu);
  const dualRisk = Math.round(Math.max(14, Math.min(94, dualRaw)));

  const chips = [
    `Modelos: ${{reg.label}}`,
    `PISA/Inglés: ${{p.ingles_y_base_pisa < 40 ? 'Erosión' : p.ingles_y_base_pisa < 68 ? 'Enclave GAM' : 'Reinversión −28 %'}}`,
    `Estado (AILA): ${{p.gobernanza_protocolos < 50 ? 'Vacío ético/HPC' : 'Agencia + datos'}}`,
    `PyMEs/I+D: ${{p.adopcion_pyme_politica < 45 ? 'Fractura dual' : 'Extensión formal'}}`
  ];

  let archName, hypVerdict, nar2030, nar2040;
  if (p.modelo_global !== 'ai2027_race' && absorb < 0.28) {{
    archName = 'Ruta C · Ventana Histórica Desaprovechada';
    hypVerdict = `El entorno global (${{reg.label}}) da margen, pero la inercia interna desperdicia el bono demográfico (−28 %) y cronifica la «IA en la sombra» (PIB solo +${{pib2040}} %).`;
    nar2030 = `Pese al margen externo, la adopción avanza lentamente a ${{adopt2030}} % (PyMEs ${{pyme2030}} %), el inglés cae a ${{eng2030}} pts y el PIB apenas suma +${{pib2030}} %.`;
    nar2040 = `Estancamiento crónico (riesgo ${{dualRisk}}/100): sin colapso abrupto, pero se pierden más de 4 pp de PIB potencial al quedar en +${{pib2040}} % e I+D en ${{p.id_pib_meta.toFixed(2).replace('.',',')}} %.`;
  }} else if (dualRisk >= 70) {{
    archName = 'Ruta A · Fractura Dual y Dependencia Algorítmica';
    hypVerdict = `Uso informal sin adopción productiva: inglés desciende a ${{eng2040}} pts, persiste el vacío ético/cómputo (PNUD AILA) y el PIB se estanca (+${{pib2040}} %).`;
    nar2030 = `Adopción lenta (${{adopt2030}} % empresas; ${{pyme2030}} % PyMEs), inglés en ${{eng2030}} pts, barrera de capacitación alta (${{bar2030}} %) y PIB en +${{pib2030}} %.`;
    nar2040 = `Economía fracturada (riesgo ${{dualRisk}}/100): I+D en ${{p.id_pib_meta.toFixed(2).replace('.',',')}} % PIB, inglés en ${{eng2040}} pts y ganancia acumulada acotada (+${{pib2040}} %).`;
  }} else if (dualRisk >= 50 || p.modelo_global === 'ai2027_race') {{
    archName = 'Ruta B · Enclave Exportador Automatizado (Dos Velocidades)';
    hypVerdict = `Zonas francas (#1 IED GII y Heredia 562) adoptan rápido, pero PyMEs locales, regiones periféricas y el 35 % sin secundaria se rezagan.`;
    nar2030 = `El sector moderno empuja la adopción a ${{adopt2030}} % (PyMEs ${{pyme2030}} %), inglés ronda ${{eng2030}} pts y PIB llega a +${{pib2030}} %.`;
    nar2040 = `Adopción en ${{adopt2040}} %, inglés en ${{eng2040}} pts y PIB +${{pib2040}} %, manteniendo una brecha territorial y de género elevada (riesgo ${{dualRisk}}/100).`;
  }} else if (p.modelo_global === 'small_ai_open') {{
    archName = 'Ruta D · Difusión Pragmática con Small AI Abierta';
    hypVerdict = `Modelos abiertos en español + reinversión demográfica (−28 %) + gobernanza confiable conectan el enclave exportador con las PyMEs.`;
    nar2030 = `Salto a ${{adopt2030}} % en empresas (${{pyme2030}} % PyMEs), inglés recupera a ${{eng2030}} pts, capacitación baja a ${{bar2030}} % y PIB acumula +${{pib2030}} %.`;
    nar2040 = `Apropiación amplia (${{adopt2040}} % empresas; ${{pyme2040}} % PyMEs), habilidades ${{hab2040}}/100, inglés ${{eng2040}} pts, riesgo ${{dualRisk}}/100 y PIB +${{pib2040}} %.`;
  }} else {{
    archName = 'Ruta E · Convergencia Institucional y Soberanía Aplicada (AI-2040)';
    hypVerdict = `Costa Rica aprovecha la ventana AI-2040 y el bono demográfico (−28 %) para transformar PISA, bilingüismo, agencia IA, PyMEs e I+D.`;
    nar2030 = `Adopción alcanza ${{adopt2030}} % (PyMEs ${{pyme2030}} %), habilidades ${{hab2030}}/100, inglés ${{eng2030}} pts y PIB +${{pib2030}} %.`;
    nar2040 = `Convergencia plena: ${{adopt2040}} % empresas (${{pyme2040}} % PyMEs), inglés OCDE (${{eng2040}} pts), I+D ${{p.id_pib_meta.toFixed(2).replace('.',',')}} % PIB, riesgo ${{dualRisk}}/100 y PIB +${{pib2040}} %.`;
  }}

  return {{
    params: p, chips, archName, hypVerdict, nar2030, nar2040, dualRisk,
    years: [2026, 2030, 2035, 2040],
    series: {{
      adopcion: [10.3, adopt2030, adopt2035, adopt2040],
      pyme: [8.1, pyme2030, pyme2035, pyme2040],
      habilidades: [22.9, hab2030, hab2035, hab2040],
      ingles: [488, eng2030, eng2035, eng2040],
      barrera: [37.3, bar2030, bar2035, bar2040],
      pib: [0.0, pib2030, pib2035, pib2040]
    }}
  }};
}}

const BENCH_LOW  = computeTrajectory(DATA.escenarios_referencia[0].supuestos_palancas);
const BENCH_HIGH = computeTrajectory(DATA.escenarios_referencia[4].supuestos_palancas);

function renderTrajectorySvg(res) {{
  const m = activeChartMetric;
  const W = 680, H = 258, padL = 52, padR = 26, padT = 24, padB = 38;
  const cfg = {{
    adopcion:    {{ minY:0,   maxY:75,  unit:'%',   label:'Adopción Empresarial (%) — azul: total · ámbar: PyMEs' }},
    habilidades: {{ minY:0,   maxY:90,  unit:'pts', label:'Habilidades Computacionales MICITT (0–100)' }},
    ingles:      {{ minY:420, maxY:600, unit:'pts', label:'Dominio del Inglés EF EPI (1–800 · Base: 488 · OCDE: 556,5)' }},
    pib:         {{ minY:0,   maxY:8,   unit:'%',   label:'Corredor ilustrativo PIB acumulado (%) — acotado BID' }},
    barrera:     {{ minY:0,   maxY:45,  unit:'%',   label:'Barrera de capacitación laboral OCDE GES-AI (% — menor es mejor)' }}
  }}[m];
  const xs = [0,1,2,3].map(i => padL + (i/3)*(W-padL-padR));
  const sy = v => (H-padB) - ((Math.min(cfg.maxY, Math.max(cfg.minY, v)) - cfg.minY) / (cfg.maxY - cfg.minY)) * (H-padT-padB);
  const pts = arr => arr.map((v,i) => `${{xs[i].toFixed(1)}},${{sy(v).toFixed(1)}}`).join(' ');
  const mainS = res.series[m], lowB = BENCH_LOW.series[m], highB = BENCH_HIGH.series[m];
  const bp = m === 'ingles' ? 0.03 : 0.14;
  const bandPoly = [
    ...mainS.map((v,i) => `${{xs[i].toFixed(1)}},${{sy(i===0?v:Math.min(cfg.maxY,v*(1+bp))).toFixed(1)}}`),
    ...mainS.map((v,i) => `${{xs[i].toFixed(1)}},${{sy(i===0?v:Math.max(cfg.minY,v*(1-bp))).toFixed(1)}}`).reverse()
  ].join(' ');
  let grid = '';
  for (let k=0; k<=4; k++) {{
    const val = cfg.minY + ((cfg.maxY - cfg.minY)*k)/4, y = sy(val);
    grid += `<line x1="${{padL}}" y1="${{y}}" x2="${{W-padR}}" y2="${{y}}" stroke="#E5E9F0"/>
             <text x="${{padL-8}}" y="${{y+4}}" font-size="10" fill="#475569" text-anchor="end" font-family="monospace">${{val%1===0?val:val.toFixed(1)}}${{cfg.unit==='%'?'%':''}}</text>`;
  }}
  let extra = '';
  if (m === 'adopcion') {{
    const pyS = res.series.pyme;
    extra = `<polyline fill="none" stroke="#D97706" stroke-width="2.5" points="${{pts(pyS)}}"/>` +
      pyS.map((v,i) => `<circle cx="${{xs[i]}}" cy="${{sy(v)}}" r="3.8" fill="#D97706" stroke="#fff" stroke-width="1.5"/>
        <text x="${{xs[i]}}" y="${{sy(v)+15}}" font-size="9.8" font-family="monospace" font-weight="700" fill="#B45309" text-anchor="middle">${{String(v).replace('.',',')}}%</text>`).join('');
  }}
  document.getElementById('trajectorySvg').innerHTML = `<svg viewBox="0 0 ${{W}} ${{H}}" role="img" aria-label="${{cfg.label}}">
    <rect width="${{W}}" height="${{H}}" fill="#fff"/>${{grid}}
    <polyline fill="none" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="5 4" opacity="0.6" points="${{pts(lowB)}}"/>
    <polyline fill="none" stroke="#059669" stroke-width="1.5" stroke-dasharray="5 4" opacity="0.6" points="${{pts(highB)}}"/>
    <polygon points="${{bandPoly}}" fill="#1E5AA8" opacity="0.14"/>
    <polyline fill="none" stroke="#00205B" stroke-width="3.2" points="${{pts(mainS)}}"/>
    ${{mainS.map((v,i) => `<circle cx="${{xs[i]}}" cy="${{sy(v)}}" r="4.8" fill="#00205B" stroke="#FBB92C" stroke-width="2"/>
      <text x="${{xs[i]}}" y="${{sy(v)-10}}" font-size="10.8" font-family="monospace" font-weight="800" fill="#00205B" text-anchor="middle">${{String(v).replace('.',',')}}${{cfg.unit==='%'?'%':''}}</text>`).join('')}}
    ${{extra}}
    ${{res.years.map((yr,i) => `<text x="${{xs[i]}}" y="${{H-14}}" font-size="10.8" font-family="monospace" font-weight="700" fill="#1E293B" text-anchor="middle">${{yr}}${{i===0?' (Base)':''}}</text>`).join('')}}
    <text x="${{padL}}" y="14" font-size="10.2" font-weight="700" fill="#334155">${{cfg.label}}</text>
  </svg>`;
}}

function updateSimulator() {{
  const p = getParamsFromUI();
  document.getElementById('valAlfa').textContent = `${{p.alfabetizacion_ia}} / 100`;
  document.getElementById('valPc').textContent   = `${{p.equipamiento_pc}} %`;
  document.getElementById('valPyme').textContent = `${{p.adopcion_pyme_politica}} / 100`;
  document.getElementById('valGob').textContent  = `${{p.gobernanza_protocolos}} / 100`;
  document.getElementById('valId').textContent   = `${{p.id_pib_meta.toFixed(2).replace('.',',')}} %`;
  document.getElementById('valLab').textContent  = `${{p.formalizacion_reconversion}} / 100`;
  document.getElementById('valEdu').textContent  = `${{p.ingles_y_base_pisa}} / 100`;
  document.querySelectorAll('.seg-opt').forEach(el => el.classList.toggle('active', el.dataset.reg === p.modelo_global));

  const res = computeTrajectory(p); lastComputed = res;
  document.getElementById('liveArchName').textContent = res.archName;
  document.getElementById('liveConfigChips').innerHTML = res.chips.map(ch => `<span class="cfg-chip">${{ch}}</span>`).join('');
  document.getElementById('liveHypVerdict').textContent = res.hypVerdict;
  const rb = document.getElementById('liveRiskBadge');
  rb.textContent = `Riesgo de dualización: ${{res.dualRisk}}/100`;
  rb.className = 'badge ' + (res.dualRisk >= 65 ? 'crit' : res.dualRisk >= 45 ? 'sim' : 'obs');
  document.getElementById('liveNar2030').textContent = res.nar2030;
  document.getElementById('liveNar2040').textContent = res.nar2040;
  document.getElementById('liveKpiGrid').innerHTML = `
    <div class="kpi-live"><div class="kl-title">Empresas</div><div class="kl-nums">${{String(res.series.adopcion[1]).replace('.',',')}}% → ${{String(res.series.adopcion[3]).replace('.',',')}}%</div><div class="kl-sub">Base CEPAL: 10,3 %</div></div>
    <div class="kpi-live"><div class="kl-title">PyMEs</div><div class="kl-nums">${{String(res.series.pyme[1]).replace('.',',')}}% → ${{String(res.series.pyme[3]).replace('.',',')}}%</div><div class="kl-sub">Base CEPAL: 8,1 %</div></div>
    <div class="kpi-live"><div class="kl-title">Habilidades</div><div class="kl-nums">${{String(res.series.habilidades[1]).replace('.',',')}} → ${{String(res.series.habilidades[3]).replace('.',',')}}</div><div class="kl-sub">Base: 22,9 [20,4; 25,5]</div></div>
    <div class="kpi-live"><div class="kl-title">Inglés EF EPI</div><div class="kl-nums">${{res.series.ingles[1]}} → ${{res.series.ingles[3]}}</div><div class="kl-sub">Base 2026: 488</div></div>
    <div class="kpi-live"><div class="kl-title">Barrera Cap.</div><div class="kl-nums">${{String(res.series.barrera[1]).replace('.',',')}}% → ${{String(res.series.barrera[3]).replace('.',',')}}%</div><div class="kl-sub">Base: 37,3 %</div></div>
    <div class="kpi-live"><div class="kl-title">PIB Acum.*</div><div class="kl-nums">+${{String(res.series.pib[1]).replace('.',',')}}% → +${{String(res.series.pib[3]).replace('.',',')}}%</div><div class="kl-sub">Acotado BID</div></div>
  `;
  renderTrajectorySvg(res);
}}

function applyCustomParams(sp) {{
  document.querySelector(`input[name="regime"][value="${{sp.modelo_global}}"]`).checked = true;
  document.getElementById('slAlfa').value = sp.alfabetizacion_ia;
  document.getElementById('slPc').value   = sp.equipamiento_pc;
  document.getElementById('slPyme').value = sp.adopcion_pyme_politica;
  document.getElementById('slGob').value  = sp.gobernanza_protocolos;
  document.getElementById('slId').value   = sp.id_pib_meta;
  document.getElementById('slLab').value  = sp.formalizacion_reconversion;
  document.getElementById('slEdu').value  = sp.ingles_y_base_pisa !== undefined ? sp.ingles_y_base_pisa : 25;
  updateSimulator();
}}
function applyPreset(idx) {{
  applyCustomParams(DATA.escenarios_referencia[idx].supuestos_palancas);
  document.querySelectorAll('.preset-card').forEach((c, i) => c.classList.toggle('active', i === idx));
}}
function renderPresets() {{
  document.getElementById('presetGrid').innerHTML = DATA.escenarios_referencia.map((sc, i) => `
    <button type="button" class="preset-card ${{i===0?'active':''}}" data-pidx="${{i}}">
      <div class="preset-id">${{sc.id}}</div><div class="preset-title">${{sc.nombre}}</div><div class="preset-sub">${{sc.subtitulo}}</div>
    </button>`).join('');
  document.querySelectorAll('.preset-card').forEach(btn => btn.addEventListener('click', () => applyPreset(Number(btn.dataset.pidx))));
}}
['slAlfa','slPc','slPyme','slGob','slId','slLab','slEdu'].forEach(id => {{
  document.getElementById(id).addEventListener('input', () => {{
    document.querySelectorAll('.preset-card').forEach(c => c.classList.remove('active')); updateSimulator();
  }});
}});
document.querySelectorAll('input[name="regime"]').forEach(r => r.addEventListener('change', () => {{
  document.querySelectorAll('.preset-card').forEach(c => c.classList.remove('active')); updateSimulator();
}}));
document.getElementById('btnResetBase').addEventListener('click', () => applyPreset(0));
document.querySelectorAll('#chartMetricBtns .mini-btn').forEach(btn => btn.addEventListener('click', () => {{
  document.querySelectorAll('#chartMetricBtns .mini-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active'); activeChartMetric = btn.dataset.metric;
  if (lastComputed) renderTrajectorySvg(lastComputed);
}}));

function downloadFile(filename, content, mime) {{
  const url = URL.createObjectURL(new Blob([content], {{ type: mime }}));
  const a = document.createElement('a'); a.href = url; a.download = filename; a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}}
document.getElementById('btnExportJson').addEventListener('click', () => downloadFile('escenario_costa_rica_2030_2040.json', JSON.stringify({{ autor:DATA.meta.autor, filiacion:DATA.meta.filiacion, licencia:'CC BY 4.0 / MIT', escenario:lastComputed }}, null, 2), 'application/json'));
document.getElementById('btnExportCsv').addEventListener('click', () => {{
  const r = lastComputed;
  const rows = [['anio','adopcion_emp_pct','adopcion_pyme_pct','habilidades_0_100','ingles_ef_epi','barrera_cap_pct','pib_acum_pct','escenario'],
    ...r.years.map((yr,i) => [yr, r.series.adopcion[i], r.series.pyme[i], r.series.habilidades[i], r.series.ingles[i], r.series.barrera[i], r.series.pib[i], '"' + r.archName + '"'])];
  downloadFile('trayectoria_costa_rica_2026_2040.csv', rows.map(x => x.join(',')).join('\\n'), 'text/csv;charset=utf-8');
}});
document.getElementById('btnCopySummary').addEventListener('click', () => {{
  const r = lastComputed;
  const txt = `Escenario Costa Rica 2030-2040: ${{r.archName}}\\n- Empresas: ${{r.series.adopcion[1]}}% -> ${{r.series.adopcion[3]}}% (PyMEs ${{r.series.pyme[1]}}% -> ${{r.series.pyme[3]}}%)\\n- Inglés EF EPI: ${{r.series.ingles[1]}} -> ${{r.series.ingles[3]}} pts\\n- PIB Acum.: +${{r.series.pib[1]}}% -> +${{r.series.pib[3]}}% | Riesgo dualización: ${{r.dualRisk}}/100\\nFuente: ${{DATA.meta.cita_sugerida_apa7}}`;
  navigator.clipboard?.writeText(txt).then(() => {{
    document.getElementById('copyFeedback').textContent = '✓ Resumen copiado';
    setTimeout(() => document.getElementById('copyFeedback').textContent = '', 2800);
  }});
}});

// ==================== 9. 52 INDICATORS TABLE + 38 APA 7 REFERENCES ====================
function initIndicatorsAndRefs() {{
  const sel = document.getElementById('indDimFilter');
  [...new Set(DATA.indicadores_cr.map(x => x.dimension))].forEach(d => {{
    const opt = document.createElement('option'); opt.value = d; opt.textContent = d; sel.appendChild(opt);
  }});
  function renderTable() {{
    const q = document.getElementById('indSearch').value.trim().toLowerCase(), dim = sel.value;
    const rows = DATA.indicadores_cr.filter(x => (dim === 'ALL' || x.dimension === dim) && (!q || (x.indicador + ' ' + x.fuente + ' ' + x.cita_apa7 + ' ' + x.brecha_clave + ' ' + x.dimension + ' ' + x.ic95).toLowerCase().includes(q)));
    document.getElementById('indTableBody').innerHTML = rows.map(r => `
      <tr>
        <td><strong>${{r.dimension}}</strong></td>
        <td><strong>${{r.indicador}}</strong><br><span class="badge obs">${{r.tipo_dato}}</span></td>
        <td style="font-family:var(--mono);font-weight:800;color:var(--cobalt);white-space:nowrap;">${{String(r.valor).replace('.',',')}} ${{r.unidad}}<br><span style="font-weight:400;color:var(--muted);font-size:0.73rem;">${{r.periodo}}</span></td>
        <td><strong style="color:var(--navy);">${{r.ic95}}</strong><br><span style="color:var(--ink-soft);font-size:0.79rem;">${{r.brecha_clave}}</span></td>
        <td><div style="font-size:0.8rem;">${{r.cita_apa7}}</div><div style="color:#92400E;font-size:0.75rem;margin-top:3px;">⚠ ${{r.advertencia}}</div></td>
      </tr>`).join('');
  }}
  document.getElementById('indSearch').addEventListener('input', renderTable);
  sel.addEventListener('change', renderTable);
  renderTable();
  document.getElementById('apaRefList').innerHTML = DATA.referencias_apa7.map(ref => `<li>${{ref}}</li>`).join('');
}}

// ==================== INIT ALL ====================
parseRouteFromUrl();
renderDivergentMap();
renderRouteOutcome();
renderHypotheses();
renderFunnel('top8');
renderEvView('enaho');
renderMicmac();
renderPresets();
applyPreset(ROUTES_DEF[activeRouteKey].idx);
initIndicatorsAndRefs();
bindTooltips(document);
</script>
</body>
</html>
"""

with open(OUT_INDEX, "w", encoding="utf-8") as f:
    f.write(HTML)
with open(OUT_ALIAS, "w", encoding="utf-8") as f:
    f.write(HTML)

print(f"OK: Plataforma Visual Rediseñada (AI-2040 Decision Tree + 52 Indicadores) -> {OUT_INDEX} ({os.path.getsize(OUT_INDEX):,} bytes)")
print(f"OK: Alias sincronizado -> {OUT_ALIAS}")
