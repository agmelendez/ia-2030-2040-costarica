# Diccionario de Datos — Repositorio Reproducible de IA y Prospectiva de Costa Rica (2025–2040)

> **Proyecto:** `PROJ-IA-CORPUS-2026-2027` · **Versión:** `3.6.0` · **Autoría:** Agustín Gómez Meléndez (CIOdD-UCR)  
> **Datasets principales:**
> - [`datos_encuestas_e_indicadores_ia.csv`](datos_encuestas_e_indicadores_ia.csv) / [`datos_encuestas_e_indicadores_ia.json`](datos_encuestas_e_indicadores_ia.json) (**71 indicadores** globales, regionales y de Costa Rica)
> - [`datos_nacionales_cr_inec_micitt_prosic.csv`](datos_nacionales_cr_inec_micitt_prosic.csv) (**52 indicadores** nacionales y comparados de Costa Rica con IC 95 % y APA 7)
> - [`prospectiva_cr_matriz_estructural_micmac.csv`](prospectiva_cr_matriz_estructural_micmac.csv) (**12 variables** estructurales MICMAC) y [`prospectiva_cr_escenarios_2030_2040.json`](prospectiva_cr_escenarios_2030_2040.json) (5 rutas divergentes, 48 términos de glosario, 38 referencias APA 7)
> - Base relacional + índice de texto completo FTS5: `04_analysis/corpus_ia.sqlite` (reconstruida en ~1 segundo mediante [`scripts/build_sqlite_db.py`](scripts/build_sqlite_db.py))

---

## 1. Esquema de `datos_encuestas_e_indicadores_ia.csv` (71 registros trazables)

| Campo | Tipo | Descripción operacional | Regla de calidad / uso |
|---|---|---|---|
| `indicator_id` | Texto (`IND-001`..`IND-071`) | Identificador único del indicador extraído. | Llave primaria en `survey_indicators`. |
| `document_id` | Texto (`DOC-01`..`DOC-22`, `CORPUS-*`) | Llave foránea hacia `02_corpus/corpus_catalog.csv` y `documents`. | Obligatorio para trazabilidad. |
| `source_short` | Texto | Nombre corto institucional y año de publicación. | Para cuadros y etiquetas rápidas. |
| `ai_capability_dim` | Categórico (`CAP-01`..`CAP-07`) | Dimensión del Marco Analítico de Capacidades y Funcionalidades de IA. | Permite agrupar y comparar entre fuentes heterogéneas. |
| `topic_id` | Categórico (`T01`..`T14`) | Tópico principal según `03_evidence/codebook_capacidades_ia.md`. | Conecta con las matrices de temas y co-ocurrencia. |
| `subtopic` | Texto | Subtema analítico específico del indicador. | Agrupación de segundo nivel. |
| `indicator_name` | Texto | Nombre descriptivo completo del indicador. | Conserva fidelidad conceptual al original. |
| `value_numeric` | Decimal | Valor numérico ancla del indicador (para ordenamiento y filtrado rápido). | Nunca usar sin verificar `unit` y `denominator`. |
| `value_text` | Texto | Expresión completa verificada, incluyendo rangos, IC 95 % y desagregaciones. | Fuente primaria para redacción de hallazgos. |
| `unit` | Texto | Unidad de medida exacta (`%`, `pp`, `puntos`, `Wh/consulta`, `puesto de 139`, etc.). | Prohibido comparar magnitudes con unidades distintas. |
| `denominator` | Texto | Base de cálculo o universo sobre el cual se estima el indicador. | Previene errores de comparabilidad. |
| `sample_size_n` | Texto | Tamaño muestral o cobertura (`n`, número de países, empresas o economías). | Documenta escala y límites de generalización. |
| `period` | Texto | Periodo de levantamiento u horizonte temporal del dato. | Separa mediciones históricas de proyecciones 2027–2040. |
| `geography` | Texto | Cobertura geográfica exacta (`Global`, `América Latina y el Caribe`, `Costa Rica`, etc.). | Permite filtros regionales inmediatos. |
| `population` | Texto | Población o unidad de observación efectiva. | Evita extrapolar usuarios de IA a población general. |
| `epistemic_type` | Categórico controlado | Naturaleza epistemológica (`observado_encuesta`, `observado_telemetria`, `observado_administrativo`, `observado_evaluacion`, `estimado_econometrico`, `simulado_prospectivo`, `indice_compuesto`, `expectativa_empresarial`, `proyeccion_demografica`). | Nunca mezclar simulaciones o expectativas con prevalencias observadas. |
| `pdf_page_index` | Entero | Número físico de página en el PDF (1-indexado, cuando aplica). | Verificable en `pages.jsonl`. |
| `printed_page_label` | Texto | Número de página impreso o identificador de tabla/ítem fuente. | Trazabilidad editorial CIOdD-UCR. |
| `section` | Texto | Capítulo o sección exacta del informe. | Requerido para citación completa. |
| `table_or_figure` | Texto | Identificador de cuadro, tabla, gráfico o archivo CSV fuente. | Facilita auditoría directa. |
| `comparability_note` | Texto | Advertencias de sesgo muestral, quiebres de serie o límites inferenciales. | Lectura obligatoria antes de cruzar indicadores. |

