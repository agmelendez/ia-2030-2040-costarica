#!/usr/bin/env python3
"""
Integra de forma idempotente los 6 acervos estructurados (PISA, EAG, EF EPI, WEF, PNUD AILA, OMPI GII) en:
  1. 02_corpus/corpus_catalog.csv (28 fuentes)
  2. 02_corpus/biblioteca_conocimiento.md
  3. 03_evidence/matriz_temas_topicos.csv + 03_evidence/matriz_cruces_tematicos.csv
  4. 03_evidence/temas_separados_granulares.csv + 03_evidence/tabla_unificacion_temas_y_criterios.csv
  5. 03_evidence/evidence_matrix.csv (EV-001 a EV-083, esquema v0.3.0)
  6. 04_analysis/datos_encuestas_e_indicadores_ia.csv + .json (IND-001 a IND-071)
  7. 04_analysis/corpus_ia.sqlite (sincronización de tablas derivadas si la BD existe)

Autoría: Agustín Gómez Meléndez — CIOdD, Universidad de Costa Rica (2026).
"""

import csv
import json
import os
import sqlite3
from pathlib import Path

BASE = str(Path(__file__).resolve().parent.parent.parent)
DB_PATH = os.path.join(BASE, "04_analysis", "corpus_ia.sqlite")

NEW_IDS = {"CORPUS-PISA-2025", "CORPUS-EAG-2026", "CORPUS-EF-EPI-2026", "CORPUS-WEF-FOJ-2327", "CORPUS-AILA-CR-2026", "CORPUS-GII-2026"}

# ==============================================================================
# 1. UPDATE 02_corpus/corpus_catalog.csv
# ==============================================================================
cat_path = os.path.join(BASE, "02_corpus/corpus_catalog.csv")
with open(cat_path, encoding="utf-8-sig") as f:
    cat_reader = csv.DictReader(f)
    cat_fields = cat_reader.fieldnames
    cat_rows = [r for r in cat_reader if r["document_id"] not in NEW_IDS]

NEW_CATALOG = [
    {
        "document_id": "CORPUS-PISA-2025",
        "file_name": "0. Reportes PISA 1970-2025/ (Vol. I PISA 2025 + Microdatos 2018-2025 + Notas CIOdD-UCR)",
        "title": "OCDE PISA 2000–2025: Desempeño de Costa Rica, Aprendizaje en el Mundo Digital e IA Generativa (Microdatos Auditados 2018–2025)",
        "institution": "Organización para la Cooperación y el Desarrollo Económicos (OCDE) / Auditoría CIOdD-UCR",
        "authors": "OCDE; Gómez Meléndez, A. (auditoría de microdatos BRR-Fay CIOdD-UCR)",
        "publication_date": "2026-11-26",
        "year": "2026",
        "language": "ES/EN",
        "doc_type": "Acervo estructurado + microdatos + informe técnico",
        "authority_level": "international_org",
        "macro_axis": "Educación y Talento",
        "geo_scope": "Costa Rica (n=6.881; 202 centros), América Latina (CHL, URY, MEX, COL) y OCDE-35",
        "temporal_scope": "2000–2025 (auditoría exhaustiva 2018–2025)",
        "page_count": "0",
        "total_words": "0",
        "extraction_quality": "0.990",
        "has_empirical_data": "Sí",
        "has_scenarios": "No",
        "ai_capability_focus": "Aprendizaje en el Mundo Digital (resolución computacional 452 vs 500 OCDE), uso de IA generativa para aprender (50,06 % vs 45,52 %), competencias STEM/lectura base cohorte 2030",
        "scope_summary": "Microdatos oficiales PISA 2018-2025 (45/45 medias y 90/90 niveles cotejados PASS con BRR-Fay 80 réplicas y 10 valores plausibles). Documenta rezago matemático de Costa Rica (387,1 [382,7; 391,5]; 69,5 % bajo Nivel 2), exclusión escolar (27 % fuera del universo PISA), ausencia de ESCS post-2018, no aplicación del módulo de inglés FLA y paradoja adolescente en IA generativa.",
        "apa7_reference": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026c). PISA 2025 Results (Volume I): Core Competencies and Learning in the Digital World [Microdatos auditados por el Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica, 2026]. OECD Publishing.",
        "checksum_sha256": "structured_corpus_pisa_2018_2025"
    },
    {
        "document_id": "CORPUS-EAG-2026",
        "file_name": "0. Education at a Glance OCDE/ (Serie 2009-2026 + Nota País CR 2026 + Protocolo QA)",
        "title": "OCDE Education at a Glance (2009–2026): Capital Humano, NEET, Financiamiento Educativo y Transición Demográfica en Costa Rica",
        "institution": "Organización para la Cooperación y el Desarrollo Económicos (OCDE) / Protocolo QA CIOdD-UCR",
        "authors": "OCDE; Gómez Meléndez, A. (protocolo QA y extracción ESPJ CIOdD-UCR)",
        "publication_date": "2026-09-29",
        "year": "2026",
        "language": "EN/ES",
        "doc_type": "Acervo estructurado + indicadores oficiales OCDE",
        "authority_level": "international_org",
        "macro_axis": "Educación y Talento",
        "geo_scope": "Costa Rica frente a promedio OCDE y pares latinoamericanos (CHL, COL, MEX, BRA)",
        "temporal_scope": "2009–2026 (proyección demográfica 2024–2033)",
        "page_count": "0",
        "total_words": "0",
        "extraction_quality": "0.980",
        "has_empirical_data": "Sí",
        "has_scenarios": "Parcial",
        "ai_capability_focus": "Escolaridad base y terciaria para absorción de IA, transición juvenil NEET, brecha vocacional CINE, inversión educativa por alumno y bono demográfico (−28 % en 5–14 años)",
        "scope_summary": "Serie 2009–2026 con ancla en Education at a Glance 2026 y Nota de País Costa Rica. Verifica 35 % de jóvenes 25–34 sin secundaria superior (vs 12 % OCDE), 20 % NEET 18–24 (11 % desempleados), 28 % terciaria adulta (vs 43 %), caída del gasto público educativo de 6,4 % a 4,7 % del PIB (USD 7.028 vs 13.601 PPA) y caída demográfica proyectada de −28 % en 5–14 años. Incluye alerta QA Grado D sobre Tabla A2.2 mujeres 2025.",
        "apa7_reference": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026a). Education at a Glance 2026: OECD Indicators (Country Note: Costa Rica). OECD Publishing.",
        "checksum_sha256": "structured_corpus_eag_2009_2026"
    },
    {
        "document_id": "CORPUS-EF-EPI-2026",
        "file_name": "0. EF EPI English/ (ef_epi_db 2011-2026 + Informe Técnico Costa Rica EF EPI)",
        "title": "EF English Proficiency Index (2011–2026): Retroceso de Costa Rica en Paneles Balanceados, Cuatro Habilidades y Fractura Territorial/Género",
        "institution": "EF Education First / Análisis longitudinal CIOdD-UCR",
        "authors": "EF Education First; Gómez Meléndez, A. (análisis longitudinal y paneles balanceados CIOdD-UCR)",
        "publication_date": "2026-11-15",
        "year": "2026",
        "language": "EN/ES",
        "doc_type": "Base longitudinal estructurada + informe técnico",
        "authority_level": "industry_research",
        "macro_axis": "Educación y Talento",
        "geo_scope": "Costa Rica (incl. Heredia y San José), Centroamérica (CA-6), América Latina (20 países) y OCDE no angloparlante (28 países)",
        "temporal_scope": "2011–2026 (escala homogénea 1–800 en 2020–2026)",
        "page_count": "0",
        "total_words": "0",
        "extraction_quality": "0.990",
        "has_empirical_data": "Sí",
        "has_scenarios": "No",
        "ai_capability_focus": "Competitividad bilingüe para servicios exportables, centros compartidos y adopción de documentación, modelos y agentes de IA en inglés",
        "scope_summary": "Base de 16 ediciones (134 países, 1.423 registros país-año y 4 habilidades). Documenta caída real de Costa Rica de 534 (2024) a 488 (2026, banda Baja), descenso de #2 a #14 en ALC y −23 puestos en el panel fijo de 94 países, desplome en Listening (466), dualidad territorial (Heredia 562, San José 542) y 3.ª brecha de género más amplia del mundo (40 pts). Incluye advertencia de prueba en línea autoseleccionada EF SET.",
        "apa7_reference": "EF Education First. (2026). EF English Proficiency Index 2026 (16.ª ed.; serie longitudinal 2011–2026) [Procesamiento en paneles balanceados CIOdD-UCR, 2026]. EF Education First.",
        "checksum_sha256": "structured_corpus_ef_epi_2011_2026"
    },
    {
        "document_id": "CORPUS-WEF-FOJ-2327",
        "file_name": "0. Future Jobs Reports WEF/ (Armonización 2016-2027 + Protocolo de Alertas + Habilidades ALC)",
        "title": "Foro Económico Mundial — The Future of Jobs Report (2016–2027): Armonización Longitudinal de Habilidades de IA y Demanda Laboral en América Latina",
        "institution": "Foro Económico Mundial (WEF) / Armonización y Auditoría CIOdD-UCR",
        "authors": "World Economic Forum; Gómez Meléndez, A. (armonización 2023–2027 y protocolo de alertas CIOdD-UCR)",
        "publication_date": "2026-12-01",
        "year": "2027",
        "language": "EN/ES",
        "doc_type": "Acervo longitudinal armonizado + protocolo de alertas",
        "authority_level": "international_org",
        "macro_axis": "Economía, Productividad y Trabajo",
        "geo_scope": "Global y América Latina y el Caribe (PER, ARG, COL, MEX, BRA; Costa Rica ausente en todas las ediciones)",
        "temporal_scope": "2016–2027 (serie armonizada 2023–2027; horizonte laboral 2027–2032)",
        "page_count": "0",
        "total_words": "0",
        "extraction_quality": "0.985",
        "has_empirical_data": "Sí",
        "has_scenarios": "Sí",
        "ai_capability_focus": "Demanda de alfabetización en IA (+83 pp ALC), aplicación de IA/datos (+83 pp; 44 % difícil de contratar), escasez multilingüe (21 % ALC), reconversión laboral (65/100 trabajadores)",
        "scope_summary": "Armoniza las ediciones 2016–2027 del WEF con foco comparable en 2023–2027. Documenta disrupción de habilidades en ALC (42 % en 2025 → 45 % en 2027 vs 40 % global), auge de habilidades de IA y moderación de programación (+12 pp global / +23 pp ALC), contracción de roles administrativos/contables/servicio al cliente (−17 % a −18 %) y protocolo estricto de alertas (ausencia de Costa Rica, sesgo de grandes empresas y ruptura ALC 2023 vs 2025/2027).",
        "apa7_reference": "Foro Económico Mundial [WEF]. (2027). The Future of Jobs Report 2027 (serie armonizada 2023–2027 con alertas metodológicas CIOdD-UCR, 2026). World Economic Forum.",
        "checksum_sha256": "structured_corpus_wef_foj_2016_2027"
    },
    {
        "document_id": "CORPUS-AILA-CR-2026",
        "file_name": "Datos AILA/ (AILA Costa Rica Encuesta a Expertos n=36 + Partes Interesadas n=45, marzo 2026)",
        "title": "PNUD Evaluación del Paisaje de Inteligencia Artificial (AILA) — Costa Rica: Encuestas Primarias a Personas Expertas y Partes Interesadas (2026)",
        "institution": "Programa de las Naciones Unidas para el Desarrollo (PNUD) / Procesamiento CIOdD-UCR",
        "authors": "PNUD; Gómez Meléndez, A. (procesamiento e IC Wilson CIOdD-UCR)",
        "publication_date": "2026-03-31",
        "year": "2026",
        "language": "EN/ES",
        "doc_type": "Microdatos primarios de encuestas nacionales (informantes clave)",
        "authority_level": "international_org",
        "macro_axis": "Gobernanza, Ética y Seguridad de Frontera",
        "geo_scope": "Costa Rica (n = 36 personas expertas + n = 45 partes interesadas)",
        "temporal_scope": "Marzo de 2026",
        "page_count": "0",
        "total_words": "0",
        "extraction_quality": "0.990",
        "has_empirical_data": "Sí",
        "has_scenarios": "No",
        "ai_capability_focus": "Cómputo HPC/GPU, preparación estatal en IA, talento público, interoperabilidad de datos, barreras PyMEs, agencia reguladora, ética, privacidad y confianza",
        "scope_summary": "Dos microbases primarias de Costa Rica (marzo 2026). Documenta que 63,6 % de expertos califica el cómputo HPC como pobre/muy pobre, 78,6 % baja retención de talento IA en el Estado, 79,3 % ausencia de rendición de cuentas ética, 72,4 % sin agencia reguladora ni evaluaciones de impacto y 66,7 % de partes interesadas identifica falta de habilidades como barrera #1 para PyMEs. Muestra intencional no probabilística.",
        "apa7_reference": "Programa de las Naciones Unidas para el Desarrollo [PNUD]. (2026). Artificial Intelligence Landscape Assessment (AILA) — Costa Rica: Encuesta a personas expertas (n = 36) y partes interesadas (n = 45) [Microdatos procesados por el CIOdD-UCR]. PNUD.",
        "checksum_sha256": "structured_corpus_aila_cr_2026"
    },
    {
        "document_id": "CORPUS-GII-2026",
        "file_name": "Global Innovation Index/ (OMPI GII 2011-2026 + Informe Auditado CIOdD-UCR v2.1 + 33/33 Cotejo Visual)",
        "title": "OMPI Índice Mundial de Innovación (Global Innovation Index, 2011–2026): Trayectoria de Costa Rica, Enclave IED y Brecha de Capital Humano",
        "institution": "Organización Mundial de la Propiedad Intelectual (OMPI/WIPO) / Auditoría v2.1 CIOdD-UCR",
        "authors": "OMPI (coedición Cornell/INSEAD 2011–2020); Gómez Meléndez, A. (auditoría v2.1 UE-27 CIOdD-UCR)",
        "publication_date": "2026-10-29",
        "year": "2026",
        "language": "EN/ES",
        "doc_type": "Acervo longitudinal 16 ediciones + informe técnico auditado",
        "authority_level": "international_org",
        "macro_axis": "Economía, Productividad y Trabajo",
        "geo_scope": "Costa Rica frente a Centroamérica, ALC (sin CR), EE. UU. y UE-27 constante (N = 125–143; 139 en 2026)",
        "temporal_scope": "2011–2026 (Período I 2011–2017; Transición 2018–2021; Período II 2022–2026)",
        "page_count": "0",
        "total_words": "0",
        "extraction_quality": "0.990",
        "has_empirical_data": "Sí",
        "has_scenarios": "No",
        "ai_capability_focus": "Innovación, IED greenfield I+D/alta tecnología (#1 mundial), servicios TIC (#14), capital humano e investigación (#95), graduados STEM (#99) y financiamiento startups (#79)",
        "scope_summary": "Serie auditada de 16 ediciones (33/33 cotejo visual PASS). Costa Rica se ubica en puesto 70/139 (percentil 50,0; IC JRC [63, 75]; #1 CA, #5 ALC), con fractura entre fortalezas de enclave global (#1 IED high-tech, #14 servicios TIC) y debilidades locales (Capital Humano #95, graduados STEM #99, vínculo U-industria #96, Productos #76 vs Insumos #62). Comparabilidad limitada 2011-17 vs 2022-26 por quiebre metodológico 2022.",
        "apa7_reference": "Organización Mundial de la Propiedad Intelectual [OMPI]. (2026). Global Innovation Index 2026 (y serie 2011–2025; auditoría longitudinal v2.1 CIOdD-UCR). WIPO.",
        "checksum_sha256": "structured_corpus_gii_2011_2026"
    }
]

