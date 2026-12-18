# Protocolo de Investigación y Análisis Documental-Cuantitativo
## Articulación de Informes y Reportes de Inteligencia Artificial (2025–2027) bajo el Marco de Capacidades y Funcionalidades de la IA

> **Código de proyecto:** `PROJ-IA-CORPUS-2026-2027` · **Versión:** `1.0.0` · **Fecha:** 2026-12-17  
> **Marco metodológico adoptado:** Skill `investigacion-ucr-uned` (CIOdD-UCR / UNED), `scientific-research-pipeline` (v0.3.0), `MANUAL_USO_LLM_CORPUS_PDF_V5` y guía de transparencia `citing-ai-tools` (AID Framework + APA 7).

---

## 1. Propósito, Problema y Arquitectura General del Proyecto

Este protocolo documenta el diseño científico, las reglas de gestión documental, la taxonomía de codificación temática-prospectiva, la estructura del archivo de datos cuantitativos y los controles de calidad y trazabilidad que rigen el proyecto de articulación de los **22 informes de Inteligencia Artificial (2025–2027)** alojados en el repositorio controlado.

El proyecto responde a cuatro requerimientos interdependientes:
1. **Indexación en Biblioteca de Conocimiento (`02_corpus/`):** conocer con precisión qué contiene cada informe, su autoría institucional, cobertura geográfica/temporal, tipo de evidencia y calidad técnica de extracción.
2. **Matriz de Temas, Tópicos, Cruces y Escenarios (`03_evidence/`):** identificar qué temas se entrelazan entre documentos, qué clústeres y documentos puente articulan el corpus y cómo dialogan los ejercicios de escenarios y prospectiva.
3. **Extracción de Encuestas y Datos en Estructura Comparativa (`04_analysis/`):** compilar los indicadores cuantitativos verificados en archivos abiertos (CSV/JSON) y una base relacional con búsqueda de texto completo (`SQLite + FTS5`) organizados bajo el **Marco de Capacidades y Funcionalidades de la IA (`CAP-01`–`CAP-07`)**.
4. **Trazabilidad, Transparencia de IA y Auditoría (`05_ia_registro/` y `07_auditoria/`):** garantizar que toda cifra y afirmación sustantiva sea auditable hasta el documento, sección y página exacta, separando evidencia observada, estimación econométrica, simulación prospectiva e interpretación.

```mermaid
flowchart TD
    P1["Fase 1: Charter y Protocolo<br/>01_charter/research_charter.md<br/>protocolo_investigacion_y_analisis.md<br/>research_protocol.json"] --> P2["Fase 2: Ingesta PDF V5 y Biblioteca<br/>02_corpus/processed/ (pages, documents, quality)<br/>corpus_manifest.json + biblioteca_conocimiento.md"]
    P2 --> P3["Fase 3: Matrices de Temas y Escenarios<br/>03_evidence/codebook_capacidades_ia.md<br/>matriz_temas_topicos.csv + matriz_cruces_tematicos.csv<br/>matriz_escenarios_prospectiva.csv + evidence_matrix.csv"]
    P3 --> P4["Fase 4: Datos y Motor Comparativo IA<br/>04_analysis/datos_encuestas_e_indicadores_ia.csv/.json<br/>adopcion_ia_latam_cepal_2025.csv + escenarios_pib_bid_alc_10a.csv<br/>corpus_ia.sqlite (FTS5) + analizar_corpus_ia.py"]
    P4 --> P5["Fase 5: Síntesis, Registro IA y Auditoría<br/>analisis_comparativo_capacidades_ia.md<br/>05_ia_registro/bitacora_uso_ia.md (AID)<br/>07_auditoria/traceability_matrix.csv + audit_report.md"]
```

---

## 2. Principios Metodológicos No Negociables

En estricta observancia del skill `investigacion-ucr-uned`:
1. **Cero fabricación:** nunca inventar cifras, tamaños muestrales, citas, DOI, páginas, autores o resultados estadísticos. Todo campo faltante en un insumo se marca explícitamente como no disponible (`n/d`).
2. **Jerarquía de evidencia del Corpus PDF V5:**
   - **Nivel 1 (Evidencia primaria):** `02_corpus/processed/pages.jsonl` (y tablas originales de los PDFs). Toda afirmación empírica se verifica contra este nivel.
   - **Nivel 2 (Evidencia estructurada):** `03_evidence/evidence_matrix.csv` y `04_analysis/datos_encuestas_e_indicadores_ia.csv`.
   - **Nivel 3 (Metadatos documentales):** `02_corpus/processed/documents.jsonl` y `02_corpus/corpus_manifest.json`.
   - **Nivel 4 (Calidad y auditoría):** `02_corpus/processed/quality_report.json`, `07_auditoria/traceability_matrix.csv` y `07_auditoria/audit_report.md`.
   - **Nivel 5 (Índices de recuperación):** índice `pages_fts` (FTS5 en SQLite). Sirve para localizar candidatos; nunca se cita como evidencia sin verificar la página original.