---

## 2. Esquema de `datos_nacionales_cr_inec_micitt_prosic.csv` (52 registros de Costa Rica)

| Campo | Tipo | Descripción |
|---|---|---|
| `id` | Texto (`CR-01`..`CR-52`) | Identificador único del indicador nacional o comparado de Costa Rica. |
| `dimension` | Categórico | Dimensión analítica (Acceso y Equipamiento, Uso y Alfabetización IA, Mercado Laboral y PyMEs, Educación PISA/EAG/Inglés, Innovación GII, Paisaje AILA, etc.). |
| `hipotesis_vinculada` | Texto | Hipótesis operativa que contrasta (`Rezago estructural`, `Paradoja uso–adopción`, `Condicionamiento global`). |
| `indicador` | Texto | Nombre completo y legible del indicador. |
| `valor` / `unidad` / `periodo` | Decimal / Texto | Valor principal verificado, unidad y periodo de referencia. |
| `valor_previo` / `periodo_previo` | Decimal / Texto | Punto de comparación temporal histórico (cuando existe serie comparable). |
| `ic95` / `ee_ic` | Texto | Intervalo de confianza al 95 % exacto (INEC, MICITT Cuadro 4, OCDE GES-AI Kish, PISA BRR-Fay, AILA Wilson, GII JRC). |
| `brecha_clave` | Texto | Principal brecha territorial, socioeconómica, de género, tamaño empresarial o frente a la OCDE. |
| `fuente` / `cita_apa7` | Texto | Fuente institucional completa y referencia formal en formato APA 7.ª edición. |
| `tipo_dato` / `advertencia` | Texto | Clasificación epistemológica y alertas metodológicas obligatorias (rupturas de serie, muestras no probabilísticas, quiebres de escala). |

---

## 3. Inventario Completo de Tablas CSV en `04_analysis/` (25 archivos)