cat_rows.extend(NEW_CATALOG)
with open(cat_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cat_fields)
    w.writeheader()
    w.writerows(cat_rows)

# ==============================================================================
# 2. UPDATE 02_corpus/biblioteca_conocimiento.md (idempotent Section 5)
# ==============================================================================
bib_path = os.path.join(BASE, "02_corpus/biblioteca_conocimiento.md")
bib_txt = open(bib_path, encoding="utf-8").read()
marker = "\n## 5. Acervos Estructurados Adicionales Incorporados (Capital Humano, Educación, Inglés y Demanda Laboral)"
if marker in bib_txt:
    bib_txt = bib_txt[:bib_txt.index(marker)]

sec5 = marker + """

> **Actualización de biblioteca (diciembre de 2026):** Para fortalecer el contexto estructural, institucional y de capital humano hacia 2030 y 2040, se incorporaron **6 acervos estructurados adicionales** con sus propios protocolos metodológicos y controles de calidad (`22 informes PDF de IA + 6 acervos estructurados = 28 fuentes catalogadas`, más las encuestas nacionales INEC/MICITT y los escenarios externos `AI-2027` / `AI-2040`).

| ID | Acervo estructurado | Institución / Procesamiento | Cobertura Costa Rica | Hallazgo clave verificado | Alerta metodológica obligatoria |
|---|---|---|---|---|---|
| `CORPUS-PISA-2025` | **OCDE PISA 2000–2025 (Microdatos Auditados 2018–2025)** | OCDE / Auditoría BRR-Fay CIOdD-UCR | **Sí** (`n = 6.881`, 202 centros en 2025) | Matemática `387,1` (IC 95 % `[382,7; 391,5]`; `69,5 %` bajo Nivel 2), resolución computacional `452` vs `500` OCDE, uso semanal/diario de IA generativa `50,06 %` vs `45,52 %` OCDE, `27 %` fuera del universo PISA (`CI3 = 73,0 %`), Ciencias `+13,0` pts (`p Holm = 0,017`). | No existe ESCS en Costa Rica post-2018; suma de uso de IA generativa es descriptiva (sin EE de covarianza); Costa Rica NO aplicó el módulo opcional de inglés FLA en PISA 2025. |
| `CORPUS-EAG-2026` | **OCDE Education at a Glance (2009–2026)** | OCDE / Protocolo QA CIOdD-UCR | **Sí** (Nota de País CR 2026, pub. 29 sep. 2026) | `35 %` de 25–34 sin secundaria superior (vs `12 %` OCDE), `20 %` NEET 18–24 (`11 %` desempleados), `28 %` terciaria adulta (vs `43 %`), gasto público educativo cayó de `6,4 %` a `4,7 %` PIB (`USD 7.028` vs `13.601` PPA), caída demográfica `−28 %` en 5–14 años (2024–2033). | Excluir anomalía impresa en Tabla A2.2 mujeres 2025 (QA Grado D); comparar solo gasto público (`m` en total CR); no mezclar Fig. A4.1 (media nacional=100) con Tabla A4.1 (secundaria superior=100). |
| `CORPUS-EF-EPI-2026` | **EF English Proficiency Index (2011–2026)** | EF Education First / Paneles balanceados CIOdD-UCR | **Sí** (nacional + Heredia, San José y 4 habilidades) | Caída de `−46` pts en 2 años (`534` → `488`, banda Baja), descenso de `#2` a `#14` en ALC y `#35 → #58` en panel fijo de 94 países; Listening cayó a `466` (`−30` pts); Heredia `562` / San José `542`; brecha de género de `40` pts (3.ª mayor mundial). | Nunca mezclar escala `0–100` (2011–2019) con `1–800` (2020–2026); prueba en línea autoseleccionada EF SET (sin IC muestral). En 2025 el impacto de añadir Speaking/Writing en CR fue `0` pts (Apéndice E). |
| `CORPUS-WEF-FOJ-2327` | **WEF Future of Jobs Reports (2016–2027, armonizado 2023–2027)** | Foro Económico Mundial / Armonización CIOdD-UCR | **No** (ausente en todas las ediciones — referencia ALC) | Disrupción de habilidades en ALC `42 % → 45 %` (vs `40 %` global); Aplicación de IA y Alfabetización en IA `+83 pp` netos (`44 %` difícil de contratar, #1 en ALC); Multilingüismo `21 %` difícil de contratar (2× global); `65/100` trabajadores ALC requieren capacitación hacia 2032. | Costa Rica sin perfil país; cubre grandes empleadores formales (muestra de conveniencia sin IC; expectativas ≠ resultados); nunca comparar ALC 2023 (empresas que operan) con ALC 2025/2027 (empresas con sede regional) ni comparar millones brutos de empleos entre ediciones. |
| `CORPUS-AILA-CR-2026` | **PNUD Evaluación del Paisaje de IA — AILA Costa Rica (marzo 2026)** | PNUD / Procesamiento CIOdD-UCR | **Sí** (`n = 36` personas expertas + `n = 45` partes interesadas) | `63,6 %` evalúa cómputo HPC pobre/muy pobre; `78,6 %` baja retención estatal de talento IA; `79,3 %` sin marco ético de rendición de cuentas; `72,4 %` sin agencia reguladora ni evaluaciones de impacto; `66,7 %` señala falta de habilidades como barrera #1 PyME. | Muestra intencional no probabilística de informantes clave; IC 95 % Wilson de referencia sobre respondientes del ítem (no generalizable a toda la población). |
| `CORPUS-GII-2026` | **OMPI Índice Mundial de Innovación — GII (2011–2026, v2.1)** | OMPI / Auditoría v2.1 CIOdD-UCR (33/33 visual) | **Sí** (16 ediciones; perfil 2026 p. 169) | Costa Rica **70/139** (percentil `50,0`; IC JRC `[63, 75]`; `#1/6` CA, `#5/20` ALC); fractura dual entre **#1 mundial en IED high-tech/I+D greenfield** y **#14 en servicios TIC** frente a **#95 Capital Humano**, **#99 graduados STEM**, **#96 vínculo U-industria** y Productos `#76` vs Insumos `#62`. | `COMPARABILIDAD = limitada` entre 2011–2017 y 2022–2026 por quiebre metodológico de 2022; citar siempre denominador `N`, usar percentil y respetar IC JRC; medianas excluyen a CR; referencia europea UE-27 constante; sin pilares en 2018–2019. |

### Referencias APA 7 de los 6 nuevos acervos

- EF Education First. (2026). *EF English Proficiency Index 2026: A ranking of 123 countries and regions by English skills* (16.ª ed.; serie longitudinal 2011–2026). EF Education First.
- Foro Económico Mundial [WEF]. (2027). *The Future of Jobs Report 2027* (y serie armonizada 2023–2027). World Economic Forum.
- Organización Mundial de la Propiedad Intelectual [OMPI]. (2026). *Global Innovation Index 2026* (serie 2011–2026 auditada v2.1 CIOdD-UCR; ediciones 2011–2020 coeditadas con INSEAD y Cornell University). WIPO.
- Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026a). *Education at a Glance 2026: OECD Indicators* (incluyendo Country Note: Costa Rica). OECD Publishing.
- Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026c). *PISA 2025 Results (Volume I): Core Competencies and Learning in the Digital World* [Microdatos auditados por el Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica, 2026]. OECD Publishing.
- Programa de las Naciones Unidas para el Desarrollo [PNUD]. (2026). *Artificial Intelligence Landscape Assessment (AILA) — Costa Rica: Encuesta a personas expertas (n = 36) y partes interesadas (n = 45)* [Microdatos, marzo 2026]. PNUD.
"""
with open(bib_path, "w", encoding="utf-8") as f:
    f.write(bib_txt + sec5)

