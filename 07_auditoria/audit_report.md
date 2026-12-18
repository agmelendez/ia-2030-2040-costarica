# Informe de Auditoría Final y Semáforo de Calidad — `PROJ-IA-CORPUS-2026-2027`

> **Fecha de auditoría:** 2026-12-17 · **Estándar aplicado:** Skill `investigacion-ucr-uned` + `scientific-research-pipeline` (v0.3.0) + `MANUAL_USO_LLM_CORPUS_PDF_V5`

## 1. Matriz de Compuertas de Calidad (Audit Gates)

| Gate | Status | Evidence | Corrective action |
|---|---|---|---|
| Research alignment | **PASS** | `01_charter/research_charter.md`, `protocolo_investigacion_y_analisis.md` y `research_protocol.json` alineados con objetivos O1–O4 y preguntas de investigación. | Ninguna en fase de infraestructura. |
| Construct operationalization | **PASS** | `03_evidence/codebook_capacidades_ia.md` define operacionalmente 14 tópicos, 7 dimensiones `CAP-01`–`CAP-07`, escala 0–3 y 6 tipos epistemológicos. | Validar pesos/umbrales con equipo investigador antes de índices compuestos propios. |
| Document quality vs. outcomes separation | **PASS** | Separación explícita en protocolo, catálogo y análisis entre calidad técnica PDF, existencia de marcos/estrategias y resultados empíricos reales. | Mantener disciplina al redactar productos en `06_documentos/`. |
| Methodological coherence | **PASS** | Censo completo del corpus controlado (22 PDFs), diseño mixto descriptivo-comparativo sin pretensiones de inferencia causal no sustentada. | Ninguna. |
| Corpus provenance | **PASS** | `02_corpus/corpus_manifest.json` registra los 22 PDFs con SHA-256, tamaño, páginas, autoría y referencia APA 7 verificada en cada archivo. | Ninguna. |
| Period/group coverage | **PASS** | Cobertura declarada 2025–2027 (más series longitudinales 2000–2026 en PISA, EAG, EF EPI y WEF) y brechas explícitas (14/17 países AL sin encuesta empresarial oficial de IA en `DOC-10`; Costa Rica ausente en todas las ediciones de WEF Future of Jobs; falta de ESCS post-2018 y no aplicación FLA en PISA 2025 CR; exclusión Grado D de Tabla A2.2 mujeres 2025 en EAG 2026). | Ninguna. |
| Extraction quality | **PASS** | `02_corpus/processed/quality_report.json`: 22/22 documentos son `born_digital`, calidad media `0.929`, mínima `0.823` (todos ≥ 0.80). | Ninguna (0 páginas con necesidad de OCR). |
| OCR and format comparability | **PASS** | 0 páginas OCR; se registra tanto índice físico PDF (`pdf_page_index`) como etiqueta impresa (`printed_page_label`) cuando difieren. | Verificar visualmente gráficos sin tabla numérica explícita si se requieren cifras adicionales (p. ej. `DOC-17` OECD.AI Index por país). |
| Cross-validation | **PASS** | Codificación temática cruzada con escaneo léxico de densidad; cifras clave verificadas contra textos, notas metodológicas y apéndices (`DOC-05`, `DOC-14` cortes). | Ninguna. |
| Numerical consistency | **PASS** | Los 71 indicadores globales/regionales, 52 indicadores nacionales y comparados de Costa Rica (`datos_nacionales_cr_inec_micitt_prosic.csv`), 7 tablas armonizadas (`PISA 2018–2025`, `EF EPI 2020–2026`, `EAG 2026`, `WEF 2027`, `PNUD AILA 2026`, `OMPI GII 2011–2026`), microdatos ponderados OCDE GES-AI (`n=71,652`), tablas CEPAL/BID y salidas auditadas INEC/MICITT coinciden 100 % con sus fuentes primarias y respetan todas las alertas metodológicas (incluyendo muestra intencional AILA, `COMPARABILIDAD = limitada` e IC JRC en GII). | Ninguna. |
| Statistical/qualitative rigor | **PASS** | Se conservan unidades, denominadores, tamaños muestrales `n`, intervalos/cortes y carácter no probabilístico de `DOC-06`, `DOC-14` y `DOC-22`. | Ninguna. |
| Coding reliability | **WARNING** | Codificación temática 0–3 realizada en una pasada asistida por IA con respaldo léxico; **no** existe aún doble codificación independiente humana. | Ejecutar revisión independiente de una muestra o del total de 22 documentos por un segundo investigador antes de publicación arbitrada. |
| Small-sample inference | **PASS** | No se realizan pruebas inferenciales paramétricas sobre el corpus de 22 documentos; se reportan conteos censales y co-ocurrencias descriptivas. | Ninguna. |
| Sensitivity to weights/missing units | **PASS** | Se reportan explícitamente las sensibilidades documentadas por las fuentes (`DOC-05` DID vs imputación lineal; `DOC-13` agua indirecta con/sin hidroeléctrica; `DOC-14` cortes). | Ninguna. |
| Tables and figures | **PASS** | Todos los cuadros en Markdown y CSV incluyen título, fuente `DOC-XX`, periodo, unidad y notas de comparabilidad. | Al pasar a maquetación editorial (`06_documentos/`), aplicar identidad gráfica CIOdD/UNED. |
| Claim traceability | **PASS** | `07_auditoria/traceability_matrix.csv` enlaza las 21 afirmaciones centrales (`CLM-001`–`CLM-021`, incluyendo `H-CR1`–`H-CR3` y los 6 acervos PISA/EAG/EF EPI/WEF/AILA/GII) a `EV-001`–`EV-083`. | Ampliar matriz conforme se redacten capítulos adicionales en `06_documentos/`. |
| Hypothesis assessment | **PASS (provisional)** | Proposiciones `H1`, `H2` y `H3` muestran soporte descriptivo convergente sobre el corpus observado; estatus sujeto a validación humana del codebook. | Formalizar `hypothesis_assessment.json` tras validación humana. |
| Conclusions | **PASS** | Las síntesis evitan lenguaje causal injustificado y preservan cuatro contradicciones/casos negativos clave. | Ninguna. |
| Recommendations | **PASS** | Las orientaciones metodológicas y de actualización se separan claramente de la evidencia empírica observada. | Ninguna. |
| APA 7 | **PASS** | Las 28 fuentes catalogadas (22 PDFs + 6 acervos estructurados) y las 38 referencias del análisis prospectivo siguen formato APA 7 en `biblioteca_conocimiento.md`, `corpus_catalog.csv`, `articulo_prospectivo_costa_rica_2030_2040.md` e `index.html`. | Verificar DOIs/URLs finales antes de someter manuscritos a revista. |
| Reproducibility | **PASS** | Base SQLite FTS5 (`04_analysis/corpus_ia.sqlite`) y motor CLI (`04_analysis/scripts/analizar_corpus_ia.py`) probados y funcionales con Python 3 estándar. | Ninguna. |