3. **Separación epistemológica obligatoria:** cada dato extraído se clasifica en una de seis categorías (`observado_encuesta`, `observado_telemetria`, `observado_administrativo`, `estimado_econometrico`, `simulado_prospectivo`, `indice_compuesto`). Prohibido presentar simulaciones o expectativas como prevalencias reales, o asociaciones observacionales como efectos causales.
4. **Preservación de contradicciones y casos negativos:** las discrepancias entre fuentes (p. ej. optimismo empresarial WEF vs escenarios de alta entropía *Futures of AI*, o productividad laboral en EE. UU. vs dudas sobre PTF en el propio apéndice) se documentan explícitamente en lugar de suavizarse.
5. **Control de página física e impresa:** cuando la numeración impresa difiere del índice físico del PDF, ambos localizadores se registran explícitamente (`pdf_page_index` y `printed_page_label`).

---

## 3. Protocolo de Ingesta, Control de Calidad y Biblioteca de Conocimiento

### 3.1. Procedimiento de Extracción Reproducible
- Cada PDF en la raíz del repositorio se asigna a un identificador estable `DOC-01`..`DOC-22` (orden alfabético normalizado) y se calcula su huella criptográfica **SHA-256** para garantizar integridad y detección de cambios de versión.
- La extracción textual se realiza página por página mediante `pdftotext` (Poppler 20.11.0, codificación UTF-8) y metadatos mediante `pdfinfo`.
- A cada página se le calcula un indicador técnico `overall_quality_score` (0.00–1.00) basado en densidad léxica, proporción alfabética y ausencia de caracteres corruptos (`\ufffd` o códigos de control).

### 3.2. Umbrales de Calidad Técnica (Manual V5)
| Rango `average_quality` | Interpretación técnica | Regla de uso |
|---|---|---|
| `≥ 0.80` | Extracción técnica alta | Uso normal con verificación de tablas y citas clave. |
| `0.60 – 0.79` | Extracción aceptable | Verificar texto nativo y páginas vecinas en afirmaciones clave. |
| `0.40 – 0.59` | Extracción deficiente | Uso cauteloso; requiere inspección visual o OCR selectivo. |
| `< 0.40` | Extracción insuficiente | Bloqueo como fuente única; requiere OCR o revisión manual obligatoria. |

**Resultado observado en el corpus:** Los **22 documentos** (1,628 páginas, 670,128 palabras) son PDFs nacidos digitales (`born_digital`) con calidad promedio **`0.929`** (mínimo `0.823` en `DOC-11`, máximo `0.950` en 6 documentos). Ningún documento requirió OCR ni cayó bajo el umbral `0.80`.

---

## 4. Protocolo de Codificación Temática, Co-ocurrencia y Escenarios

### 4.1. Taxonomía Bi-Nivel
El proyecto opera con dos niveles vinculados (detallados en [`03_evidence/codebook_capacidades_ia.md`](../03_evidence/codebook_capacidades_ia.md)):
- **7 Dimensiones del Marco de Capacidades y Funcionalidades de la IA (`CAP-01` a `CAP-07`):**
  1. `CAP-01`: Capacidades técnicas, generativas y agénticas
  2. `CAP-02`: Productividad, economía y brechas de desarrollo
  3. `CAP-03`: Trabajo, empleo y reconversión de habilidades
  4. `CAP-04`: Adopción empresarial y transformación organizacional
  5. `CAP-05`: Gobernanza, sector público, datos y medición
  6. `CAP-06`: Educación, evaluación del aprendizaje y talento
  7. `CAP-07`: Prospectiva, sociedad, seguridad y sostenibilidad
- **14 Tópicos Transversales (`T01` a `T14`):** codificados sobre los 22 documentos en escala ordinal `0–3` (`0`=Ausente, `1`=Mención contextual, `2`=Tratamiento sustantivo, `3`=Eje central).

### 4.2. Cálculo de Entrelazamientos y Clústeres
- La **matriz de co-ocurrencia 14 × 14** (`03_evidence/matriz_cruces_tematicos.csv`) cuenta para cada par `(Ti, Tj)` el número de documentos que obtienen puntaje **≥ 2** en ambos tópicos.
- La **amplitud temática** de cada documento se define como el conteo de tópicos con puntaje ≥ 2, permitiendo distinguir **documentos puente/integradores** (`DOC-20`, `DOC-07`, `DOC-21`, `DOC-11`, `DOC-22`, `DOC-14`, `DOC-17`) de **documentos especializados de profundidad** (`DOC-13`, `DOC-01`, `DOC-09`, `DOC-05`).

### 4.3. Protocolo de Comparación de Escenarios y Prospectiva
Todos los ejercicios prospectivos del corpus (`SCN-01` a `SCN-13` en `03_evidence/matriz_escenarios_prospectiva.csv`) se armonizan en seis atributos comparables: (1) tipo metodológico (cualitativo-sistémico, simulación macroeconómica basada en tareas, encuesta prospectiva a empleadores, diagnóstico institucional o modelo de amenazas), (2) horizonte temporal, (3) cobertura geográfica, (4) ejes/fuerzas motrices, (5) señal o magnitud cuantitativa ancla, y (6) tópicos entrelazados.