# ==============================================================================
# 3. UPDATE 03_evidence/matriz_temas_topicos.csv & matriz_cruces_tematicos.csv
# ==============================================================================
mat_path = os.path.join(BASE, "03_evidence/matriz_temas_topicos.csv")
with open(mat_path, encoding="utf-8-sig") as f:
    mr = csv.DictReader(f)
    m_fields = mr.fieldnames
    m_rows = [r for r in mr if r["document_id"] not in NEW_IDS]

topic_cols = [c for c in m_fields if c.startswith("T")]

NEW_TOPIC_ROWS = [
    {
        "document_id": "CORPUS-PISA-2025",
        "title": "OCDE PISA 2000–2025: Costa Rica, Mundo Digital e IA Generativa",
        "institution": "OCDE / Auditoría CIOdD-UCR",
        "macro_axis": "Educación y Talento",
        "T01_Escenarios_y_Prospectiva": "1",
        "T02_Productividad_y_Economía": "1",
        "T03_Empleo_Trabajo_y_Habilidades": "3",
        "T04_Adopción_Empresarial_y_Estrategia": "0",
        "T05_Gestión_Pública_y_Estado": "2",
        "T06_Gobernanza_Ética_y_Regulación": "1",
        "T07_Datos_Privacidad_y_Calidad_Estadística": "3",
        "T08_Seguridad_de_Frontera_y_Riesgos_Catastróficos": "0",
        "T09_Educación_Superior_y_Evaluación": "3",
        "T10_Bienestar_Percepción_y_Sociedad": "2",
        "T11_Capacidades_Agénticas_y_Uso_Técnico": "2",
        "T12_Infraestructura_Energía_y_Sostenibilidad": "0",
        "T13_Medición_Índices_y_Encuestas_Empíricas": "3",
        "T14_Enfoque_ALC_y_Brechas_de_Desarrollo": "3",
        "paginas_ancla_escenarios_T01": "PISA 2025 Vol. I + Nota técnica CIOdD-UCR (cohorte laboral 2030)"
    },
    {
        "document_id": "CORPUS-EAG-2026",
        "title": "OCDE Education at a Glance (2009–2026) — Costa Rica y OCDE",
        "institution": "OCDE / Protocolo QA CIOdD-UCR",
        "macro_axis": "Educación y Talento",
        "T01_Escenarios_y_Prospectiva": "2",
        "T02_Productividad_y_Economía": "2",
        "T03_Empleo_Trabajo_y_Habilidades": "3",
        "T04_Adopción_Empresarial_y_Estrategia": "0",
        "T05_Gestión_Pública_y_Estado": "3",
        "T06_Gobernanza_Ética_y_Regulación": "1",
        "T07_Datos_Privacidad_y_Calidad_Estadística": "3",
        "T08_Seguridad_de_Frontera_y_Riesgos_Catastróficos": "0",
        "T09_Educación_Superior_y_Evaluación": "3",
        "T10_Bienestar_Percepción_y_Sociedad": "2",
        "T11_Capacidades_Agénticas_y_Uso_Técnico": "0",
        "T12_Infraestructura_Energía_y_Sostenibilidad": "0",
        "T13_Medición_Índices_y_Encuestas_Empíricas": "3",
        "T14_Enfoque_ALC_y_Brechas_de_Desarrollo": "3",
        "paginas_ancla_escenarios_T01": "EAG 2026 Tabla 7 (proyección demográfica 2024–2033) y Nota País CR"
    },
    {
        "document_id": "CORPUS-EF-EPI-2026",
        "title": "EF English Proficiency Index (2011–2026) — Costa Rica, ALC y OCDE",
        "institution": "EF Education First / CIOdD-UCR",
        "macro_axis": "Educación y Talento",
        "T01_Escenarios_y_Prospectiva": "1",
        "T02_Productividad_y_Economía": "2",
        "T03_Empleo_Trabajo_y_Habilidades": "3",
        "T04_Adopción_Empresarial_y_Estrategia": "2",
        "T05_Gestión_Pública_y_Estado": "1",
        "T06_Gobernanza_Ética_y_Regulación": "0",
        "T07_Datos_Privacidad_y_Calidad_Estadística": "3",
        "T08_Seguridad_de_Frontera_y_Riesgos_Catastróficos": "0",
        "T09_Educación_Superior_y_Evaluación": "2",
        "T10_Bienestar_Percepción_y_Sociedad": "1",
        "T11_Capacidades_Agénticas_y_Uso_Técnico": "1",
        "T12_Infraestructura_Energía_y_Sostenibilidad": "0",
        "T13_Medición_Índices_y_Encuestas_Empíricas": "3",
        "T14_Enfoque_ALC_y_Brechas_de_Desarrollo": "3",
        "paginas_ancla_escenarios_T01": "Informe Técnico Costa Rica EF EPI 2011–2026 (paneles balanceados)"
    },
    {
        "document_id": "CORPUS-WEF-FOJ-2327",
        "title": "WEF Future of Jobs (2016–2027) — Armonización Habilidades ALC",
        "institution": "Foro Económico Mundial / CIOdD-UCR",
        "macro_axis": "Economía, Productividad y Trabajo",
        "T01_Escenarios_y_Prospectiva": "3",
        "T02_Productividad_y_Economía": "3",
        "T03_Empleo_Trabajo_y_Habilidades": "3",
        "T04_Adopción_Empresarial_y_Estrategia": "3",
        "T05_Gestión_Pública_y_Estado": "2",
        "T06_Gobernanza_Ética_y_Regulación": "1",
        "T07_Datos_Privacidad_y_Calidad_Estadística": "3",
        "T08_Seguridad_de_Frontera_y_Riesgos_Catastróficos": "0",
        "T09_Educación_Superior_y_Evaluación": "2",
        "T10_Bienestar_Percepción_y_Sociedad": "1",
        "T11_Capacidades_Agénticas_y_Uso_Técnico": "3",
        "T12_Infraestructura_Energía_y_Sostenibilidad": "1",
        "T13_Medición_Índices_y_Encuestas_Empíricas": "3",
        "T14_Enfoque_ALC_y_Brechas_de_Desarrollo": "3",
        "paginas_ancla_escenarios_T01": "Informe Armonizado FoJ 2023–2027 (horizonte laboral 2027–2032)"
    },
    {
        "document_id": "CORPUS-AILA-CR-2026",
        "title": "PNUD AILA Costa Rica (2026) — Encuestas Expertos y Partes Interesadas",
        "institution": "PNUD / CIOdD-UCR",
        "macro_axis": "Gobernanza, Ética y Seguridad de Frontera",
        "T01_Escenarios_y_Prospectiva": "1",
        "T02_Productividad_y_Economía": "1",
        "T03_Empleo_Trabajo_y_Habilidades": "2",
        "T04_Adopción_Empresarial_y_Estrategia": "3",
        "T05_Gestión_Pública_y_Estado": "3",
        "T06_Gobernanza_Ética_y_Regulación": "3",
        "T07_Datos_Privacidad_y_Calidad_Estadística": "3",
        "T08_Seguridad_de_Frontera_y_Riesgos_Catastróficos": "2",
        "T09_Educación_Superior_y_Evaluación": "1",
        "T10_Bienestar_Percepción_y_Sociedad": "2",
        "T11_Capacidades_Agénticas_y_Uso_Técnico": "2",
        "T12_Infraestructura_Energía_y_Sostenibilidad": "3",
        "T13_Medición_Índices_y_Encuestas_Empíricas": "3",
        "T14_Enfoque_ALC_y_Brechas_de_Desarrollo": "3",
        "paginas_ancla_escenarios_T01": "Microdatos AILA Costa Rica (marzo 2026): cómputo, gobierno, regulación y PyMEs"
    },
    {
        "document_id": "CORPUS-GII-2026",
        "title": "OMPI Índice Mundial de Innovación (2011–2026) — Auditoría Costa Rica v2.1",
        "institution": "OMPI / CIOdD-UCR",
        "macro_axis": "Economía, Productividad y Trabajo",
        "T01_Escenarios_y_Prospectiva": "1",
        "T02_Productividad_y_Economía": "3",
        "T03_Empleo_Trabajo_y_Habilidades": "2",
        "T04_Adopción_Empresarial_y_Estrategia": "3",
        "T05_Gestión_Pública_y_Estado": "2",
        "T06_Gobernanza_Ética_y_Regulación": "1",
        "T07_Datos_Privacidad_y_Calidad_Estadística": "3",
        "T08_Seguridad_de_Frontera_y_Riesgos_Catastróficos": "0",
        "T09_Educación_Superior_y_Evaluación": "3",
        "T10_Bienestar_Percepción_y_Sociedad": "1",
        "T11_Capacidades_Agénticas_y_Uso_Técnico": "1",
        "T12_Infraestructura_Energía_y_Sostenibilidad": "3",
        "T13_Medición_Índices_y_Encuestas_Empíricas": "3",
        "T14_Enfoque_ALC_y_Brechas_de_Desarrollo": "3",
        "paginas_ancla_escenarios_T01": "Nota Técnica GII 2011–2026 v2.1 (quiebre 2022 y dualidad IED vs Capital Humano)"
    }
]