| Archivo CSV | Filas | Contenido principal | Script generador / origen |
|---|---:|---|---|
| `datos_encuestas_e_indicadores_ia.csv` | 71 | Dataset maestro global, regional y CR (`IND-001`–`IND-071`) | `update_corpus_matrices_new4.py` |
| `datos_nacionales_cr_inec_micitt_prosic.csv` | 52 | Línea base nacional y comparada de Costa Rica (`CR-01`–`CR-52`) con IC 95 % | `build_cr_prospective_data.py` |
| `prospectiva_cr_matriz_estructural_micmac.csv` | 12 | Matriz de motricidad y dependencia MICMAC (12 variables) | `build_cr_prospective_data.py` |
| `prospectiva_cr_analisis_morfologico.csv` | 15 | Espacio morfológico y configuraciones consistentes (5 rutas) | Análisis prospectivo CIOdD |
| `extraccion_pisa_2018_2025_cr_alc.csv` | 58 | OCDE PISA 2018–2025 (CR, CHL, COL, MEX, URY, OCDE-35 + Mundo Digital/IA) | `extract_new4_datasets.py` |
| `extraccion_ef_epi_2020_2026_cr_alc_ocde.csv` | 20 | EF EPI 2020–2026 (escala 1–800; CR vs CA-6, ALC y OCDE + 4 habilidades) | `extract_new4_datasets.py` |
| `extraccion_eag_2026_cr_ocde.csv` | 12 | OCDE Education at a Glance 2026 (CR vs promedio OCDE, con QA) | `extract_new4_datasets.py` |
| `extraccion_wef_2023_2027_alc_habilidades.csv` | 34 | WEF Future of Jobs 2027 (demanda y escasez de habilidades ALC vs Global) | `extract_new4_datasets.py` |
| `extraccion_aila_cr_2026.csv` | 24 | PNUD AILA Costa Rica marzo 2026 (24 indicadores con IC 95 % Wilson) | `extract_aila_gii_datasets.py` |
| `extraccion_gii_2011_2026_cr.csv` | 16 | OMPI GII serie longitudinal 2011–2026 (percentiles, UE-27 constante, IC JRC) | `extract_aila_gii_datasets.py` |
| `extraccion_gii_2026_pilares_perfil_cr.csv` | 71 | OMPI GII pilares 2020–2026 y fortalezas/debilidades perfil CR 2026 | `extract_aila_gii_datasets.py` |
| `extraccion_ocde_ges_ai_paises_62.csv` | 65 | OCDE GES-AI microdatos ponderados (62 países + promedios; `n=71.652`) | Microdatos OCDE GES-AI |
| `extraccion_ocde_ges_ai_costa_rica_desagregado.csv` | 24 | OCDE GES-AI desagregación interna de Costa Rica (`n=1.000`, `n_eff=251,8`) | Microdatos OCDE GES-AI |
| `extraccion_ocde_ges_ai_barreras_q16.csv` | 12 | OCDE GES-AI barreras de uso laboral de IA (`Q16`) por país/grupo | Microdatos OCDE GES-AI |
| `adopcion_ia_latam_cepal_2025.csv` | 17 | CEPAL (`DOC-10` Cuadro A1.1): adopción empresarial estimada 2025 (17 países) | Extracción auditada `DOC-10` |
| `escenarios_pib_bid_alc_10a.csv` | 14 | BID (`DOC-07` Cuadro 1.1): ganancias PIB 10 años baja vs alta adopción | Extracción auditada `DOC-07` |
| `extraccion_bid_exposicion_y_escenarios_alc.csv` | 18 | BID (`DOC-07` Cuadros 2.1, 2.2, 13.1): exposición salarial, informalidad y PTF/PIB | Extracción auditada `DOC-07` |
| `extraccion_bid_tipos_ia_empresas_alc.csv` | 7 | BID (`DOC-07`): adopción de 7 tipos de IA por tamaño empresarial en ALC | Extracción auditada `DOC-07` |
| `extraccion_cepal_prospectiva_paises.csv` | 16 | CEPAL-ILPES (`DOC-14`): uso de IA en prospectiva pública por país (`n=2.100`) | Extracción auditada `DOC-14` |
| `extraccion_cepal_prospectiva_etapas_barreras.csv` | 23 | CEPAL-ILPES (`DOC-14`): etapas de aplicación y barreras institucionales | Extracción auditada `DOC-14` |
| `extraccion_oecd_ai_index_estructura.csv` | 9 | OCDE (`DOC-17`): estructura de pilares e indicadores del OECD.AI Index | Extracción auditada `DOC-17` |
| `extraccion_unesco_educacion_superior_alc.csv` | 19 | UNESCO IESALC (`DOC-18` Fig. 8): gasto público en educación superior (% PIB) | Extracción auditada `DOC-18` |
| `extraccion_wef_2027_alc_y_paises.csv` | 7 | WEF (`DOC-21`): perfiles macro de habilidades y reconversión en ALC | Extracción auditada `DOC-21` |