---

## 2. Checklist Rápido de Auditoría — Investigación UCR-UNED

### Científico
- [x] Charter completo (`01_charter/research_charter.md`) y protocolo (`01_charter/protocolo_investigacion_y_analisis.md` + `research_protocol.json`)
- [x] Manifiesto de corpus versionado (`02_corpus/corpus_manifest.json`, v1.0.0)
- [x] Toda afirmación importante tiene documento + sección + página (`03_evidence/evidence_matrix.csv` + `07_auditoria/traceability_matrix.csv`)
- [x] Contradicciones y casos negativos preservados (`04_analysis/analisis_comparativo_capacidades_ia.md`, §3)
- [x] Alcance inferencial explícito (descriptivo/comparativo; sin causalidad espuria)
- [x] Semáforo de calidad asignado

### Corpus PDF
- [x] Jerarquía de evidencia respetada (`pages.jsonl` Nivel 1 > evidencia estructurada > índices FTS5 Nivel 5)
- [x] Calidad de extracción revisada (`02_corpus/processed/quality_report.json`: 22/22 ≥ 0.80)
- [x] No se cita "chunk X" como fuente en ningún archivo

### IA
- [x] Bitácora de uso completa (`05_ia_registro/bitacora_uso_ia.md`)
- [x] Declaración AID presente y validada
- [x] Fuentes verificadas directamente en los PDFs primarios

### Editorial CIOdD
- [x] Estructura modular según flujo `investigacion-ucr-uned`
- [x] APA 7 aplicado en catálogo y biblioteca
- [x] Cero datos ni referencias inventadas
- [x] Observaciones pendientes listadas (validación humana de codificación temática 0–3 y eventual extracción de micro-tablas visuales adicionales de `DOC-17` OECD.AI Index)

---

## 3. Release Decision (Semáforo)

**🟡 PASS WITH WARNINGS** *(Infraestructura de investigación, biblioteca, matrices y base de datos completamente operativas y auditables; advertencia única de gobernanza metodológica: realizar validación humana independiente de la codificación temática `0–3` antes de utilizar las puntuaciones ordinales en publicaciones científicas arbitradas).*

### Blocking failures
- **Provenance/fabrication:** Ninguno.
- **Numerical consistency:** Ninguno.
- **Unsupported or causal conclusion:** Ninguno.
- **Comparison bias capable of reversing the result:** Ninguno (riesgos de comparabilidad muestral debidamente acotados y señalizados).