for r in NEW_TOPIC_ROWS:
    ge2 = sum(1 for c in topic_cols if int(r[c]) >= 2)
    eq3 = sum(1 for c in topic_cols if int(r[c]) == 3)
    r["amplitud_temas_sustantivos_ge2"] = str(ge2)
    r["temas_eje_central_eq3"] = str(eq3)
m_rows.extend(NEW_TOPIC_ROWS)

with open(mat_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=m_fields)
    w.writeheader()
    w.writerows(m_rows)

# Recompute co-occurrence matrix 03_evidence/matriz_cruces_tematicos.csv
cruces_path = os.path.join(BASE, "03_evidence/matriz_cruces_tematicos.csv")
with open(cruces_path, encoding="utf-8-sig") as f:
    cr_rows_old = list(csv.DictReader(f))
t_ids = [r["topic_id"] for r in cr_rows_old]
t_names = {r["topic_id"]: r["topic_name"] for r in cr_rows_old}
t_col_map = {c.split("_")[0]: c for c in topic_cols}

cr_rows_new = []
for ti in t_ids:
    row = {"topic_id": ti, "topic_name": t_names[ti]}
    ci = t_col_map[ti]
    for tj in t_ids:
        cj = t_col_map[tj]
        cnt = sum(1 for doc in m_rows if int(doc[ci]) >= 2 and int(doc[cj]) >= 2)
        row[tj] = str(cnt)
    cr_rows_new.append(row)

with open(cruces_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["topic_id", "topic_name"] + t_ids)
    w.writeheader()
    w.writerows(cr_rows_new)

# ==============================================================================
# 4. UPDATE 03_evidence/temas_separados_granulares.csv & tabla_unificacion_temas_y_criterios.csv
# ==============================================================================
st_path = os.path.join(BASE, "03_evidence/temas_separados_granulares.csv")
with open(st_path, encoding="utf-8-sig") as f:
    sr = csv.DictReader(f)
    st_fields = sr.fieldnames
    st_rows = [r for r in sr if r["source_id"] not in NEW_IDS]

st_cols = [c for c in st_fields if c.startswith("ST-")]

def make_st_row(sid, title, inst, scores):
    row = {"source_id": sid, "source_class": "structured_corpus", "title": title, "institution": inst}
    ge2 = 0
    for c in st_cols:
        v = scores.get(c, 0)
        row[c] = str(v)
        if v >= 2:
            ge2 += 1
    row["total_subtemas_sustantivos_ge2"] = str(ge2)
    return row

st_rows.extend([
    make_st_row("CORPUS-PISA-2025", "OCDE PISA 2000–2025: Costa Rica, Mundo Digital e IA Generativa", "OCDE / CIOdD-UCR",
                {"ST-08": 3, "ST-14": 3, "ST-19": 3, "ST-20": 3, "ST-22": 2, "ST-25": 3, "ST-27": 3, "ST-28": 3}),
    make_st_row("CORPUS-EAG-2026", "OCDE Education at a Glance (2009–2026) — Costa Rica y OCDE", "OCDE / CIOdD-UCR",
                {"ST-06": 2, "ST-08": 3, "ST-11": 2, "ST-14": 3, "ST-19": 3, "ST-20": 3, "ST-25": 3, "ST-27": 3, "ST-28": 3}),
    make_st_row("CORPUS-EF-EPI-2026", "EF English Proficiency Index (2011–2026) — Costa Rica, ALC y OCDE", "EF Education First / CIOdD-UCR",
                {"ST-06": 2, "ST-08": 3, "ST-09": 2, "ST-14": 3, "ST-19": 2, "ST-25": 3, "ST-27": 3, "ST-28": 3}),
    make_st_row("CORPUS-WEF-FOJ-2327", "WEF Future of Jobs (2016–2027) — Armonización Habilidades ALC", "WEF / CIOdD-UCR",
                {"ST-01": 3, "ST-05": 2, "ST-06": 3, "ST-07": 3, "ST-08": 3, "ST-09": 3, "ST-14": 3, "ST-22": 3, "ST-25": 3, "ST-27": 3, "ST-28": 3}),
    make_st_row("CORPUS-AILA-CR-2026", "PNUD AILA Costa Rica (2026) — Encuestas Expertos y Partes Interesadas", "PNUD / CIOdD-UCR",
                {"ST-10": 3, "ST-11": 3, "ST-12": 3, "ST-13": 3, "ST-14": 3, "ST-15": 3, "ST-16": 3, "ST-18": 2, "ST-24": 3, "ST-25": 3, "ST-28": 3}),
    make_st_row("CORPUS-GII-2026", "OMPI Índice Mundial de Innovación (2011–2026) — Costa Rica v2.1", "OMPI / CIOdD-UCR",
                {"ST-05": 3, "ST-06": 2, "ST-10": 3, "ST-14": 3, "ST-19": 3, "ST-20": 3, "ST-24": 3, "ST-25": 3, "ST-27": 3, "ST-28": 3}),
])

with open(st_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=st_fields)
    w.writeheader()
    w.writerows(st_rows)

# Recompute tabla_unificacion_temas_y_criterios.csv counts
uni_path = os.path.join(BASE, "03_evidence/tabla_unificacion_temas_y_criterios.csv")
with open(uni_path, encoding="utf-8-sig") as f:
    ur = csv.DictReader(f)
    u_fields = ur.fieldnames
    u_rows = list(ur)

for u in u_rows:
    sid = u["subtheme_id"]
    ge2_list = [r["source_id"] for r in st_rows if int(r.get(sid, "0")) >= 2]
    eq3_cnt = sum(1 for r in st_rows if int(r.get(sid, "0")) == 3)
    u["fuentes_sustantivas_ge2_n"] = str(len(ge2_list))
    u["fuentes_eje_central_eq3_n"] = str(eq3_cnt)
    u["lista_fuentes_ge2"] = "; ".join(ge2_list)

with open(uni_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=u_fields)
    w.writeheader()
    w.writerows(u_rows)

# ==============================================================================
# 5. UPDATE 03_evidence/evidence_matrix.csv (append EV-064..EV-077 idempotently)
# ==============================================================================
ev_path = os.path.join(BASE, "03_evidence/evidence_matrix.csv")
with open(ev_path, encoding="utf-8-sig") as f:
    er = csv.DictReader(f)
    ev_fields = er.fieldnames
    ev_rows = [r for r in er if int(r["evidence_id"].split("-")[1]) <= 63]