---

## 5. Protocolo de Extracción de Datos y Arquitectura Analítica

### 5.1. Reglas de Extracción Cuantitativa
1. Todo indicador extraído debe mantener inseparables sus **metadatos de contexto**: valor, unidad, denominador, tamaño muestral (`n`), periodo, geografía, población y tipo epistemológico.
2. Cuando una fuente presenta múltiples cortes de procesamiento (p. ej. `DOC-14` CEPAL-ILPES: corte intermedio `n=1,203` / `1,739` vs corte final `n≈2,100`) o especificaciones de robustez (p. ej. `DOC-05` DID vs imputación lineal vs LDV; `DOC-13` agua indirecta con y sin hidroeléctrica), se documentan explícitamente en `value_text` y `comparability_note`.
3. Las tablas completas multipaís relevantes para análisis regional se extraen íntegramente en archivos dedicados (`adopcion_ia_latam_cepal_2025.csv` y `escenarios_pib_bid_alc_10a.csv`) e ingresan como tablas nativas en `corpus_ia.sqlite`.

### 5.2. Motor Analítico y Reproducibilidad
- La base `04_analysis/corpus_ia.sqlite` consolida las 8 tablas del proyecto (incluyendo búsqueda instantánea `FTS5` sobre las 1,628 páginas).
- El script [`04_analysis/scripts/analizar_corpus_ia.py`](../04_analysis/scripts/analizar_corpus_ia.py) provee comandos reproducibles (`resumen`, `buscar`, `indicadores`, `escenarios`, `comparar-alc`, `cruce`) usando exclusivamente la biblioteca estándar de Python 3 (sin dependencias externas).
- **Actualización futura:** para incorporar un nuevo informe (`DOC-23`), basta con ejecutar nuevamente la extracción hacia `pages.jsonl`/`documents.jsonl`, agregar su ficha al manifiesto, codificarlo con el mismo libro de códigos 0–3, añadir sus indicadores trazables y reconstruir `corpus_ia.sqlite`.

---

## 6. Gobernanza del Uso de IA, Ética y Compuerta de Liberación (Release Gate)

- **Transparencia de IA:** Toda asistencia de modelos generativos en extracción, clasificación, programación o síntesis queda registrada en [`05_ia_registro/bitacora_uso_ia.md`](../05_ia_registro/bitacora_uso_ia.md) con su declaración estandarizada bajo el **AID Framework** (Weaver, 2024) y cita APA 7. La IA no tiene carácter de autoría; la validación sustantiva corresponde al investigador responsable.
- **Compuerta de liberación (`07_auditoria/`):** Antes de pasar a redacción de informes o artículos en `06_documentos/`, todo entregable debe aprobar la matriz de trazabilidad (`traceability_matrix.csv`) y el reporte de auditoría (`audit_report.md`) bajo semáforo `PASS` / `PASS WITH WARNINGS` / `BLOCKED`.

---

## 7. Mapa Completo de Archivos Generados

| Carpeta | Archivos | Función en el protocolo |
|---|---|---|
| `01_charter/` | `research_charter.md`, `protocolo_investigacion_y_analisis.md`, `research_protocol.json` | Definición científica, preguntas, hipótesis y reglas metodológicas. |
| `02_corpus/` | `corpus_manifest.json`, `corpus_catalog.csv`, `biblioteca_conocimiento.md`, `processed/{documents.jsonl, pages.jsonl, quality_report.json}` | Biblioteca de Conocimiento verificada, hashes SHA-256 e índice textual Nivel 1. |
| `03_evidence/` | `codebook_capacidades_ia.md`, `matriz_temas_topicos.csv`, `matriz_cruces_tematicos.csv`, `matriz_escenarios_prospectiva.csv`, `matriz_temas_y_escenarios.md`, `evidence_matrix.csv` | Taxonomía, cruces temáticos, escenarios comparados y evidencia atómica trazable. |
| `04_analysis/` | `datos_encuestas_e_indicadores_ia.csv/.json`, `adopcion_ia_latam_cepal_2025.csv`, `escenarios_pib_bid_alc_10a.csv`, `diccionario_datos.md`, `corpus_ia.sqlite`, `analisis_comparativo_capacidades_ia.md`, `scripts/analizar_corpus_ia.py` | Dataset maestro, tablas regionales, base SQLite FTS5, síntesis comparativa y CLI reproducible. |
| `05_ia_registro/` | `bitacora_uso_ia.md` | Registro de interacciones y Declaración AID validada. |
| `06_documentos/` | *(carpeta lista para informes finales / capítulos / policy briefs CIOdD-UNED)* | Producción editorial posterior basada en la evidencia verificada. |
| `07_auditoria/` | `traceability_matrix.csv`, `audit_report.md` | Trazabilidad claim → análisis → evidencia → documento y dictamen de calidad. |