---

## 4. Tablas Relacionales en `04_analysis/corpus_ia.sqlite` (28 tablas + FTS5)

Reconstruida íntegramente desde los archivos CSV/JSON/JSONL mediante `python3 04_analysis/scripts/build_sqlite_db.py`:

| Grupo | Tablas SQLite | Filas |
|---|---|---|
| **Corpus y búsqueda FTS5** | `documents` (28), `pages` (1.628), `pages_fts` (índice FTS5 1.628 págs. / 670.128 palabras) | 1.656 + FTS5 |
| **Taxonomía y escenarios** | `theme_scores` (392), `subthemes_catalog` (28), `subtheme_scores` (840), `scenarios` (13), `external_foresight_sources` (2) | 1.275 |
| **Indicadores maestros y CR** | `survey_indicators` (71), `indicadores_nacionales_cr` (52), `prospectiva_cr_micmac` (12) | 135 |
| **Extracciones ALC y OCDE** | `cepal_latam_adoption` (17), `bid_gdp_scenarios` (14), `bid_exposure_scenarios` (18), `bid_ai_types_firms` (7), `cepal_foresight_countries` (16), `cepal_foresight_stages_barriers` (23), `unesco_higher_ed_spending` (19), `wef_lac_profiles` (7), `ocde_ges_ai_paises_62` (65), `ocde_ges_ai_barreras_q16` (12), `ocde_ges_ai_costa_rica_desagregado` (24) | 222 |
| **6 Acervos estructurados** | `pisa_2018_2025_cr_alc` (58), `ef_epi_2020_2026_cr_alc` (20), `eag_2026_cr_ocde` (12), `wef_2027_alc_habilidades` (34), `aila_cr_2026` (24), `gii_2011_2026_cr` (16), `gii_2026_pilares_perfil_cr` (71) | 235 |

---

## 5. Reglas Obligatorias de Comparabilidad entre Fuentes

1. **No equiparar muestras intencionales o en línea con encuestas probabilísticas:** PNUD AILA (`n=36` expertos / `n=45` stakeholders), CEPAL-ILPES (`n=2.100`), EF SET/EF EPI (prueba autoseleccionada), WEF Future of Jobs (grandes empleadores) y estudios de usuarios de Anthropic (`DOC-06`, `DOC-22`) no son equivalentes estadísticamente a encuestas probabilísticas de hogares/personas (`INEC ENAHO/ECE/ENAMEH`, `MICITT`, `OCDE PISA`).
2. **Respetar quiebres de serie y alertas QA documentadas:**
   - **INEC ENAHO:** Ruptura de captación `2018 → 2019` (+13,2 pp por Módulo N TIC).
   - **OCDE PISA 2025 CR:** Sin ESCS post-2018; Costa Rica no aplicó módulo inglés FLA; suma de uso de IA generativa es descriptiva (sin EE de covarianza).
   - **OCDE EAG 2026 CR:** Excluir anomalía impresa Grado D en Tabla A2.2 mujeres 2025; comparar únicamente gasto público; no mezclar Fig. A4.1 con Tabla A4.1.
   - **EF EPI:** Nunca mezclar escala `0–100` (`2011–2019`) con `1–800` (`2020–2026`).
   - **WEF Future of Jobs:** Costa Rica no tiene perfil país; no mezclar ALC 2023 (empresas que operan) con ALC 2025/2027 (sede regional).
   - **OMPI GII:** `COMPARABILIDAD = limitada` entre 2011–2017 y 2022–2026 por quiebre metodológico de 2022; citar siempre denominador `N` e IC JRC.
3. **Separar niveles de medición y evidencia observada vs prospectiva:** Los escenarios 2030–2040 (`Rutas A–E`) y el simulador de 8 palancas constituyen trayectorias prospectivas ilustrativas acotadas a líneas base empíricas y al corredor del BID, nunca pronósticos deterministas.