NEW_EVIDENCE = [
    ("EV-064", "CORPUS-PISA-2025", "PISA02/03/04/07 (Vol. I)", "Competencias fundamentales cohorte 2030", "PISA02_medias.csv; PISA03_niveles.csv",
     "quantitative_survey", "microdata_audited_brr_fay", "O3; O5", "H-CR1", "T03; T09; T13; T14",
     "En PISA 2025 (n=6.881, 202 centros), Costa Rica obtuvo 387,1 en Matemática (IC 95 % [382,7; 391,5], EE=2,3; −78,4 pts bajo OCDE-35; −15,2 pts vs 2018, p Holm=0,004), con 69,5 % bajo Nivel 2 básico y 0,12 % en Niveles 5–6; brecha de género +22,3 pts (EE=2,4) a favor de hombres. Lectura: 416,0 [410,6; 421,4] (brecha −14,3 pts a favor de mujeres); Ciencias: 424,0 [418,9; 429,0] (+13,0 pts vs 2022, p Holm=0,017).",
     "387.1", "puntos PISA", "n=6.881 estudiantes de 15 años (BRR-Fay 80 réplicas, 10 VP)", "2025", "Costa Rica", "Estudiantes de 15 años en 7.º grado o superior",
     "supports_H-CR1", "verified_primary", "OCDE PISA 2025 Vol. I + auditoría microdatos CIOdD-UCR (45/45 PASS)", "0.99",
     "Cohorte que ingresará al mercado laboral en 2028–2031."),
    ("EV-065", "CORPUS-PISA-2025", "PISA 2025 Vol. I LDW", "Aprendizaje en el Mundo Digital", "Módulo Learning in the Digital World",
     "quantitative_survey", "official_table_verified", "O3; O5", "H-CR1; H-CR2", "T03; T09; T11; T14",
     "En el módulo innovador Aprendizaje en el Mundo Digital de PISA 2025, Costa Rica obtuvo 452 puntos en resolución computacional de problemas frente a 500 puntos del promedio OCDE (−48 puntos).",
     "452.0", "puntos PISA", "Referencia OCDE = 500 puntos", "2025", "Costa Rica", "Estudiantes de 15 años",
     "supports_H-CR1", "verified_primary", "OCDE PISA 2025 Vol. I + Informe Componente Inglés/IA CIOdD-UCR", "0.97",
     "Equivale a más de un año escolar de rezago en pensamiento computacional."),
    ("EV-066", "CORPUS-PISA-2025", "Tabla I.B1.4.53", "Uso adolescente de IA generativa para aprender", "PISA 2025 Tabla I.B1.4.53",
     "quantitative_survey", "official_table_verified", "O3; O5", "H-CR2", "T09; T11; T13; T14",
     "El 50,06 % de estudiantes de 15 años en Costa Rica reportó usar IA generativa semanal o diariamente para aprender, frente a 45,52 % en el promedio OCDE (suma descriptiva de categorías publicadas sin EE de covarianza; no inferir significancia estadística).",
     "50.06", "% estudiantes", "Estudiantes de 15 años evaluados en PISA 2025", "2025", "Costa Rica", "Estudiantes de 15 años",
     "supports_H-CR2", "verified_primary", "OCDE PISA 2025 Vol. I Tabla I.B1.4.53", "0.95",
     "Reproduce en adolescentes la paradoja uso masivo ≠ competencia computacional."),
    ("EV-067", "CORPUS-PISA-2025", "PISA01 + HALLAZGO_ESCS", "Cobertura escolar y vacíos de medición PISA", "PISA01_cobertura.csv; HALLAZGO_ESCS_COSTA_RICA_MICRODATOS.md",
     "quantitative_survey", "microdata_audited_brr_fay", "O4; O5", "H-CR1", "T07; T09; T13; T14",
     "El Coverage Index 3 de Costa Rica fue 73,0 % en 2025 (54.313 de 74.394 jóvenes de 15 años), dejando fuera al 27,0 % (~20.081 adolescentes). Además, no es estimable el índice socioeconómico ESCS en 2022 ni 2025 en archivos públicos (en 2018 Q4−Q1 fue 71,5 pts en Matemática) y Costa Rica no aplicó el módulo opcional de inglés FLA en PISA 2025.",
     "73.0", "% cobertura poblacional", "74.394 adolescentes de 15 años en Costa Rica", "2018-2025", "Costa Rica", "Población de 15 años",
     "supports_H-CR1", "verified_primary", "OCDE PISA 2025 + auditoría CIOdD-UCR", "0.99",
     "Vacío estadístico crítico para monitoreo de equidad educativa."),
    ("EV-068", "CORPUS-EAG-2026", "Tablas A1.1, A1.2, A1.3", "Escolaridad adulta y juvenil en Costa Rica", "Education at a Glance 2026 Country Note CR",
     "quantitative_survey", "official_table_verified", "O3; O5", "H-CR1", "T03; T09; T13; T14",
     "En Education at a Glance 2026 (datos 2025), 35 % de jóvenes adultos de 25–34 años en Costa Rica carece de secundaria superior (vs 12 % OCDE; hombres 39 %, mujeres 31 %), solo 28 % de adultos 25–64 tiene educación terciaria (vs 43 % OCDE; ~51 % sin secundaria superior) y apenas 2 % tiene secundaria superior vocacional como credencial máxima (vs 21 % OCDE; sujeta a hipótesis rivales CINE).",
     "35.0", "% jóvenes 25-34 sin secundaria superior", "Población de 25–34 años (2025)", "2025", "Costa Rica", "Adultos jóvenes 25–34 años y adultos 25–64",
     "supports_H-CR1", "verified_primary", "OCDE Education at a Glance 2026 + QA_piloto_CR_EAG2026 (PC1/PC2 PASS)", "0.98",
     "Base educativa adulta significativamente más estrecha que el promedio OCDE."),
    ("EV-069", "CORPUS-EAG-2026", "Tablas A2.1 y A3.3", "Transición juvenil NEET y desempleo terciario", "Education at a Glance 2026 Tablas A2.1, A3.3",
     "quantitative_survey", "official_table_verified", "O3; O5", "H-CR1; H-CR3", "T03; T09; T10; T14",
     "El 20 % de jóvenes de 18–24 años en Costa Rica es NEET en 2025 (vs 13 % OCDE; 11 % desempleados y 8 % inactivos, suma redondeada a 20 %), perfil impulsado por falta de demanda laboral; además, jóvenes terciarios 25–34 enfrentan 8 % de desempleo frente a 5 % en la OCDE.",
     "20.0", "% jóvenes 18-24 NEET", "Población de 18–24 años (2025)", "2025", "Costa Rica", "Jóvenes 18–24 y 25–34 años",
     "supports_H-CR1", "verified_primary", "OCDE EAG 2026 + QA_piloto_CR_EAG2026 (PC3/PC5 PASS)", "0.98",
     "EXCLUYE expresamente Tabla A2.2 mujeres 2025 por anomalía impresa Grado D."),
    ("EV-070", "CORPUS-EAG-2026", "Fig. 3, Fig. A4.1, Tablas C1.1/C1.4", "Financiamiento educativo público y penalización salarial", "Education at a Glance 2026 Tablas C1.1, C1.4, Fig. A4.1",
     "administrative_record", "official_table_verified", "O3; O5", "H-CR1", "T02; T05; T09; T14",
     "El gasto público educativo de Costa Rica (primaria a terciaria) cayó rápidamente de 6,4 % del PIB (2015) a 4,7 % (2023), con USD 7.028 PPA por estudiante equivalente tiempo completo frente a USD 13.601 PPA en la OCDE (solo gasto público; total aparece 'm'). Además, adultos sin secundaria superior ganan 36 % menos que la media nacional (Fig. A4.1).",
     "4.70", "% del PIB (gasto público educativo)", "PIB nacional (contabilidad OCDE 2023)", "2015-2023", "Costa Rica", "Sistema educativo primaria a terciaria",
     "supports_H-CR1", "verified_primary", "OCDE Education at a Glance 2026 Country Note CR", "0.98",
     "No mezclar Fig. A4.1 (media nacional=100) con Tabla A4.1 (secundaria superior=100)."),
    ("EV-071", "CORPUS-EAG-2026", "Tabla 7 y sección docente", "Ventana demográfica educativa y juventud docente", "Education at a Glance 2026 Tabla 7",
     "demographic_projection", "official_table_verified", "O3; O5", "H-CR3", "T01; T05; T09; T14",
     "La población de 5 a 14 años en Costa Rica caerá −28 % entre 2024 y 2033 (vs −8 % OCDE), mientras la planta docente es mucho más joven (solo 9 % de docentes de secundaria tiene 55+ años vs 25 % OCDE) y calificada (2,9 % sin calificación plena vs 9,1 % OCDE), abriendo una ventana fiscal única de reinversión por estudiante.",
     "-28.0", "% cambio demográfico 5-14 años", "Cohorte infantil 5–14 años (2024–2033)", "2024-2033", "Costa Rica", "Población escolar y planta docente",
     "contextualizes_H-CR3", "verified_primary", "OCDE Education at a Glance 2026 Country Note CR", "0.97",
     "Palanca fiscal clave para los escenarios de convergencia 2030–2040."),
    ("EV-072", "CORPUS-EF-EPI-2026", "Informe Técnico CR EF EPI", "Retroceso nacional en dominio del inglés", "ef_epi_db/fact_pais_anio.csv",
     "quantitative_assessment", "structured_db_verified", "O3; O5", "H-CR1; H-CR3", "T02; T03; T13; T14",
     "Costa Rica cayó −46 puntos en el EF EPI en dos años (534 en 2024 → 516 en 2025 → 488 en 2026, banda Baja / B1 sup.), bajando de #2 a #14 de 20 en América Latina (−16,8 pts bajo media ALC balanceada 504,8), #5 de 6 en Centroamérica y #24 de 28 en OCDE no angloparlante (−68,5 pts bajo OCDE 556,5), y cayendo −23 posiciones en el panel fijo de 94 países (#35→#58).",
     "488.0", "puntos EF EPI (1-800)", "Escala homogénea 2020–2026 (panel fijo 94 países)", "2020-2026", "Costa Rica", "Adultos evaluados en línea (EF SET)",
     "supports_H-CR1", "verified_primary", "EF EPI 2011–2026 + Informe Técnico CIOdD-UCR (Apéndice E 2025 impacto 0 pts)", "0.96",
     "Prueba en línea autoseleccionada sin IC muestral; nunca mezclar escala 0–100 con 1–800."),
    ("EV-073", "CORPUS-EF-EPI-2026", "Cuatro habilidades 2026", "Desplome de comprensión auditiva (Listening) en inglés", "ef_epi_db/fact_habilidades_anio.csv",
     "quantitative_assessment", "structured_db_verified", "O3; O5", "H-CR1", "T03; T09; T13; T14",
     "En las cuatro habilidades EF EPI 2026 (dato anual sin suavizamiento AR2), Costa Rica registró Reading 522, Writing 495, Speaking 483 (empata con España y Francia) y un desplome en Listening a 466 (−30 pts en un año; brecha de −76,1 pts frente al promedio OCDE de 542,1).",
     "466.0", "puntos EF EPI Listening", "Desagregación anual 4 habilidades EF EPI 2026", "2025-2026", "Costa Rica", "Adultos evaluados en línea (EF SET)",
     "supports_H-CR1", "verified_primary", "EF EPI 2026 fact_habilidades_anio + CIOdD-UCR", "0.95",
     "Afecta empleabilidad en servicios globales bilingües y soporte técnico."),
    ("EV-074", "CORPUS-EF-EPI-2026", "Desagregación territorial y sexo", "Costa Rica de dos velocidades y brecha de género extrema en inglés", "Informe_Tecnico_Costa_Rica_EF_EPI_2011-2026.md",
     "quantitative_assessment", "structured_db_verified", "O3; O5", "H-CR1; H-CR2", "T03; T10; T13; T14",
     "En EF EPI 2026, Heredia se mantiene en nivel Alto (562, por encima del promedio OCDE de 556,7) y San José alcanza 542 (+54 pts sobre la media nacional), mientras la brecha de género en Costa Rica alcanzó 40 puntos a favor de los hombres (3.ª más amplia del mundo y casi 3× el promedio latinoamericano de 14 pts).",
     "562.0", "puntos Heredia (brecha género 40 pts)", "Subregiones y sexo EF EPI 2026", "2026", "Costa Rica (Heredia, San José y nacional)", "Adultos evaluados en línea (EF SET)",
     "supports_H-CR2", "verified_primary", "EF EPI 2026 + Informe Técnico CIOdD-UCR", "0.95",
     "Confirma enclave bilingüe en polos de zonas francas vs erosión nacional y femenina."),
    ("EV-075", "CORPUS-WEF-FOJ-2327", "ALC_y_economias.csv", "Disrupción proyectada de habilidades en América Latina (2023–2027)", "ALC_y_economias.csv; bitacora_armonizacion.md",
     "employer_survey", "structured_db_verified", "O2; O3; O5", "H-CR3", "T01; T03; T04; T14",
     "En la serie homogénea WEF Future of Jobs (empresas con sede en ALC), la disrupción esperada de habilidades a 5 años subió de 42 % (2025) a 45 % (2027), superando el promedio global de 40 % (44 % en 2023 → 39 % en 2025 → 40 % en 2027). Países ALC 2027: Perú 49 %, Argentina 46 %, Colombia 45 %, México 42 %, Brasil 40 %.",
     "45.0", "% habilidades disruptadas (5 años)", "Grandes empleadores encuestados con sede en ALC", "2025-2032", "América Latina y el Caribe (CR ausente)", "Grandes empresas formales encuestadas",
     "supports_H-CR3", "verified_primary", "WEF Future of Jobs 2023–2027 + protocolo alertas CIOdD-UCR", "0.96",
     "Alertas A-07/B-01/B-02: CR ausente; no comparar con ALC 2023; muestra de conveniencia sin IC."),
    ("EV-076", "CORPUS-WEF-FOJ-2327", "habilidades_2027_global_ALC.csv", "Demanda explosiva y escasez de habilidades de IA y multilingüismo en ALC", "habilidades_2027_global_ALC.csv",
     "employer_survey", "structured_db_verified", "O2; O3; O5", "H-CR3", "T03; T04; T11; T14",
     "En WEF 2027 (ALC), Aplicación de IA/automatización/datos es la habilidad núcleo #1 (57,1 %), crece +83 pp netos (vs +75 global) y es la #1 más difícil de contratar (44 % vs 33 % global); Alfabetización en IA crece +83 pp (38 % difícil); Multilingüismo alcanza 21 % de dificultad de contratación en ALC (casi 2× el 11 % global); Programación modera a +12 pp global / +23 pp ALC.",
     "83.0", "pp crecimiento neto (44 % difícil contratar)", "Grandes empleadores encuestados en ALC (WEF 2027)", "2027-2032", "América Latina y el Caribe (CR ausente)", "Grandes empresas formales encuestadas",
     "supports_H-CR3", "verified_primary", "WEF Future of Jobs 2027 + armonización CIOdD-UCR", "0.96",
     "Doble escasez regional (IA + idiomas) coincide con debilidades críticas de Costa Rica."),
    ("EV-077", "CORPUS-WEF-FOJ-2327", "Perfil ALC WEF 2027", "Necesidad de reconversión laboral y contracción de roles administrativos en ALC", "ALC_y_economias.csv; empleos_global.csv",
     "employer_survey", "structured_db_verified", "O2; O3; O5", "H-CR3", "T01; T02; T03; T14",
     "De cada 100 trabajadores en ALC hacia 2032, los empleadores encuestados proyectan que 65 requerirán capacitación (32 actualización en puesto actual, 20 reconversión/reubicación y 13 difícilmente la recibirán). Crecen Especialistas en IA/ML (+44 %) y Analistas de datos (+19 %); caen Asistentes administrativos (−18 %), Auxiliares contables/nómina (−18 %) y Servicio al cliente (−17 %).",
     "65.0", "de cada 100 trabajadores", "Fuerza laboral de grandes empresas encuestadas en ALC", "2027-2032", "América Latina y el Caribe (CR ausente)", "Grandes empresas formales encuestadas",
     "supports_H-CR3", "verified_primary", "WEF Future of Jobs 2027 + armonización CIOdD-UCR", "0.95",
     "Expectativas empresariales ≠ resultados observados; alerta E-1 prohíbe comparar millones brutos entre ediciones."),
    ("EV-078", "CORPUS-AILA-CR-2026", "AILA Expertos + Partes Interesadas", "Infraestructura de cómputo HPC/GPU y barreras PyME en Costa Rica", "extraccion_aila_cr_2026.csv (1.2.2, 1.2.3, 1.1.8)",
     "expert_survey", "microdata_primary_verified", "O3; O5", "H-CR1", "T04; T12; T13; T14",
     "En PNUD AILA Costa Rica (marzo 2026), 63,6 % de expertos (21/33; IC Wilson [46,6; 77,8]) evalúa el cómputo nacional HPC para IA como pobre o muy pobre y 51,5 % reporta ausencia de GPU/TPU; 66,7 % de partes interesadas (30/45) identifica la falta de habilidades como barrera #1 para pequeñas empresas (seguida de infraestructura TIC 60,0 %) y 68,9 % califica como difícil/muy difícil registrar una empresa.",
     "63.6", "% expertos (HPC pobre/muy pobre)", "n=33 expertos y n=45 partes interesadas (muestra intencional)", "2026-03", "Costa Rica", "Informantes clave ecosistema IA Costa Rica",
     "supports_H-CR1", "verified_primary", "Microdatos PNUD AILA Costa Rica (marzo 2026)", "0.95",
     "Muestra intencional no probabilística; IC Wilson de referencia sobre panel consultado."),
    ("EV-079", "CORPUS-AILA-CR-2026", "AILA Sección 2 (Gobierno)", "Déficit estatal de talento técnico, guías e interoperabilidad de IA en Costa Rica", "extraccion_aila_cr_2026.csv (2.2.2–2.4.6)",
     "expert_survey", "microdata_primary_verified", "O3; O5", "H-CR1; H-CR2", "T05; T07; T13; T14",
     "En AILA Costa Rica (2026), 78,6 % de expertos (22/28; IC Wilson [60,5; 89,8]) califica al Estado como poco o nada efectivo para atraer y retener talento IA; entre funcionarios (n=31), 67,7 % reporta capacitación mínima/nula, 64,5 % sin guías de uso, 67,7 % intercambio fragmentado de datos y 54,8 % sin uso interno implementado.",
     "78.6", "% expertos (baja retención estatal)", "n=28 expertos y n=31 funcionarios públicos", "2026-03", "Costa Rica", "Informantes clave sector público Costa Rica",
     "supports_H-CR1", "verified_primary", "Microdatos PNUD AILA Costa Rica (marzo 2026)", "0.95",
     "Confirma evidencia de CEPAL-ILPES sobre debilidad operativa estatal."),
    ("EV-080", "CORPUS-AILA-CR-2026", "AILA Sección 3 (Regulación y Ética)", "Vacío regulatorio, ético y de evaluaciones de impacto de IA en Costa Rica", "extraccion_aila_cr_2026.csv (3.1.2–3.3.8)",
     "expert_survey", "microdata_primary_verified", "O3; O5", "H-CR3", "T06; T07; T08; T14",
     "El 79,3 % de expertos (23/29; IC Wilson [61,6; 90,2]) reporta ausencia de marco formal de rendición de cuentas ética; 72,4 % (21/29) indica ausencia de agencia reguladora operativa, de mecanismos de impugnación y de evaluaciones de impacto obligatorias; 65,5 % evalúa la ley de privacidad como pobre/muy pobre ante IA. Los 3 factores clave de confianza son privacidad (73,3 %), seguridad (71,1 %) y transparencia (71,1 %).",
     "79.3", "% expertos (sin marco ético formal)", "n=29 expertos y n=45 partes interesadas", "2026-03", "Costa Rica", "Informantes clave Costa Rica",
     "supports_H-CR3", "verified_primary", "Microdatos PNUD AILA Costa Rica (marzo 2026)", "0.95",
     "Evidencia primaria del vacío de gobernanza frente a modelos de frontera."),
    ("EV-081", "CORPUS-GII-2026", "GII 2011–2026 Tabla 1 / Nota v2.1", "Trayectoria longitudinal de Costa Rica en el Índice Mundial de Innovación (OMPI)", "extraccion_gii_2011_2026_cr.csv",
     "composite_index", "audited_visual_33_33", "O3; O5", "H-CR1", "T02; T07; T13; T14",
     "Costa Rica se ubicó en el puesto 70 de 139 en el GII 2026 (percentil 50,0; IC de rango JRC [63, 75]; #1/6 CA en 15/16 ediciones, #5/20 ALC), tras haber estado en 39/142 (percentil 73,0) en 2013 y 56/132 en 2021. Su puntaje frente a EE. UU. cayó de 60–69 % (2011–2017) a 44–48 % (2022–2026) y la brecha frente a la mediana UE-27 pasó de −10,7 a −16,9 puntos.",
     "70.0", "puesto de 139 economías", "139 economías en GII 2026 (N=125–143 en 2011–2026)", "2011-2026", "Costa Rica", "Economía nacional",
     "supports_H-CR1", "verified_primary", "OMPI GII 2011–2026 + Auditoría CIOdD-UCR v2.1 (33/33 cotejo visual)", "0.98",
     "COMPARABILIDAD = limitada entre Período I y II por quiebre 2022; oscilaciones 2022–2026 dentro de IC JRC."),
    ("EV-082", "CORPUS-GII-2026", "GII 2026 Perfil CR p. 169", "Quiebre en Productos de Innovación y deterioro del pilar Capital Humano (#95)", "extraccion_gii_2026_pilares_perfil_cr.csv",
     "composite_index", "audited_visual_33_33", "O3; O5", "H-CR1; H-CR2", "T02; T04; T09; T14",
     "El quiebre de 2022 en el GII se concentró en Productos (49.º→71.º; 76.º/139 en 2026) mientras Insumos quedó en 62.º/139. El pilar Capital humano e investigación cayó de #61 (2021) a #95/139 (2026), con debilidades críticas en graduados STEM (17,1 %, #99), vínculo universidad-industria (#96), financiamiento startups (#79), capital de riesgo tardío (0 %, #88) y formación bruta de capital (#124).",
     "95.0", "puesto Capital Humano (de 139)", "139 economías (GII 2026)", "2020-2026", "Costa Rica", "Ecosistema nacional de innovación",
     "supports_H-CR1", "verified_primary", "OMPI GII 2026 perfil p. 169 + Nota v2.1 CIOdD-UCR", "0.98",
     "Sin datos por pilar en 2018–2019."),
    ("EV-083", "CORPUS-GII-2026", "GII 2026 Perfil CR p. 169", "Fortalezas de enclave global: #1 mundial en IED high-tech/I+D y #14 en servicios TIC", "extraccion_gii_2026_pilares_perfil_cr.csv",
     "composite_index", "audited_visual_33_33", "O3; O5", "H-CR2", "T02; T04; T12; T14",
     "En GII 2026 Costa Rica exhibe 12 fortalezas concentradas en el enclave exportador y sostenibilidad: #1 mundial en IED greenfield de I+D y alta tecnología (8,9), #7 pagos de propiedad intelectual, #9 absorción de conocimiento y eficiencia energética, #13 energía baja en carbono (39,2 %), #14 exportaciones de servicios TIC (7,1 %) y #40 en Sofisticación empresarial, coexistiendo con 46 debilidades frente al grupo de ingreso alto.",
     "1.0", "puesto mundial IED high-tech (de 139)", "139 economías (GII 2026)", "2026", "Costa Rica", "Sector exportador y energía",
     "supports_H-CR2", "verified_primary", "OMPI GII 2026 perfil p. 169 + Auditoría v2.1 CIOdD-UCR", "0.98",
     "Confirma estructura dual: enclave competitivo desacoplado de la capacidad local de innovación.")
]

for row in NEW_EVIDENCE:
    ev_id, doc_id, plabel, sec, tabfig, etype, emeth, oids, hids, vcids, content, val, unit, denom, per, geo, pop, stance, vstat, vsrc, conf, notes = row
    ev_rows.append({
        "schema_version": "0.3.0",
        "evidence_id": ev_id,
        "document_id": doc_id,
        "pdf_page_index": "",
        "printed_page_label": plabel,
        "section": sec,
        "table_or_figure": tabfig,
        "evidence_type": etype,
        "extraction_method": emeth,
        "objective_ids": oids,
        "hypothesis_ids": hids,
        "variable_category_ids": vcids,
        "content": content,
        "value": val,
        "unit": unit,
        "denominator": denom,
        "period": per,
        "geography": geo,
        "population": pop,
        "stance": stance,
        "verification_status": vstat,
        "verification_sources": vsrc,
        "confidence": conf,
        "absence_question": "",
        "absence_pages_reviewed": "",
        "absence_sections_reviewed": "",
        "absence_search_terms": "",
        "absence_methods": "",
        "absence_coverage_complete": "",
        "absence_extraction_quality": "",
        "absence_limitations": "",
        "notes": notes
    })

with open(ev_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=ev_fields)
    w.writeheader()
    w.writerows(ev_rows)

# ==============================================================================
# 6. UPDATE 04_analysis/datos_encuestas_e_indicadores_ia.csv (IND-052..IND-065)
# ==============================================================================
ind_path = os.path.join(BASE, "04_analysis/datos_encuestas_e_indicadores_ia.csv")
with open(ind_path, encoding="utf-8-sig") as f:
    ir = csv.DictReader(f)
    ind_fields = ir.fieldnames
    ind_rows = [r for r in ir if int(r["indicator_id"].split("-")[1]) <= 51]

NEW_INDS = [
    ("IND-052", "CORPUS-PISA-2025", "OCDE PISA 2025 (Auditado CIOdD)", "CAP-02", "T09", "Competencias base cohorte 2030",
     "Desempeño en Matemática PISA 2025 (Costa Rica vs OCDE-35)", "387.1", "387,1 (IC 95 %: [382,7; 391,5]; EE=2,3) vs OCDE-35 465,5 (−78,4 pts); 69,5 % bajo Nivel 2",
     "puntos PISA", "Estudiantes 15 años", "6,881 (202 centros)", "2025", "Costa Rica", "Estudiantes de 15 años", "observado_encuesta", "", "PISA 2025 Vol. I", "Competencias fundamentales", "PISA02_medias.csv",
     "45/45 medias cotejadas PASS con BRR-Fay 80 réplicas y 10 valores plausibles."),
    ("IND-053", "CORPUS-PISA-2025", "OCDE PISA 2025 (Vol. I LDW)", "CAP-01", "T09", "Pensamiento computacional adolescente",
     "Resolución computacional de problemas — Aprendizaje en el Mundo Digital (PISA 2025)", "452.0", "Costa Rica 452 vs OCDE 500 (−48 pts)",
     "puntos PISA", "Referencia OCDE = 500", "6,881", "2025", "Costa Rica", "Estudiantes de 15 años", "observado_encuesta", "", "PISA 2025 Vol. I", "Learning in the Digital World", "Vol. I LDW",
     "Módulo innovador de primera aplicación en PISA 2025."),
    ("IND-054", "CORPUS-PISA-2025", "OCDE PISA 2025 (Tabla I.B1.4.53)", "CAP-01", "T11", "Uso adolescente de IA generativa",
     "Estudiantes de 15 años que usan IA generativa semanal o diariamente para aprender", "50.06", "Costa Rica 50,06 % vs OCDE 45,52 % (suma descriptiva sin EE de covarianza)",
     "%", "Estudiantes 15 años", "6,881", "2025", "Costa Rica", "Estudiantes de 15 años", "observado_encuesta", "", "Tabla I.B1.4.53", "IA generativa en aprendizaje", "Tabla I.B1.4.53",
     "No inferir significancia estadística entre CR y OCDE por ausencia de covarianza publicada."),
    ("IND-055", "CORPUS-PISA-2025", "OCDE PISA 2025 (PISA01/07)", "CAP-05", "T07", "Cobertura escolar y vacíos ESCS",
     "Cobertura poblacional PISA (Coverage Index 3) y avance en Ciencias 2022–2025", "73.0", "CI3 = 73,0 % (27,0 % fuera del universo PISA); Ciencias +13,0 pts (p Holm=0,017); ESCS faltante post-2018",
     "% población 15 años", "74,394 jóvenes de 15 años", "6,881", "2025", "Costa Rica", "Población de 15 años", "observado_encuesta", "", "PISA01/07", "Cobertura y equidad", "PISA01_cobertura.csv",
     "Costa Rica tampoco aplicó el módulo opcional de inglés FLA en PISA 2025."),
    ("IND-056", "CORPUS-EAG-2026", "OCDE Education at a Glance 2026", "CAP-02", "T09", "Escolaridad de jóvenes adultos",
     "Jóvenes adultos (25–34 años) sin secundaria superior y adultos (25–64) con terciaria", "35.0", "CR 35 % sin sec. sup. (vs 12 % OCDE); 28 % terciaria 25–64 (vs 43 % OCDE); 2 % vocacional terminal",
     "%", "Población 25–34 años", "Encuesta oficial hogares armonizada", "2025", "Costa Rica", "Población 25–34 y 25–64 años", "observado_encuesta", "", "Tablas A1.1–A1.3", "Escolaridad", "QA_piloto_CR_EAG2026.csv",
     "Verificado Grado A (PC1/PC2 PASS); 2 % vocacional admite hipótesis rivales CINE."),
    ("IND-057", "CORPUS-EAG-2026", "OCDE Education at a Glance 2026", "CAP-02", "T03", "Transición juvenil y NEET",
     "Jóvenes de 18 a 24 años NEET y desempleo juvenil terciario (25–34)", "20.0", "CR 20 % NEET (vs 13 % OCDE; 11 % desempleados + 8 % inactivos); desempleo terciario 8 % vs 5 % OCDE",
     "%", "Población 18–24 años", "Encuesta oficial armonizada", "2025", "Costa Rica", "Jóvenes 18–24 y 25–34 años", "observado_encuesta", "", "Tablas A2.1 y A3.3", "Transición educación-trabajo", "QA_piloto_CR_EAG2026.csv",
     "Excluye anomalía impresa Grado D en Tabla A2.2 mujeres 2025."),
    ("IND-058", "CORPUS-EAG-2026", "OCDE Education at a Glance 2026", "CAP-02", "T05", "Financiamiento educativo público",
     "Gasto público en educación (% del PIB y USD PPA por estudiante)", "4.7", "Cayó de 6,4 % (2015) a 4,7 % PIB (2023); USD 7.028 vs 13.601 PPA en OCDE (solo gasto público)",
     "% PIB / USD PPA", "PIB y estudiantes ETC", "Contabilidad pública OCDE", "2015-2023", "Costa Rica", "Sistema educativo primaria–terciaria", "registro_administrativo", "", "Tablas C1.1/C1.4", "Financiamiento", "Country Note CR 2026",
     "Gasto total es 'm' para CR; comparar estrictamente columnas de gasto público."),
    ("IND-059", "CORPUS-EAG-2026", "OCDE Education at a Glance 2026", "CAP-06", "T01", "Ventana demográfica educativa",
     "Variación proyectada de población de 5 a 14 años (2024–2033) y juventud docente", "-28.0", "CR −28 % en 5–14 años (vs −8 % OCDE); solo 9 % docentes secundaria ≥55 años (vs 25 % OCDE)",
     "% cambio proyectado", "Cohorte 5–14 años", "Proyección demográfica OCDE", "2024-2033", "Costa Rica", "Población infantil y docentes", "proyeccion_demografica", "", "Tabla 7", "Demografía y docentes", "Country Note CR 2026",
     "Abre espacio fiscal para reinvertir por estudiante en STEM, inglés e IA."),
    ("IND-060", "CORPUS-EF-EPI-2026", "EF EPI 2011–2026 (CIOdD-UCR)", "CAP-02", "T03", "Competitividad bilingüe nacional",
     "Puntaje EF EPI de Costa Rica en escala homogénea 1–800 (2020–2026)", "488.0", "488 (banda Baja) tras caer −46 pts desde 534 (2024); #14/20 ALC, #5/6 CA, #24/28 OCDE (−68,5 pts vs OCDE balanceado)",
     "puntos (1-800)", "Panel fijo 94 países (#35→#58)", "Muestra en línea EF SET", "2020-2026", "Costa Rica", "Adultos evaluados en línea", "observado_evaluacion", "", "EF EPI 2026", "Dominio del inglés", "extraccion_ef_epi_2020_2026_cr_alc_ocde.csv",
     "Prueba autoseleccionada sin IC; nunca mezclar escala 0–100 (2011–2019) con 1–800."),
    ("IND-061", "CORPUS-EF-EPI-2026", "EF EPI 2026 (Cuatro habilidades)", "CAP-02", "T03", "Brechas por habilidad, territorio y género en inglés",
     "Comprensión auditiva (Listening), Heredia/San José y brecha de género en inglés", "466.0", "Listening 466 (−30 pts; −76,1 vs OCDE) vs Reading 522 / Speaking 483; Heredia 562, San José 542; brecha género 40 pts (3.ª mundial)",
     "puntos (1-800)", "Evaluados EF SET 2026", "Muestra en línea EF SET", "2026", "Costa Rica", "Adultos por habilidad, región y sexo", "observado_evaluacion", "", "EF EPI 2026", "Cuatro habilidades y subregiones", "fact_habilidades_anio.csv",
     "Dato anual de 4 habilidades sin suavizamiento AR(2)."),
    ("IND-062", "CORPUS-WEF-FOJ-2327", "WEF Future of Jobs 2023–2027 (ALC)", "CAP-02", "T03", "Disrupción de habilidades ALC",
     "Disrupción esperada de habilidades laborales a 5 años en América Latina", "45.0", "ALC 45 % en 2027 (subió desde 42 % en 2025) vs 40 % global; PER 49 %, ARG 46 %, COL 45 %, MEX 42 %, BRA 40 %",
     "%", "Grandes empleadores sede ALC", "Muestra global WEF (CR ausente)", "2027-2032", "América Latina y el Caribe", "Grandes empresas formales", "expectativa_empresarial", "", "WEF 2027", "Disrupción de habilidades", "ALC_y_economias.csv",
     "CR ausente en todas las ediciones; no comparar ALC 2023 (operan) con ALC 2025/2027 (sede)."),
    ("IND-063", "CORPUS-WEF-FOJ-2327", "WEF Future of Jobs 2027 (ALC)", "CAP-01", "T11", "Demanda y escasez de habilidades IA",
     "Crecimiento neto y dificultad de contratación en Aplicación y Alfabetización en IA (ALC)", "83.0", "Aplicación IA: +83 pp netos y 44 % difícil contratar (#1 ALC vs 33 % global); Alfabetización IA: +83 pp y 38 % difícil",
     "pp netos / % difícil contratar", "Empleadores encuestados ALC", "Muestra conveniencia WEF", "2027-2032", "América Latina y el Caribe", "Grandes empresas formales", "expectativa_empresarial", "", "WEF 2027", "Habilidades en alza", "extraccion_wef_2023_2027_alc_habilidades.csv",
     "Programación modera a +12 pp global / +23 pp ALC mientras IA lidera."),
    ("IND-064", "CORPUS-WEF-FOJ-2327", "WEF Future of Jobs 2027 (ALC)", "CAP-02", "T03", "Escasez de multilingüismo ALC",
     "Dificultad de contratación en Multilingüismo en América Latina vs Global", "21.0", "ALC 21 % difícil de contratar (casi el doble del 11 % global)",
     "% empleadores", "Empleadores encuestados ALC", "Muestra conveniencia WEF", "2027-2032", "América Latina y el Caribe", "Grandes empresas formales", "expectativa_empresarial", "", "WEF 2027", "Escasez de talento", "extraccion_wef_2023_2027_alc_habilidades.csv",
     "Converge directamente con la alerta de caída de Costa Rica en EF EPI 2026."),
    ("IND-065", "CORPUS-WEF-FOJ-2327", "WEF Future of Jobs 2027 (ALC)", "CAP-02", "T03", "Reconversión laboral ALC",
     "Trabajadores que requerirán capacitación y roles en contracción en ALC hacia 2032", "65.0", "65/100 requieren capacitación (32 upskilling, 20 reskilling, 13 sin acceso); Roles: IA/ML +44 % vs Administrativos −18 %, Contables −18 %, Servicio al cliente −17 %",
     "de cada 100 trabajadores", "Fuerza laboral empresas ALC", "Muestra conveniencia WEF", "2027-2032", "América Latina y el Caribe", "Grandes empresas formales", "expectativa_empresarial", "", "WEF 2027", "Reconversión y roles", "ALC_y_economias.csv",
     "Expectativas de grandes empleadores; excluye PyMEs e informalidad."),
    ("IND-066", "CORPUS-AILA-CR-2026", "PNUD AILA Costa Rica (2026)", "CAP-01", "T12", "Infraestructura cómputo HPC/GPU",
     "Evaluación de capacidad nacional de cómputo HPC y aceleradores GPU/TPU en Costa Rica", "63.6", "63,6 % expertos (21/33; IC Wilson [46,6; 77,8]) califica HPC pobre/muy pobre; 51,5 % sin GPU/TPU; 57,8 % partes interesadas reporta HPC inaccesible",
     "% informantes clave", "33 expertos / 45 partes interesadas", "n=36 expertos + n=45 stakeholders", "2026-03", "Costa Rica", "Informantes clave IA Costa Rica", "observado_encuesta", "", "AILA 1.2.2–1.2.4", "AI Ecosystem", "extraccion_aila_cr_2026.csv",
     "Muestra intencional no probabilística (IC Wilson de referencia)."),
    ("IND-067", "CORPUS-AILA-CR-2026", "PNUD AILA Costa Rica (2026)", "CAP-05", "T05", "Capacidad estatal IA y retención",
     "Efectividad estatal para retener talento IA y preparación del funcionariado público", "78.6", "78,6 % expertos (22/28; IC [60,5; 89,8]) baja retención estatal; 67,7 % funcionarios capacitación mínima/nula; 64,5 % sin guías; 67,7 % datos fragmentados",
     "% informantes clave", "28 expertos / 31 funcionarios", "n=36 expertos + n=45 stakeholders", "2026-03", "Costa Rica", "Sector público y expertos CR", "observado_encuesta", "", "AILA 2.2.2–2.4.6", "AI for Government", "extraccion_aila_cr_2026.csv",
     "Triangula directamente con el rezago público de CEPAL-ILPES."),
    ("IND-068", "CORPUS-AILA-CR-2026", "PNUD AILA Costa Rica (2026)", "CAP-05", "T06", "Vacío regulatorio, ético y confianza",
     "Ausencia de marco ético formal, agencia reguladora y evaluaciones de impacto de IA", "79.3", "79,3 % sin rendición de cuentas ética (23/29); 72,4 % sin agencia ni evaluaciones de impacto; barrera #1 PyME: falta de habilidades (66,7 %); confianza: privacidad (73,3 %), seguridad (71,1 %), transparencia (71,1 %)",
     "% informantes clave", "29 expertos / 45 stakeholders", "n=36 expertos + n=45 stakeholders", "2026-03", "Costa Rica", "Informantes clave Costa Rica", "observado_encuesta", "", "AILA 3.1.2–3.3.8", "Regulations and Ethics", "extraccion_aila_cr_2026.csv",
     "Evidencia primaria local de brecha de gobernanza e institucionalidad."),
    ("IND-069", "CORPUS-GII-2026", "OMPI GII 2011–2026 (Auditoría v2.1)", "CAP-02", "T02", "Posición y trayectoria de innovación",
     "Posición de Costa Rica en el Índice Mundial de Innovación (OMPI GII 2026)", "70.0", "Puesto 70/139 (percentil 50,0; IC JRC [63, 75]; #1/6 CA, #5/20 ALC); cayó de 60–69 % a 44–48 % del puntaje EE. UU. y brecha vs UE-27 pasó de −10,7 a −16,9 pts",
     "puesto de 139", "139 economías en 2026", "16 ediciones (125–143 economías)", "2011-2026", "Costa Rica", "Economía nacional", "indice_compuesto", "", "GII 2026 p. 169", "Rankings 2011–2026", "extraccion_gii_2011_2026_cr.csv",
     "COMPARABILIDAD = limitada Período I vs II por quiebre 2022; medianas sin CR; UE-27 constante."),
    ("IND-070", "CORPUS-GII-2026", "OMPI GII 2026 (Perfil p. 169)", "CAP-06", "T09", "Deterioro de Capital Humano e Investigación",
     "Pilar Capital humano e investigación y debilidades locales de innovación (GII 2026)", "95.0", "Capital humano #95/139 (desde #61 en 2021); Productos #76 vs Insumos #62; graduados STEM 17,1 % (#99), vínculo U-industria (#96), financiamiento startups (#79), VC tardío (#88)",
     "puesto de 139", "139 economías en 2026", "107 indicadores perfil CR", "2020-2026", "Costa Rica", "Ecosistema de innovación", "indice_compuesto", "", "GII 2026 p. 169", "Pilares y debilidades", "extraccion_gii_2026_pilares_perfil_cr.csv",
     "33/33 cifras validadas visualmente; sin pilares en 2018–2019."),
    ("IND-071", "CORPUS-GII-2026", "OMPI GII 2026 (Perfil p. 169)", "CAP-04", "T04", "Enclave exportador IED y servicios TIC",
     "Fortalezas globales de enclave: IED high-tech/I+D greenfield (#1) y servicios TIC (#14)", "1.0", "#1 mundial IED greenfield I+D/high-tech (8,9), #7 pagos PI, #9 absorción conocimiento y eficiencia energética, #13 energía limpia (39,2 %), #14 servicios TIC (7,1 %) y #40 Sofisticación empresarial",
     "puesto mundial de 139", "139 economías en 2026", "Perfil oficial CR GII 2026", "2026", "Costa Rica", "Sector exportador y energía", "indice_compuesto", "", "GII 2026 p. 169", "Fortalezas GII 2026", "extraccion_gii_2026_pilares_perfil_cr.csv",
     "Confirma dualidad extrema entre enclave multinacional y ecosistema local.")
]

for row in NEW_INDS:
    ind_rows.append(dict(zip(ind_fields, row)))

with open(ind_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=ind_fields)
    w.writeheader()
    w.writerows(ind_rows)

# Sync datos_encuestas_e_indicadores_ia.json with CSV (single source of truth)
ind_json_path = os.path.join(BASE, "04_analysis", "datos_encuestas_e_indicadores_ia.json")
ind_json_payload = {
    "schema_version": "1.2.0",
    "dataset_id": "DS-IA-CORPUS-2026-2027",
    "record_count": len(ind_rows),
    "framework": "Marco de Capacidades y Funcionalidades de IA (CAP-01 a CAP-07) + Microdatos OCDE GES-AI (n=71,652) + 6 Acervos Estructurados",
    "records": ind_rows,
}
with open(ind_json_path, "w", encoding="utf-8") as f:
    json.dump(ind_json_payload, f, ensure_ascii=False, indent=2)

# ==============================================================================
# 7. SYNC SQLITE TABLES (documents, theme_scores, survey_indicators) if DB exists
# ==============================================================================
if os.path.isfile(DB_PATH):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    existing_tables = {r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'")}

    if "documents" in existing_tables:
        doc_cols = [r[1] for r in cur.execute("PRAGMA table_info(documents)")]
        cur.execute("DELETE FROM documents WHERE document_id IN ('CORPUS-PISA-2025','CORPUS-EAG-2026','CORPUS-EF-EPI-2026','CORPUS-WEF-FOJ-2327','CORPUS-AILA-CR-2026','CORPUS-GII-2026')")
        for r in NEW_CATALOG:
            vals = [r.get(c, "") for c in doc_cols]
            ph = ", ".join("?" for _ in doc_cols)
            cur.execute(f"INSERT INTO documents ({', '.join(doc_cols)}) VALUES ({ph})", vals)

    if "theme_scores" in existing_tables:
        ts_cols = [r[1] for r in cur.execute("PRAGMA table_info(theme_scores)")]
        cur.execute("DELETE FROM theme_scores WHERE document_id IN ('CORPUS-PISA-2025','CORPUS-EAG-2026','CORPUS-EF-EPI-2026','CORPUS-WEF-FOJ-2327','CORPUS-AILA-CR-2026','CORPUS-GII-2026')")
        for r in NEW_TOPIC_ROWS:
            for c in topic_cols:
                tid = c.split("_")[0]
                rec = {"document_id": r["document_id"], "topic_id": tid, "topic_name": t_names.get(tid, c), "score": int(r[c])}
                vals = [rec.get(col, "") for col in ts_cols]
                ph = ", ".join("?" for _ in ts_cols)
                cur.execute(f"INSERT INTO theme_scores ({', '.join(ts_cols)}) VALUES ({ph})", vals)

    if "survey_indicators" in existing_tables:
        si_cols = [r[1] for r in cur.execute("PRAGMA table_info(survey_indicators)")]
        cur.execute("DELETE FROM survey_indicators WHERE CAST(SUBSTR(indicator_id, 5) AS INTEGER) >= 52")
        for r in ind_rows:
            if int(r["indicator_id"].split("-")[1]) >= 52:
                vals = [r.get(col, "") for col in si_cols]
                ph = ", ".join("?" for _ in si_cols)
                cur.execute(f"INSERT INTO survey_indicators ({', '.join(si_cols)}) VALUES ({ph})", vals)

    conn.commit()
    conn.close()

print(f"OK corpus_catalog.csv: {len(cat_rows)} fuentes")
print(f"OK matriz_temas_topicos.csv: {len(m_rows)} filas + matriz_cruces_tematicos.csv recalculada")
print(f"OK temas_separados_granulares.csv: {len(st_rows)} fuentes + tabla_unificacion recalculada")
print(f"OK evidence_matrix.csv: {len(ev_rows)} registros (EV-001..EV-{len(ev_rows):03d})")
print(f"OK datos_encuestas_e_indicadores_ia.csv/.json: {len(ind_rows)} indicadores (IND-001..IND-{len(ind_rows):03d})")
print("OK biblioteca_conocimiento.md y corpus_ia.sqlite sincronizados.")
