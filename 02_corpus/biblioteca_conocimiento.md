# Biblioteca de Conocimiento — Corpus de Informes de Inteligencia Artificial (2025–2027)

> **ID de Corpus:** `CORPUS-IA-REPORTS-2026-2027` · **Versión:** `1.0.0` · **Fecha de indexación:** 2026-12-17
> **Estándar metodológico:** Skill `investigacion-ucr-uned` + `scientific-research-pipeline` (v0.3.0) + `MANUAL_USO_LLM_CORPUS_PDF_V5` (CIOdD-UCR).

## 1. Resumen Ejecutivo del Corpus Indexado

- **Total de documentos indexados:** **22 informes PDF** (100 % nativos digitales, sin documentos escaneados ni vacíos).
- **Volumen textual:** **1,628 páginas físicas** y **670,128 palabras** indexadas página a página en [`02_corpus/processed/pages.jsonl`](processed/pages.jsonl).
- **Calidad técnica promedio de extracción:** **0.929** (rango `0.823`–`0.950`; todos por encima del umbral de uso normal ≥ 0.80 del Manual V5).
- **Idiomas:** 7 documentos en español y 15 en inglés.
- **Fuentes con datos empíricos / encuestas / índices:** 14 documentos (de los cuales 12 aportan series cuantitativas primarias o modeladas extraídas en `04_analysis/`).
- **Fuentes con escenarios o ejercicios prospectivos explícitos:** 5 núcleos principales (`DOC-11`, `DOC-14`, `DOC-21`, `DOC-07`, `DOC-20`) más 4 con horizontes parciales o expectativas a 12–24 meses (`DOC-02`, `DOC-03`, `DOC-04`, `DOC-08`, `DOC-22`).

## 2. Índice Maestro de los 22 Documentos

| ID | Título / Archivo | Institución | Año | Idioma | Págs. | Calidad | Eje Macro | Datos / Encuestas | Escenarios |
|---|---|---|---|---|---:|---:|---|---|---|
| `DOC-01` | **Assessing students in an age of AI: Considerations for reshaping practice and policy in higher education** (`880142bc-en.pdf`) | OECD (Higher Education Policy Team) | 2026 | EN | 14 | 0.950 | Educación y Talento | Sí | No |
| `DOC-02` | **Anthropic Economic Index report: Cadences** (`Anthropic Economic Index report- Cadences.pdf`) | Anthropic | 2026 | EN | 33 | 0.950 | Economía, Productividad y Trabajo | Sí | Parcial |
| `DOC-03` | **Anthropic Economic Index report: Undercurrents** (`Anthropic Economic Index report- Undercurrents.pdf`) | Anthropic | 2026 | EN | 17 | 0.950 | Economía, Productividad y Trabajo | Sí | Parcial |
| `DOC-04` | **Anthropic's Advanced AI Framework** (`Anthropic’s Advanced AI Framework .pdf`) | Anthropic | 2026 | EN | 19 | 0.950 | Gobernanza, Ética y Seguridad de Frontera | No | Parcial |
| `DOC-05` | **Appendix to 'Anthropic Economic Index report: Undercurrents'** (`Appendix to “Anthropic Economic Index report- Undercurrents”.pdf`) | Anthropic | 2026 | EN | 19 | 0.942 | Economía, Productividad y Trabajo | Sí | No |
| `DOC-06` | **Wellbeing and AI use: a study of 2,000 Claude users** (`CLAUDE Wellbeing and AI use  a study of 2000 Claude users.pdf`) | Anthropic | 2026 | EN | 47 | 0.950 | Bienestar, Percepción Ciudadana y Sociedad | Sí | No |
| `DOC-07` | **De la digitalización a la inteligencia artificial: cómo transformar las promesas en productividad** (`De-la-digitalizacion-a-la-inteligencia-artificial-como-transformar-las-promesas-en-productividad.pdf`) | Banco Interamericano de Desarrollo (BID) | 2026 | ES | 422 | 0.918 | Economía, Productividad y Trabajo | Sí | Sí |
| `DOC-08` | **Enterprise AI Strategy, Governance and Transformation: An Executive Blueprint** (`Enterprise AI Strategy, Governance and Transformation.pdf`) | ait3ch360.com (Publicación independiente ejecutiva) | 2026 | EN | 50 | 0.950 | Estrategia Empresarial y Adopción Productiva | No | Parcial |
| `DOC-09` | **Estándares Iberoamericanos sobre el uso de Datos Personales en Sistemas de Inteligencia Artificial** (`Estándares Iberoamericanos sobre el uso de Datos Personales en Sistemas de Inteligencia Artificial.pdf`) | Red Iberoamericana de Protección de Datos (RIPD) | 2026 | ES | 27 | 0.904 | Gobernanza, Ética y Seguridad de Frontera | No | No |
| `DOC-10` | **Adopción de la inteligencia artificial en empresas de América Latina: Análisis comparativo regional e internacional** (`file_626F5AEF-1201-448C-88FE-FCCFB040EBE7.pdf`) | Comisión Económica para América Latina y el Caribe (CEPAL) / BMZ-GIZ / Alianza Digital UE-ALC | 2026 | ES | 75 | 0.942 | Estrategia Empresarial y Adopción Productiva | Sí | No |
| `DOC-11` | **FUTURES OF AI: Scenarios Report** (`FUTURES OF AI Scenarios Report.pdf`) | FuturesofAI.org / Multiverse Design (apoyo Robert Wood Johnson Foundation - CAF America) | 2026 | EN | 41 | 0.823 | Escenarios y Prospectiva de IA | Parcial | Sí |
| `DOC-12` | **Guía para la adopción ética de la inteligencia artificial en las Administraciones públicas** (`Guía para la adopción ética de la inteligencia artificial en la  Administraciones públicas.pdf`) | Administración General del Estado de España (Ministerio para la Transformación Digital y de la Función Pública / AESIA) | 2026 | ES | 50 | 0.925 | Gobernanza, Ética y Seguridad de Frontera | No | No |
| `DOC-13` | **Inference Water and Energy Use** (`inference-energy-and-water-use.pdf`) | OpenAI | 2026 | EN | 18 | 0.950 | Infraestructura, Energía y Sostenibilidad | Sí | No |
| `DOC-14` | **Inteligencia artificial y prospectiva en la gestión pública de América Latina y el Caribe** (`Inteligencia artificial y prospectiva en la  gestión pública de  América Latina  y el Caribe.pdf`) | Comisión Económica para América Latina y el Caribe (CEPAL) — ILPES | 2026 | ES | 97 | 0.880 | Escenarios y Prospectiva de IA | Sí | Sí |
| `DOC-15` | **OECD Statistics and Data Quality Assurance Framework** (`Marco de Aseguramiento de la Calidad de las Estadísticas y los Datos.pdf`) | OECD | 2026 | EN | 53 | 0.929 | Datos, Medición y Calidad Estadística | No | No |
| `DOC-16` | **Seis pilares para la transformación digital de la educación: Un marco común** (`Seis pilares para la transformación digital de la educación.pdf`) | UNESCO (con UNICEF, Microsoft, UIT, GPE, Ericsson, Google y ProFuturo — DTC) | 2025 | ES | 28 | 0.934 | Educación y Talento | No | No |
| `DOC-17` | **The OECD.AI Index: Technical paper** (`The OECD.AI Index Technical paper.pdf`) | OECD (Working Party on AI Governance — AIGO / AIEDT) | 2026 | EN | 56 | 0.945 | Datos, Medición y Calidad Estadística | Sí | No |
| `DOC-18` | **Una mirada sobre la educación superior en América Latina y el Caribe** (`Una mirada sobre la educación superior en América Latina y el Caribe.pdf`) | UNESCO IESALC (Observatorio de Políticas de Educación Superior — HEPO) | 2026 | ES | 53 | 0.944 | Educación y Talento | Sí | No |
| `DOC-19` | **Recommendation on Education for Peace, Human Rights and Sustainable Development: A guide for youth by youth** (`Unesco recomendaciones educacion.pdf`) | UNESCO (SDG 4 Youth & Student Network) | 2026 | EN | 65 | 0.918 | Bienestar, Percepción Ciudadana y Sociedad | Parcial | No |
| `DOC-20` | **World Development Report 2026: The Promise of Artificial Intelligence (Overview)** (`WDR2026 Promesa de la IA.pdf`) | World Bank Group | 2026 | EN | 69 | 0.877 | Economía, Productividad y Trabajo | Sí | Sí |
| `DOC-21` | **Future of Jobs Report 2027** (`WEF_Future_of_Jobs_Report_2027.pdf`) | World Economic Forum (WEF) | 2026 | EN | 345 | 0.947 | Escenarios y Prospectiva de IA | Sí | Sí |
| `DOC-22` | **What half a million people want from AI** (`What half a million people want from AI.pdf`) | The Anthropic Institute | 2026 | EN | 30 | 0.950 | Bienestar, Percepción Ciudadana y Sociedad | Sí | Parcial |

## 3. Distribución por Eje Macro-Temático

| Eje Macro-Temático | Cantidad | Documentos |
|---|---:|---|
| **Economía, Productividad y Trabajo** | 5 | `DOC-02`, `DOC-03`, `DOC-05`, `DOC-07`, `DOC-20` |
| **Educación y Talento** | 3 | `DOC-01`, `DOC-16`, `DOC-18` |
| **Gobernanza, Ética y Seguridad de Frontera** | 3 | `DOC-04`, `DOC-09`, `DOC-12` |
| **Bienestar, Percepción Ciudadana y Sociedad** | 3 | `DOC-06`, `DOC-19`, `DOC-22` |
| **Escenarios y Prospectiva de IA** | 3 | `DOC-11`, `DOC-14`, `DOC-21` |
| **Estrategia Empresarial y Adopción Productiva** | 2 | `DOC-08`, `DOC-10` |
| **Datos, Medición y Calidad Estadística** | 2 | `DOC-15`, `DOC-17` |
| **Infraestructura, Energía y Sostenibilidad** | 1 | `DOC-13` |

## 4. Fichas Técnicas Detalladas por Informe

### DOC-01 · Assessing students in an age of AI: Considerations for reshaping practice and policy in higher education

- **Archivo fuente:** `880142bc-en.pdf` · **SHA-256:** `23fd9e49e4e7e3a7…`
- **Institución / Autoría:** OECD (Higher Education Policy Team) — OECD (2026-12-14)
- **Tipo documental y autoridad:** Policy Brief (`international_org`) · **Idioma:** EN
- **Perfil técnico:** 14 págs. | 7,371 palabras | Tipo: `digital` | Calidad extracción: `0.950`
- **Eje macro:** Educación y Talento
- **Alcance geográfico:** Países OCDE / Global (ejemplos Francia, Australia, Reino Unido, Noruega, Suecia)
- **Alcance temporal / horizonte:** 2024-2026 (prospectiva de reforma evaluativa)
- **Base empírica / encuestas:** Sí (síntesis de encuestas de integridad académica)
- **Componente de escenarios / prospectiva:** No
- **Foco en capacidades y funcionalidades de IA:** Evaluación auténtica y dialógica, detección de IA, agentes IA en cursos en línea, alfabetización en IA
- **Síntesis de contenido:** Analiza cómo la IA generativa y agéntica desafía la validez, confiabilidad y credibilidad de la evaluación en educación superior; sintetiza encuestas de uso no permitido de IA (Francia 47%, Australia 40%, Reino Unido 32%) y propone rediseño programático de evaluaciones con 4 consideraciones de política institucional y sistémica.
- **Estructura y secciones clave:** Key messages (p.1); Desafíos a los supuestos de evaluación y Box 1 prevalencia de uso no permitido (pp.2-4); Límites de detectores y proctoring (pp.4-5); Rediseño de práctica docente (pp.5-7); 4 consideraciones de política sistémica e institucional (pp.8-9); Referencias (pp.10-13).
- **Referencia APA 7:** OECD. (2026, December 14). Assessing students in an age of AI: Considerations for reshaping practice and policy in higher education [Policy brief]. OECD Publishing.

### DOC-02 · Anthropic Economic Index report: Cadences

- **Archivo fuente:** `Anthropic Economic Index report- Cadences.pdf` · **SHA-256:** `5215ed71fc9f95c6…`
- **Institución / Autoría:** Anthropic — Massenkoff, M., Lyubich, E., Sacher, S., Hitzig, Z., Zhang, S., Heller, R., & McCrory, P. (2026-06-26)
- **Tipo documental y autoridad:** Informe empírico / Telemetría y encuesta (`industry_research`) · **Idioma:** EN
- **Perfil técnico:** 33 págs. | 7,960 palabras | Tipo: `digital` | Calidad extracción: `0.950`
- **Eje macro:** Economía, Productividad y Trabajo
- **Alcance geográfico:** Global (con desagregación EE. UU., países de altos y bajos ingresos)
- **Alcance temporal / horizonte:** Abril-Junio 2026 (con proyección de exposición a 12 meses)
- **Base empírica / encuestas:** Sí (telemetría continua horaria + Economic Index Survey n≈9,700 vinculados; entrevistas previas n=81,000)
- **Componente de escenarios / prospectiva:** Parcial (expectativas a 12 meses de automatización de tareas)
- **Foco en capacidades y funcionalidades de IA:** Uso agéntico (Claude Code, Cowork, 1P API), autonomía de IA (escala 1-5), artefactos de salida, cadencias laborales
- **Síntesis de contenido:** Estudia ritmos diarios y semanales de uso de Claude (chat, Cowork, Claude Code y 1P API), autonomía por tipo de artefacto y primeros resultados de la Anthropic Economic Index Survey vinculada a telemetría (n≈9,700), contrastando exposición observada, teórica, reportada y anticipada a 12 meses.
- **Estructura y secciones clave:** Introduction (pp.2-3); Cap. 1 Cadences: semana laboral, ritmos horarios y fechas clave (pp.4-8); Cap. 2 Artifacts & Autonomy: salidas, tokens, nivel de lectura y autonomía en Claude Code vs chat (pp.9-18); Cap. 3 Perceptions: Anthropic Economic Index Survey y exposición laboral (pp.19-33).
- **Referencia APA 7:** Massenkoff, M., Lyubich, E., Sacher, S., Hitzig, Z., Zhang, S., Heller, R., & McCrory, P. (2026, June 26). Anthropic Economic Index report: Cadences. Anthropic.

### DOC-03 · Anthropic Economic Index report: Undercurrents

- **Archivo fuente:** `Anthropic Economic Index report- Undercurrents.pdf` · **SHA-256:** `928445c1a6739301…`
- **Institución / Autoría:** Anthropic — Legate-Yang, R., Lyubich, E., Heller, R., Massenkoff, M., & McCrory, P. (2026-12-15)
- **Tipo documental y autoridad:** Informe econométrico y laboral (`industry_research`) · **Idioma:** EN
- **Perfil técnico:** 17 págs. | 11,582 palabras | Tipo: `digital` | Calidad extracción: `0.950`
- **Eje macro:** Economía, Productividad y Trabajo
- **Alcance geográfico:** Estados Unidos (63 industrias BEA, CPS, CES, OEWS y usuarios de Claude)
- **Alcance temporal / horizonte:** 2012-Q2/Q3 2026 (con foco en punto de inflexión 2025-2026)
- **Base empírica / encuestas:** Sí (productividad BEA/BLS 63 industrias; panel encuesta n≈650; muestra vinculada n≈17,650; NY Fed SCE; matrícula universitaria NSC)
- **Componente de escenarios / prospectiva:** Parcial (expectativas salariales y de empleo a 12 meses / 2027)
- **Foco en capacidades y funcionalidades de IA:** Productividad sectorial por exposición a IA, tareas de cómputo/oficina/escritura, trabajo agéntico en 1P API, modelos de razonamiento
- **Síntesis de contenido:** Evalúa evidencia macro y microeconómica del impacto de la IA en EE. UU.: aceleración de +6 pp en crecimiento anual de productividad laboral en el cuartil de industrias más expuestas desde 2025 (~1.5 pp al crecimiento total), sin efectos visibles aún en desempleo o salarios relativos, caída cercana a 20% en matrícula de computación desde 2024 y ascenso del trabajo agéntico.
- **Estructura y secciones clave:** Key findings & Introduction (p.1); Productividad laboral por industria y regresión de exposición (pp.2-4); Evidencia de encuestas y tareas traídas a Claude (pp.4-5); Desempleo, salarios y participación del trabajo (pp.6-8); Percepciones de pérdida de empleo y matrícula universitaria (pp.8-9); Trabajo agéntico y conclusiones (pp.10-11); Notas y referencias (pp.11-17).
- **Referencia APA 7:** Legate-Yang, R., Lyubich, E., Heller, R., Massenkoff, M., & McCrory, P. (2026, December 15). Anthropic Economic Index report: Undercurrents. Anthropic.

### DOC-04 · Anthropic's Advanced AI Framework

- **Archivo fuente:** `Anthropic’s Advanced AI Framework .pdf` · **SHA-256:** `188237ed8efe9c08…`
- **Institución / Autoría:** Anthropic — Anthropic (2026-06)
- **Tipo documental y autoridad:** Marco regulatorio y de seguridad de frontera (`industry_policy`) · **Idioma:** EN
- **Perfil técnico:** 19 págs. | 5,357 palabras | Tipo: `digital` | Calidad extracción: `0.950`
- **Eje macro:** Gobernanza, Ética y Seguridad de Frontera
- **Alcance geográfico:** Estados Unidos (gobierno federal y estatal; principios adaptables internacionalmente)
- **Alcance temporal / horizonte:** Corto y mediano plazo (2026+, revisión anual de umbrales)
- **Base empírica / encuestas:** No (propuesta normativa con umbrales técnicos cuantitativos, ej. >10^25 FLOPs)
- **Componente de escenarios / prospectiva:** Parcial (modelos de amenaza de riesgos catastróficos)
- **Foco en capacidades y funcionalidades de IA:** Evaluación de capacidades peligrosas (armas biológicas, ciberoperaciones ofensivas, pérdida de control, I+D automatizada), transparencia, system cards, reportes de incidentes
- **Síntesis de contenido:** Propone un marco federal en dos partes para IA de frontera: (1) obligaciones para desarrolladores cubiertos en pruebas, evaluadores externos, transparencia (safety frameworks, system cards, reportes semestrales) y reporte de incidentes críticos ante cuatro categorías de riesgo catastrófico; y (2) inversiones intersectoriales en resiliencia biológica y cibernética.
- **Estructura y secciones clave:** Introducción y alcance (pp.1-2); Parte 1: Obligaciones de desarrolladores de frontera, alcance, definiciones de riesgo catastrófico, transparencia, evaluación y rendición de cuentas (pp.3-12); Parte 2: Inversiones gubernamentales e intersectoriales en resiliencia social, bioseguridad y ciberdefensa (pp.13-19).
- **Referencia APA 7:** Anthropic. (2026, June). Anthropic's Advanced AI Framework. Anthropic.

### DOC-05 · Appendix to 'Anthropic Economic Index report: Undercurrents'

- **Archivo fuente:** `Appendix to “Anthropic Economic Index report- Undercurrents”.pdf` · **SHA-256:** `ec1b72b56126c7f4…`
- **Institución / Autoría:** Anthropic — Legate-Yang, R., Lyubich, E., Heller, R., Massenkoff, M., & McCrory, P. (2026-12)
- **Tipo documental y autoridad:** Apéndice metodológico y econométrico (`industry_research`) · **Idioma:** EN
- **Perfil técnico:** 19 págs. | 6,823 palabras | Tipo: `digital` | Calidad extracción: `0.942`
- **Eje macro:** Economía, Productividad y Trabajo
- **Alcance geográfico:** Estados Unidos (63 industrias BEA, datos CES, CPS, OEWS, QCEW)
- **Alcance temporal / horizonte:** 2005-Q3 2026 (ventanas de estimación 2012-2019, 2020-2024, 2025-Q2 2026)
- **Base empírica / encuestas:** Sí (tablas de robustez DID, imputación lineal, LDV, TFP ajustada por utilización, labor share)
- **Componente de escenarios / prospectiva:** No (análisis contrafactual histórico/econométrico)
- **Foco en capacidades y funcionalidades de IA:** Medición econométrica de exposición observada a IA y validación de robustez de productividad y demanda laboral
- **Síntesis de contenido:** Documenta las especificaciones econométricas del informe Undercurrents: estimadores DID, imputación lineal y LDV sobre 63 industrias BEA, pruebas de robustez con variables de control, ajuste de TFP por utilización, crecimiento del empleo en nómina (CES) y participación del trabajo en el valor agregado (labor share 2005-2026).
- **Estructura y secciones clave:** Appendix A: Productividad laboral, exposición industrial, DID/imputación/LDV, pruebas de robustez y utilización de TFP (pp.2-13); Appendix B: Impactos en demanda laboral, nómina CES y labor share (pp.13-16); Appendix C: Vinculación de encuesta y telemetría (pp.16-19).
- **Referencia APA 7:** Legate-Yang, R., Lyubich, E., Heller, R., Massenkoff, M., & McCrory, P. (2026, December). Appendix to 'Anthropic Economic Index report: Undercurrents'. Anthropic.

### DOC-06 · Wellbeing and AI use: a study of 2,000 Claude users

- **Archivo fuente:** `CLAUDE Wellbeing and AI use  a study of 2000 Claude users.pdf` · **SHA-256:** `e25c51f3497f955e…`
- **Institución / Autoría:** Anthropic — Anthropic (2026-12-02)
- **Tipo documental y autoridad:** Estudio observacional longitudinal y cualitativo (`industry_research`) · **Idioma:** EN
- **Perfil técnico:** 47 págs. | 15,109 palabras | Tipo: `digital` | Calidad extracción: `0.950`
- **Eje macro:** Bienestar, Percepción Ciudadana y Sociedad
- **Alcance geográfico:** Global (muestra aleatoria del 3% de usuarios Free/Pro/Max de Claude.ai, mayores de 18 años)
- **Alcance temporal / horizonte:** Marzo 2026 (línea base n=2,192) y Septiembre 2026 (seguimiento longitudinal n=624)
- **Base empírica / encuestas:** Sí (encuesta estructurada + entrevistas Anthropic Interviewer + telemetría de uso; tablas de correlaciones y regresiones)
- **Componente de escenarios / prospectiva:** No
- **Foco en capacidades y funcionalidades de IA:** Interacción humano-IA, intencionalidad de uso, percepción de aumentación vs resignación, erosión/mejora de habilidades, sicofancia
- **Síntesis de contenido:** Estudio observacional longitudinal (n=2,192 en marzo; n=624 en seguimiento a 6 meses) sobre bienestar (satisfacción vital, capacidades, autoconocimiento y relaciones) y uso de IA: cómo se usa la IA (intencionalidad, aumentación vs resignación) se asocia más con el bienestar que la cantidad de tiempo; el puntaje de capacidades cayó −0.09 (−0.27 en jóvenes de 18-24 años), sin evidencia causal atribuible al volumen de uso.
- **Estructura y secciones clave:** Introduction (pp.3-5); 1. Cómo están los usuarios de Claude (pp.6-9); 2. Intencionalidad, bienestar y edad (pp.10-12); 3. Cambios de habilidades, aumentación o resignación (pp.13-14); 4. Patrones de uso vs cantidad y diferencias de género (pp.15-16); 5. Limitaciones y conclusión (pp.17-19); Apéndices A1-A14 (pp.21-47).
- **Referencia APA 7:** Anthropic. (2026, December 2). Wellbeing and AI use: A study of 2,000 Claude users. Anthropic.

### DOC-07 · De la digitalización a la inteligencia artificial: cómo transformar las promesas en productividad

- **Archivo fuente:** `De-la-digitalizacion-a-la-inteligencia-artificial-como-transformar-las-promesas-en-productividad.pdf` · **SHA-256:** `aa808a6da0aa7013…`
- **Institución / Autoría:** Banco Interamericano de Desarrollo (BID) — Cristia, J., Keefer, P., Rocha, N., & Volpe Martincus, C. (Eds.) (2026)
- **Tipo documental y autoridad:** Informe insignia / Libro de investigación (Serie DIA) (`international_org`) · **Idioma:** ES
- **Perfil técnico:** 422 págs. | 168,836 palabras | Tipo: `digital` | Calidad extracción: `0.918`
- **Eje macro:** Economía, Productividad y Trabajo
- **Alcance geográfico:** América Latina y el Caribe (13+ países, incluye Costa Rica, Brasil, México, Colombia, Argentina, Chile, etc.)
- **Alcance temporal / horizonte:** Diagnóstico 2018-2025 + simulaciones macroeconómicas a horizonte de 10 años (2026-2036)
- **Base empírica / encuestas:** Sí (188 evaluaciones causales; gasto IA ALC; simulaciones PTF/PIB en 3 escenarios para 13 países; datos sectoriales educación, salud, tributación, trámites y empresas)
- **Componente de escenarios / prospectiva:** Sí (3 escenarios cuantitativos a 10 años: BA-BI, MA-MI y AA-AI)
- **Foco en capacidades y funcionalidades de IA:** Predicción, generación de contenido y acción orientada a objetivos; interoperabilidad de datos; plataformas educativas, salud digital, seguridad, tributación y productividad empresarial
- **Síntesis de contenido:** Libro insignia del BID (422 pp.) que analiza la paradoja entre promesa tecnológica y baja productividad en ALC: compila 188 evaluaciones causales (68% con efectos positivos en digitalización, solo 2% aún en IA), modela ganancias acumuladas de PIB a 10 años en 3 escenarios (0.3% bajo vs 5.1% alto en ALC; 5.6% en Costa Rica) y formula una agenda integral de políticas en educación, salud, protección social, seguridad, tributación, trámites, empresas y comercio.
- **Estructura y secciones clave:** Cap. 1 Dividendo de IA y Cuadros 1.1-1.2 (pp.32-63 PDF); Cap. 2 Crecimiento inclusivo y escenarios BA-BI/MA-MI/AA-AI (pp.64-93); Caps. 3-4 Adopción digital y política; Caps. 5-11 Sectores públicos (educación, salud, protección social, seguridad, impuestos, trámites); Caps. 12-14 Sector tecnológico, adopción empresarial y comercio; Referencias.
- **Referencia APA 7:** Cristia, J., Keefer, P., Rocha, N., & Volpe Martincus, C. (Eds.). (2026). De la digitalización a la inteligencia artificial: Cómo transformar las promesas en productividad (Serie Desarrollo en las Américas, IDB-BK-315). Banco Interamericano de Desarrollo.

### DOC-08 · Enterprise AI Strategy, Governance and Transformation: An Executive Blueprint

- **Archivo fuente:** `Enterprise AI Strategy, Governance and Transformation.pdf` · **SHA-256:** `317758ffe367a2db…`
- **Institución / Autoría:** ait3ch360.com (Publicación independiente ejecutiva) — Kumar M, K. (2026-11)
- **Tipo documental y autoridad:** Blueprint ejecutivo / Marco de gestión empresarial (`private_practitioner`) · **Idioma:** EN
- **Perfil técnico:** 50 págs. | 9,082 palabras | Tipo: `digital` | Calidad extracción: `0.950`
- **Eje macro:** Estrategia Empresarial y Adopción Productiva
- **Alcance geográfico:** Global / Corporativo (orientado a juntas directivas, CEOs y CXOs)
- **Alcance temporal / horizonte:** Horizontes de despliegue: 100 días, 12-24 meses y 3 horizontes estratégicos
- **Base empírica / encuestas:** No (rangos e indicadores ilustrativos de planificación ejecutiva; no reporta encuesta primaria)
- **Componente de escenarios / prospectiva:** Parcial (hoja de ruta de 3 horizontes y análisis de escenarios decisionales)
- **Foco en capacidades y funcionalidades de IA:** Capas de capacidad de IA empresarial, portafolio de casos de uso, MLOps/LLMOps, patrones y guardrails de IA generativa y agéntica, AI FinOps, tres líneas de defensa
- **Síntesis de contenido:** Guía estructurada en 6 pilares y 7 partes para juntas directivas y alta dirección: estrategia de valor en 4 canales (ingresos, costos/productividad, riesgo/resiliencia y calidad de decisión), arquitectura de gobernanza (AI Council, 3 líneas de defensa, taxonomía de riesgos), fundamentos de datos, MLOps/LLMOps, guardrails para IA agéntica, modelo operativo y medición.
- **Estructura y secciones clave:** Part A Foundations (pp.4-9); Part B Strategy & 3-Horizon Roadmap (pp.10-16); Part C Governance & Risk (pp.17-27); Part D Data, Tech, LLMOps, Agentic Guardrails & AI FinOps (pp.28-34); Part E Operating Model & People (pp.35-40); Part F-G Execution, Measurement & Appendix (pp.41-50).
- **Referencia APA 7:** Kumar M, K. (2026, November). Enterprise AI strategy, governance and transformation: An executive blueprint. ait3ch360.com.

### DOC-09 · Estándares Iberoamericanos sobre el uso de Datos Personales en Sistemas de Inteligencia Artificial

- **Archivo fuente:** `Estándares Iberoamericanos sobre el uso de Datos Personales en Sistemas de Inteligencia Artificial.pdf` · **SHA-256:** `7e89f7dd0ce05a8a…`
- **Institución / Autoría:** Red Iberoamericana de Protección de Datos (RIPD) — Red Iberoamericana de Protección de Datos (RIPD) (2026-11)
- **Tipo documental y autoridad:** Estándar normativo regional (soft law orientador) (`regional_regulatory_network`) · **Idioma:** ES
- **Perfil técnico:** 27 págs. | 11,730 palabras | Tipo: `digital` | Calidad extracción: `0.904`
- **Eje macro:** Gobernanza, Ética y Seguridad de Frontera
- **Alcance geográfico:** Iberoamérica (autoridades de protección de datos de América Latina, España y Portugal)
- **Alcance temporal / horizonte:** Vigente desde noviembre 2026 (enfoque tecnológicamente neutral de largo plazo)
- **Base empírica / encuestas:** No (instrumento normativo/estándar técnico-jurídico)
- **Componente de escenarios / prospectiva:** No
- **Foco en capacidades y funcionalidades de IA:** Tratamiento de datos personales a lo largo del ciclo de vida de IA (entrenamiento, validación, inferencias, perfilado, decisiones automatizadas), transparencia, explicabilidad y protección de grupos vulnerables
- **Síntesis de contenido:** Establece criterios orientadores armonizados para Iberoamérica sobre protección de datos personales en tratamientos que incorporan IA, centrándose en el ciclo de vida del tratamiento (no en el sistema abstracto), lealtad, transparencia y explicabilidad sustantiva, garantías reforzadas para grupos vulnerables, cadena de valor de proveedores y límites al scraping/reutilización masiva de datos públicos.
- **Estructura y secciones clave:** Preámbulo (pp.3-5); Cap. I Disposiciones generales, ámbito, finalidades y reutilización (pp.6-9); Cap. II Principios, licitud, calidad, transparencia y explicabilidad (pp.10-14); Cap. III Derechos, intervención humana y grupos vulnerables (pp.15-19); Caps. IV-V Gobernanza, cadena de valor, transferencias y recopilación masiva (pp.20-26).
- **Referencia APA 7:** Red Iberoamericana de Protección de Datos. (2026, noviembre). Estándares iberoamericanos sobre el uso de datos personales en sistemas de inteligencia artificial. RIPD.

### DOC-10 · Adopción de la inteligencia artificial en empresas de América Latina: Análisis comparativo regional e internacional

- **Archivo fuente:** `file_626F5AEF-1201-448C-88FE-FCCFB040EBE7.pdf` · **SHA-256:** `80b2f4fb6169d0b1…`
- **Institución / Autoría:** Comisión Económica para América Latina y el Caribe (CEPAL) / BMZ-GIZ / Alianza Digital UE-ALC — Jung, J., Katz, R., & Valencia, R. (2026)
- **Tipo documental y autoridad:** Documento de Proyectos / Estudio econométrico comparativo (`international_org`) · **Idioma:** ES
- **Perfil técnico:** 75 págs. | 31,596 palabras | Tipo: `digital` | Calidad extracción: `0.942`
- **Eje macro:** Estrategia Empresarial y Adopción Productiva
- **Alcance geográfico:** América Latina (17 países, incluye Costa Rica) en contraste con países de la OCDE
- **Alcance temporal / horizonte:** Encuestas oficiales 2020-2024 + estimaciones econométricas para 2025 (publicado 2026)
- **Base empírica / encuestas:** Sí (relevamiento encuestas oficiales 17 países; modelos PCA y regresión n=156/468/1,475; Cuadro A1.1 completo por país, tamaño y 11 sectores; brechas OCDE-AL)
- **Componente de escenarios / prospectiva:** No (estimaciones predictivas transversales 2025 y recomendaciones de hoja de ruta)
- **Foco en capacidades y funcionalidades de IA:** Adopción empresarial de IA por tamaño (pequeñas, medianas, grandes) y sector (TIC, financiero, profesional, industria, comercio, etc.), medición oficial y aceleración PyME
- **Síntesis de contenido:** Audita las encuestas oficiales de 17 países latinoamericanos (solo Brasil, Colombia y México preguntan sobre IA), estima mediante PCA y econometría la adopción empresarial de IA en 2025 por país, tamaño y 11 sectores (Uruguay 16.5%, Chile 13.5%, Brasil 13.0%, Costa Rica 10.3%, Nicaragua 5.3%), cuantifica la brecha frente a la OCDE (162.3% en pequeñas, 136.2% en medianas, 91.8% en grandes) y propone políticas de observatorio y aceleración PyME.
- **Estructura y secciones clave:** Introducción (p.7); Cap. I Mapeo de encuestas oficiales y privadas en ALC (pp.9-22); Cap. II Estimaciones econométricas con PCA por país, tamaño y sector y análisis de fiabilidad (pp.23-42); Cap. III Comparativa América Latina vs OCDE (pp.43-49); Cap. IV Propuestas de política pública (pp.50-65); Anexo A1 Cuadro A1.1 completo (pp.73-74).
- **Referencia APA 7:** Jung, J., Katz, R., & Valencia, R. (2026). Adopción de la inteligencia artificial en empresas de América Latina: Análisis comparativo regional e internacional (Documentos de Proyectos). Comisión Económica para América Latina y el Caribe (CEPAL).

### DOC-11 · FUTURES OF AI: Scenarios Report

- **Archivo fuente:** `FUTURES OF AI Scenarios Report.pdf` · **SHA-256:** `466a48ee38a89a36…`
- **Institución / Autoría:** FuturesofAI.org / Multiverse Design (apoyo Robert Wood Johnson Foundation - CAF America) — Zaidi, L., & Damiani, J. (con Ashby, M., Karppinen, J., & Hoo, T.) (2026-12-02)
- **Tipo documental y autoridad:** Informe de escenarios prospectivos (`nonprofit_think_tank`) · **Idioma:** EN
- **Perfil técnico:** 41 págs. | 9,041 palabras | Tipo: `digital` | Calidad extracción: `0.823`
- **Eje macro:** Escenarios y Prospectiva de IA
- **Alcance geográfico:** Estados Unidos (contexto estadounidense con implicaciones geopolíticas globales)
- **Alcance temporal / horizonte:** Horizonte abierto de corto a largo plazo (2026+; desde inmediato hasta futuro lejano ASI)
- **Base empírica / encuestas:** Parcial (construido sobre base cuali-cuantitativa de 282 drivers y >1,000 señales/tendencias + validación con panel de 8 expertos)
- **Componente de escenarios / prospectiva:** Sí (5 escenarios completos con probabilidad, distribución de poder, microficciones y aceleradores)
- **Foco en capacidades y funcionalidades de IA:** Colapso de modelos, proliferación de agentes abiertos/locales, vigilancia y manipulación informacional, IA de nicho/científica/regenerativa (ARI) y superinteligencia artificial (ASI)
- **Síntesis de contenido:** Explora cinco futuros alternativos de la IA centrados en el eje del poder (centralizado, descentralizado o irrelevante): (1) The Enshittified Economy (Prob. Alta, Centralizado), (2) Artificial Entropy (Prob. Alta, Descentralizado), (3) The Tech Oligarchy (Prob. Media, Centralizado), (4) The Industrial Evolution / ARI (Prob. Baja, Descentralizado) y (5) Magnifica Machina / ASI (Prob. Baja, Poder irrelevante).
- **Estructura y secciones clave:** About Scenarios, Experts & Recent Events (pp.4-6); Escenario 1: The Enshittified Economy (pp.7-13); Escenario 2: Artificial Entropy (pp.14-20); Escenario 3: The Tech Oligarchy (pp.21-27); Escenario 4: The Industrial Evolution (pp.28-33); Escenario 5: Magnifica Machina (pp.34-39); Next Steps (pp.40-41).
- **Referencia APA 7:** Zaidi, L., & Damiani, J. (2026, December 2). Futures of AI: Scenarios report. FuturesofAI.org / Multiverse Design.

### DOC-12 · Guía para la adopción ética de la inteligencia artificial en las Administraciones públicas

- **Archivo fuente:** `Guía para la adopción ética de la inteligencia artificial en la  Administraciones públicas.pdf` · **SHA-256:** `cd2ef1267605eb82…`
- **Institución / Autoría:** Administración General del Estado de España (Ministerio para la Transformación Digital y de la Función Pública / AESIA) — Gobierno de España (AAPP / Dirección General de IA - AESIA) (2026-11)
- **Tipo documental y autoridad:** Guía operativa de gobernanza y cumplimiento normativo (`national_government`) · **Idioma:** ES
- **Perfil técnico:** 50 págs. | 15,309 palabras | Tipo: `digital` | Calidad extracción: `0.925`
- **Eje macro:** Gobernanza, Ética y Seguridad de Frontera
- **Alcance geográfico:** España y marco de la Unión Europea (Reglamento UE 2024/1689 - AI Act)
- **Alcance temporal / horizonte:** Noviembre 2026 y plazos de aplicación progresiva del Reglamento Europeo de IA
- **Base empírica / encuestas:** No (guía normativa y operativa; incluye ejemplos de casos de uso y clasificación de riesgos)
- **Componente de escenarios / prospectiva:** No
- **Foco en capacidades y funcionalidades de IA:** Clasificación por niveles de riesgo (inaceptable, alto riesgo, transparencia, mínimo), supervisión humana, contratación pública de IA, ciclo de vida ético en servicios públicos
- **Síntesis de contenido:** Traduce el Reglamento Europeo de IA (UE 2024/1689) y el esquema institucional español (DGIA, AESIA, AEPD) en una guía práctica para administraciones públicas bajo cuatro principios irrenunciables (la IA no sustituye la decisión humana, no reduce garantías, debe aportar valor público real y mantiene vías de reclamación), cubriendo clasificación de riesgos, plazos y contratación pública.
- **Estructura y secciones clave:** 1. Introducción, RIA, clasificación de riesgos, gobernanza europea/española y plazos (pp.3-15); 2. Aplicación del Reglamento de IA a las AAPP, roles y obligaciones (pp.16-30); Fases de adopción ética, evaluación de impacto y contratación pública de IA (pp.31-48); Bibliografía (p.49).
- **Referencia APA 7:** Ministerio para la Transformación Digital y de la Función Pública. (2026, noviembre). Guía para la adopción ética de la inteligencia artificial en las Administraciones públicas. Gobierno de España.

### DOC-13 · Inference Water and Energy Use

- **Archivo fuente:** `inference-energy-and-water-use.pdf` · **SHA-256:** `70a02b319c8f1c31…`
- **Institución / Autoría:** OpenAI — Chun, S., Donnelly, R., Mohammad, A., & Gaubert, R. (2026-12-09)
- **Tipo documental y autoridad:** Estudio técnico empírico ambiental (`industry_research`) · **Idioma:** EN
- **Perfil técnico:** 18 págs. | 8,437 palabras | Tipo: `digital` | Calidad extracción: `0.950`
- **Eje macro:** Infraestructura, Energía y Sostenibilidad
- **Alcance geográfico:** Infraestructura global y red eléctrica de EE. UU. (Google Cloud, Azure, CoreWeave; >27% de la flota de inferencia)
- **Alcance temporal / horizonte:** Julio 2026 (inferencia) y corte octubre 2026 (amortización de preentrenamiento)
- **Base empírica / encuestas:** Sí (muestra del 0.1% de consultas ChatGPT y Codex; telemetría horaria GPU + PUE/WUE + red eléctrica; medianas, medias y P90)
- **Componente de escenarios / prospectiva:** No (estimación empírica puntual con análisis de sensibilidad hidroeléctrica y mejoras de eficiencia)
- **Foco en capacidades y funcionalidades de IA:** Huella energética, hídrica directa/indirecta y de CO2e por consulta multimodal (texto, imagen, audio, Codex) y amortización de preentrenamiento
- **Síntesis de contenido:** Primera evaluación industrial que reporta consumo directo e indirecto de agua, energía y emisiones por consulta en ChatGPT y Codex (julio 2026): mediana de 0.33 Wh (media 2.9 Wh, P90 2.7 Wh), agua directa in situ 0.002 mL (media 0.97 mL), agua indirecta de generación eléctrica 0.91 mL (0.55 mL sin hidroeléctrica; media 11 mL) y 0.15 g CO2e; preentrenamiento amortizado de 2.43 Wh (−34% mensual).
- **Estructura y secciones clave:** Abstract & 1. Introducción a centros de datos, energía y agua directa/indirecta (pp.1-4); 2. Trabajos previos (pp.4-5); 3. Metodología, límites, muestreo 0.1% y atribución por tokens activos (pp.5-10); 4. Resultados: energía, agua directa/indirecta, CO2e, preentrenamiento y eficiencia (pp.11-15); Referencias y anexos (pp.15-18).
- **Referencia APA 7:** Chun, S., Donnelly, R., Mohammad, A., & Gaubert, R. (2026, December 9). Inference water and energy use. OpenAI.

### DOC-14 · Inteligencia artificial y prospectiva en la gestión pública de América Latina y el Caribe

- **Archivo fuente:** `Inteligencia artificial y prospectiva en la  gestión pública de  América Latina  y el Caribe.pdf` · **SHA-256:** `f234947ed24e3fe2…`
- **Institución / Autoría:** Comisión Económica para América Latina y el Caribe (CEPAL) — ILPES — Medina Vásquez, J., Sandoval Escudero, C., & Ocampo Arango, C. (2026)
- **Tipo documental y autoridad:** Informe regional empírico / Serie Gestión Pública N.º 93 (`international_org`) · **Idioma:** ES
- **Perfil técnico:** 97 págs. | 39,687 palabras | Tipo: `digital` | Calidad extracción: `0.880`
- **Eje macro:** Escenarios y Prospectiva de IA
- **Alcance geográfico:** América Latina y el Caribe (contraste temático con estudio global OCDE-FEM)
- **Alcance temporal / horizonte:** Serie cualitativa 2022-2025-2026; Consulta Regional levantada del 1 al 17 de junio de 2026
- **Base empírica / encuestas:** Sí (Consulta Regional n=2,100 respuestas; cortes n=1,203 / 1,311 / 1,739; regresión logística; 35+ cuadros; comparación con OCDE-FEM n=167)
- **Componente de escenarios / prospectiva:** Sí (uso de IA en el ciclo prospectivo y construcción de escenarios públicos; ruta estratégica regional)
- **Foco en capacidades y funcionalidades de IA:** IA en el ciclo prospectivo (diagnóstico, síntesis, construcción y simulación de escenarios), trazabilidad de prompts, IA en la sombra, madurez metodológica y soberanía analítica
- **Síntesis de contenido:** Diagnostica la incorporación de IA en la prospectiva pública de ALC sobre n=2,100 respuestas (muestreo intencional): 41.8% usa IA en prospectiva (vs ~66% OCDE-FEM), 54% tiene demanda latente y solo 3% la rechaza; 54.5% de instituciones carece de protocolo y solo 9% documenta prompts. Demuestra la 'tesis del amplificador': la experiencia prospectiva (1.66x por nivel) y la dedicación preferente (2.82x) elevan la probabilidad de uso de 13.1% a 84.4%.
- **Estructura y secciones clave:** Resumen ejecutivo (pp.11-14 PDF); Cap. I Marco conceptual IA y prospectiva (pp.17-24); Cap. II Diseño de la consulta y serie 2022-2026 (pp.25-31); Caps. III-IV Análisis comparado y curva de madurez (pp.32-55); Cap. V Hallazgos estratégicos, regresión logística e IA en la sombra (pp.57-79); Cap. VI Conclusiones, ruta estratégica y agenda de investigación (pp.81-86).
- **Referencia APA 7:** Medina Vásquez, J., Sandoval Escudero, C., & Ocampo Arango, C. (2026). Inteligencia artificial y prospectiva en la gestión pública de América Latina y el Caribe (Serie Gestión Pública, N.º 93, LC/TS.2026/105). Comisión Económica para América Latina y el Caribe (CEPAL).

### DOC-15 · OECD Statistics and Data Quality Assurance Framework

- **Archivo fuente:** `Marco de Aseguramiento de la Calidad de las Estadísticas y los Datos.pdf` · **SHA-256:** `1312fc3410be3ae5…`
- **Institución / Autoría:** OECD — OECD (2026)
- **Tipo documental y autoridad:** Marco técnico de aseguramiento de calidad estadística y de datos (`international_org`) · **Idioma:** EN
- **Perfil técnico:** 53 págs. | 21,116 palabras | Tipo: `digital` | Calidad extracción: `0.929`
- **Eje macro:** Datos, Medición y Calidad Estadística
- **Alcance geográfico:** OCDE / Estándar internacional aplicable a sistemas estadísticos nacionales y organismos
- **Alcance temporal / horizonte:** Vigente desde 2026 (actualización adaptada a IA y nuevas fuentes secundarias)
- **Base empírica / encuestas:** No (marco normativo-metodológico con tablas de madurez, revisiones y tablero de calidad)
- **Componente de escenarios / prospectiva:** No
- **Foco en capacidades y funcionalidades de IA:** Cadena de valor estadística aumentada por IA (Figura 3.1), gobernanza de metadatos, calidad en encuestas, datos ciudadanos, telefonía móvil, redes sociales e indicadores compuestos
- **Síntesis de contenido:** Actualiza el marco de calidad de estadísticas y datos de la OCDE incorporando la Sección 3.4 sobre adaptación del aseguramiento de calidad a la IA y la 'AI-Augmented Statistical Data Value Chain'. Define 7 objetivos comunes de calidad (accesibilidad, exactitud/confiabilidad, claridad, coherencia, completitud, solidez metodológica y oportunidad) y objetivos específicos para encuestas, microdatos, indicadores de política, datos ciudadanos y compuestos.
- **Estructura y secciones clave:** Foreword & Introduction (pp.4-7 PDF); 1-2 Alcance y principios institucionales (pp.8-13); 3. Procesos estadísticos y 3.4 Adaptación a IA (pp.14-21); 4. Siete objetivos comunes de calidad de datos y metadatos (pp.22-28); 5. Objetivos por tipo de fuente (encuestas, indicadores compuestos, etc.) (pp.29-42); 6. Implementación, modelo de madurez y toolkit (pp.43-50).
- **Referencia APA 7:** OECD. (2026). OECD statistics and data quality assurance framework. OECD Publishing.

### DOC-16 · Seis pilares para la transformación digital de la educación: Un marco común

- **Archivo fuente:** `Seis pilares para la transformación digital de la educación.pdf` · **SHA-256:** `274b79241f8f530b…`
- **Institución / Autoría:** UNESCO (con UNICEF, Microsoft, UIT, GPE, Ericsson, Google y ProFuturo — DTC) — UNESCO (Normén-Smith, J., & van Cappelle, F., Eds.) (2025)
- **Tipo documental y autoridad:** Marco estratégico y modelo de madurez sectorial (`international_org`) · **Idioma:** ES
- **Perfil técnico:** 28 págs. | 11,332 palabras | Tipo: `digital` | Calidad extracción: `0.934`
- **Eje macro:** Educación y Talento
- **Alcance geográfico:** Global (alineado al Pacto Digital Global 2024 y ODS 4; dirigido a ministerios de Educación y TIC)
- **Alcance temporal / horizonte:** Edición original 2024 / edición español 2025 (horizonte Agenda 2030)
- **Base empírica / encuestas:** No (marco conceptual-operativo y catálogo de recursos políticos)
- **Componente de escenarios / prospectiva:** No
- **Foco en capacidades y funcionalidades de IA:** Ecosistema habilitante de transformación digital educativa: coordinación, conectividad, costo/sostenibilidad, capacidad/cultura, contenidos/soluciones y datos/evidencia
- **Síntesis de contenido:** Propone una arquitectura común de dos capas para sistemas educativos: una capa exterior centrada en prioridades, finalidad y principios éticos/humanos/sostenibles, y una capa interior de seis pilares (coordinación y liderazgo; conectividad e infraestructura; costo y sostenibilidad; capacidad y cultura; contenidos y soluciones; datos y evidencia) para cerrar brechas digitales con equidad.
- **Estructura y secciones clave:** Introducción y Pacto Digital Global (pp.5-6 PDF); Capa exterior: prioridades, finalidad y principios (p.9); Capa interior: Seis pilares desglosados en componentes (pp.10-22); Uso del marco y beneficiarios (p.23); Anexo de recursos políticos (pp.24-28).
- **Referencia APA 7:** UNESCO. (2025). Seis pilares para la transformación digital de la educación: Un marco común. Organización de las Naciones Unidas para la Educación, la Ciencia y la Cultura.

### DOC-17 · The OECD.AI Index: Technical paper

- **Archivo fuente:** `The OECD.AI Index Technical paper.pdf` · **SHA-256:** `bb6af742ed0dfe2f…`
- **Institución / Autoría:** OECD (Working Party on AI Governance — AIGO / AIEDT) — Russo, L., Mollins, J., & Marchi, S. (OECD) (2026)
- **Tipo documental y autoridad:** Documento técnico de índice compuesto (`international_org`) · **Idioma:** EN
- **Perfil técnico:** 56 págs. | 18,633 palabras | Tipo: `digital` | Calidad extracción: `0.945`
- **Eje macro:** Datos, Medición y Calidad Estadística
- **Alcance geográfico:** Países miembros de la OCDE (incluye Costa Rica como miembro OCDE; expansión prevista a adherentes y GPAI)
- **Alcance temporal / horizonte:** Resultados de línea base 2023 y 2024 (publicado 2026; actualización anual y revisión bienal)
- **Base empírica / encuestas:** Sí (índice compuesto de 28 indicadores en 5 componentes para países OCDE en 2023 y 2024; pruebas PCA, correlaciones y sensibilidad)
- **Componente de escenarios / prospectiva:** No
- **Foco en capacidades y funcionalidades de IA:** Medición nacional de ecosistemas de IA confiable: I+D en IA, infraestructura habilitante (cómputo/datos/conectividad), entorno de políticas/gobernanza, empleos y habilidades, y cooperación internacional
- **Síntesis de contenido:** Presenta la metodología y resultados 2023-2024 del OECD.AI Index, un indicador compuesto que monitorea la implementación de la Recomendación de IA de la OCDE mediante 28 indicadores en 5 componentes (AI R&D, Enabling Infrastructure, Policy Environment, Jobs and Skills, International Co-operation), combinando estadísticas oficiales, encuestas, fuentes no tradicionales (VC, GitHub, Epoch AI) e indicadores cualitativos, con umbral de imputación de 15% y pruebas de robustez.
- **Estructura y secciones clave:** Foreword & Executive summary (pp.4, 9 PDF); 1. Revisión de índices de IA existentes (pp.10-14); 2. Marco conceptual de 5 componentes y 28 indicadores (pp.15-20); 3. Fuentes de datos y brechas (pp.21-25); 4. Metodología de imputación, normalización y ponderación (pp.26-29); 5. Resultados 2023-2024 y caso Suecia (pp.30-34); Anexos A-C (pp.35-52).
- **Referencia APA 7:** OECD. (2026). The OECD.AI Index: Technical paper (DSTI/DPC/AIGO(2025)1/FINAL). OECD Publishing.

### DOC-18 · Una mirada sobre la educación superior en América Latina y el Caribe

- **Archivo fuente:** `Una mirada sobre la educación superior en América Latina y el Caribe.pdf` · **SHA-256:** `c4fb2fbf5407a3f7…`
- **Institución / Autoría:** UNESCO IESALC (Observatorio de Políticas de Educación Superior — HEPO) — Gutović, V., Beltrán, D. S., & Bouckaert, M. (UNESCO IESALC) (2026)
- **Tipo documental y autoridad:** Informe regional de tendencias y políticas educativas (`international_org`) · **Idioma:** ES
- **Perfil técnico:** 53 págs. | 26,757 palabras | Tipo: `digital` | Calidad extracción: `0.944`
- **Eje macro:** Educación y Talento
- **Alcance geográfico:** América Latina y el Caribe (incluye datos nacionales de 19+ países, entre ellos Costa Rica)
- **Alcance temporal / horizonte:** Series históricas 2004-2024 y políticas vigentes a 2026
- **Base empírica / encuestas:** Sí (datos IEU y HEPO: matrícula 31M, TBM 59%, STEM 18%, gasto público/PIB por país incl. Costa Rica 1.27%, encuesta IESALC sobre IA en evaluación 40%)
- **Componente de escenarios / prospectiva:** No
- **Foco en capacidades y funcionalidades de IA:** Gobernanza de IA en educación superior, validez de evaluaciones asistidas por IA, alfabetización docente en IA, empleabilidad y competencias STEM
- **Síntesis de contenido:** Analiza sistemas y políticas de educación superior en ALC a partir de HEPO y el IEU: casi 31 millones de estudiantes (TBM 59% vs 44% mundial), 84% concentrado en licenciatura (CINE 6), 18% graduados STEM, brecha de empleabilidad en planes nacionales (55% ALC vs 70% global), gasto público mediano de 0.81% del PIB (Costa Rica 1.27%) y alertas sobre gobernanza y evaluación ante la IA (40% de instituciones preocupadas por equidad/constancia).
- **Estructura y secciones clave:** Resumen ejecutivo y recomendaciones (pp.9-11 PDF); Introducción (pp.12-14); 1. Participación y graduación (pp.15-20); 2. Gobernanza y financiamiento (pp.21-26); 3. Equidad e inclusión (pp.27-30); 4. Calidad, personal académico, digitalización e IA (pp.31-35); 5. Movilidad e internacionalización (pp.36-40); 6. Recomendaciones (pp.41-46).
- **Referencia APA 7:** Gutović, V., Beltrán, D. S., & Bouckaert, M. (2026). Una mirada sobre la educación superior en América Latina y el Caribe. UNESCO IESALC.

### DOC-19 · Recommendation on Education for Peace, Human Rights and Sustainable Development: A guide for youth by youth

- **Archivo fuente:** `Unesco recomendaciones educacion.pdf` · **SHA-256:** `8a0aca0cde6c40a2…`
- **Institución / Autoría:** UNESCO (SDG 4 Youth & Student Network) — Banda, Y., Lee, E., & Mallory, K. (UNESCO) (2026)
- **Tipo documental y autoridad:** Guía normativa y participativa para juventudes (`international_org`) · **Idioma:** EN
- **Perfil técnico:** 65 págs. | 26,012 palabras | Tipo: `digital` | Calidad extracción: `0.918`
- **Eje macro:** Bienestar, Percepción Ciudadana y Sociedad
- **Alcance geográfico:** Global (consulta con >360 jóvenes de múltiples regiones; basada en la Recomendación UNESCO 2023)
- **Alcance temporal / horizonte:** 2023-2030 (Agenda Educación 2030 / ODS 4)
- **Base empírica / encuestas:** Parcial (estadística puntual de consulta: 3 de cada 4 países con consultas educativas juveniles; >360 jóvenes consultados)
- **Componente de escenarios / prospectiva:** No
- **Foco en capacidades y funcionalidades de IA:** Alfabetización mediática y digital, desinformación, seguridad en línea, derechos humanos y sostenibilidad como contrapeso normativo a riesgos socio-digitales
- **Síntesis de contenido:** Traduce la Recomendación de la UNESCO de 2023 sobre Educación para la Paz, los Derechos Humanos y el Desarrollo Sostenible a una guía co-diseñada por jóvenes: articula 14 principios rectores, ciudadanía global (GCED), derechos humanos (HRE), desarrollo sostenible (ESD) y acciones frente a desinformación, polarización y ciberacoso en espacios digitales.
- **Estructura y secciones clave:** Short summary & Forewords (pp.3-6 PDF); Cap. 1 Sobre la Recomendación 2023 y contexto juvenil (pp.12-17); Cap. 2 Los 14 principios rectores, GCED, HRE y ESD (pp.18-35); Caps. 3-4 Herramientas de acción, incidencia y estudios de caso (pp.36-65).
- **Referencia APA 7:** UNESCO. (2026). Recommendation on education for peace, human rights and sustainable development: A guide for youth by youth. UNESCO. https://doi.org/10.54675/JBLS7338

### DOC-20 · World Development Report 2026: The Promise of Artificial Intelligence (Overview)

- **Archivo fuente:** `WDR2026 Promesa de la IA.pdf` · **SHA-256:** `19ca434800e6ff85…`
- **Institución / Autoría:** World Bank Group — World Bank (Nayyar, G., Athey, S., & Akcigit, U., Leads) (2026-08)
- **Tipo documental y autoridad:** Informe insignia de desarrollo global (Overview oficial) (`international_org`) · **Idioma:** EN
- **Perfil técnico:** 69 págs. | 31,446 palabras | Tipo: `digital` | Calidad extracción: `0.877`
- **Eje macro:** Economía, Productividad y Trabajo
- **Alcance geográfico:** Global con énfasis en países de ingresos bajos y medios (137 países exposición laboral; encuesta empresarial en 7 países incl. México, India, Kenia, Nigeria, EE. UU.)
- **Alcance temporal / horizonte:** Evidencia 2022-2026 + proyecciones de crecimiento potencial y hojas de ruta de mediano plazo
- **Base empírica / encuestas:** Sí (World Bank Enterprise Survey on AI Adoption 7 países n=4,205 firmas; exposición laboral 137 países; estrategias nacionales >80 países; proyecciones de crecimiento potencial)
- **Componente de escenarios / prospectiva:** Sí (escenarios de impacto en crecimiento potencial: economías avanzadas 1.2%→3.6% vs en desarrollo 4.1%→4.9%; rutas Adopt-Adapt-Advance)
- **Foco en capacidades y funcionalidades de IA:** 'Small AI' y modelos en idiomas locales, IA predictiva en back-office público, cadena de valor de cómputo concentrada, gobiernos como habilitadores, usuarios y reguladores
- **Síntesis de contenido:** Overview del WDR 2026 del Banco Mundial: plantea la tríada Adoptar–Adaptar–Avanzar y el valor estratégico de la 'Small AI' para economías en desarrollo. Muestra que menos de 1/10 empleos en países en desarrollo son susceptibles a automatización (vs >1/3 en economías de altos ingresos) mientras 1 de cada 6 sería potenciado; destaca la concentración de la cadena global de IA (EE. UU./China/Taiwán/Corea/Países Bajos) y el triple rol estatal (habilitador, usuario ancla y regulador flexible).
- **Estructura y secciones clave:** AI Disclosure & Glossary (pp.5, 22 PDF); In brief & AI as GPT: capacidades, concentración y complementos (pp.25-35); Adopt, adapt, advance y Box O.1 Small AI (pp.35-37); Impactos económicos, sociales y políticos (pp.37-46); Gobiernos como habilitadores, usuarios y reguladores (pp.46-55); Referencias y contenido completo del libro (pp.56-67).
- **Referencia APA 7:** World Bank. (2026). World development report 2026: The promise of artificial intelligence (Overview). World Bank Group. https://doi.org/10.1596/978-1-4648-2331-2

### DOC-21 · Future of Jobs Report 2027

- **Archivo fuente:** `WEF_Future_of_Jobs_Report_2027.pdf` · **SHA-256:** `cc11124e453ed6ef…`
- **Institución / Autoría:** World Economic Forum (WEF) — World Economic Forum (2026-12)
- **Tipo documental y autoridad:** Informe global de encuesta a empleadores y prospectiva laboral (`international_org`) · **Idioma:** EN
- **Perfil técnico:** 345 págs. | 177,077 palabras | Tipo: `digital` | Calidad extracción: `0.947`
- **Eje macro:** Escenarios y Prospectiva de IA
- **Alcance geográfico:** Global (55 economías, 28 industrias, 17 clústeres; incluye perfil regional de América Latina y el Caribe)
- **Alcance temporal / horizonte:** Horizonte prospectivo 2027-2032 (encuesta levantada en 2026; serie histórica desde 2016)
- **Base empírica / encuestas:** Sí (Future of Jobs Survey 2026: >1,500 empleadores globales, >24M trabajadores, cobertura modelada 1.48B empleos = 48% empleo mundial OIT; colaboración ADP y NVIDIA)
- **Componente de escenarios / prospectiva:** Sí (proyecciones combinadas de 5 macrotendencias al 2032: creación/desplazamiento de empleos, disrupción de habilidades y despliegue autónomo vs aumentado)
- **Foco en capacidades y funcionalidades de IA:** IA generativa y agéntica como motor #1 de transformación (60% global; 64% ALC), alfabetización en IA (82% al alza), despliegue aumentado (~40% roles) vs autónomo (38%), brecha de mitigación de erosión de habilidades (53% observan vs 29% mitigan)
- **Síntesis de contenido:** Encuesta a más de 1,500 grandes empleadores (55 economías, 28 industrias) con horizonte 2027-2032: proyecta 217M empleos creados vs 128M desplazados (+89M netos; 23% rotación estructural), disrupción del 40% de habilidades centrales (45% en ALC), IA generativa/agéntica como principal impulsor (60% global, 64% ALC; 93% esperan impacto neto positivo), contraste empleadores vs empleados (ADP) y perfiles detallados por país, región e industria.
- **Estructura y secciones clave:** Key findings (pp.6-8); Cap. 1 Macrotendencias y startups AI-native (pp.12-21); Cap. 2 Panorama de empleo 2027-2032 (pp.22-33); Cap. 3 Habilidades y reskilling (pp.34-63); Cap. 4 Transiciones laborales (pp.64-78); Cap. 5 Estrategias de fuerza laboral y productividad IA (pp.79-102); Anexo metodológico (pp.107-113); Parte II Perfiles de economías, regiones (ALC pp.236-237) e industrias (pp.114-339).
- **Referencia APA 7:** World Economic Forum. (2026, December). Future of jobs report 2027 [Insight report]. World Economic Forum.

### DOC-22 · What half a million people want from AI

- **Archivo fuente:** `What half a million people want from AI.pdf` · **SHA-256:** `067394528ec1a83c…`
- **Institución / Autoría:** The Anthropic Institute — Handa, K., Carter, S., Turman, K., Zhang, M., Hong, J., Larsson, C., et al. (2026-12-10)
- **Tipo documental y autoridad:** Estudio cualitativo-cuantitativo masivo de entrevistas (`industry_research`) · **Idioma:** EN
- **Perfil técnico:** 30 págs. | 9,835 palabras | Tipo: `digital` | Calidad extracción: `0.950`
- **Eje macro:** Bienestar, Percepción Ciudadana y Sociedad
- **Alcance geográfico:** Global (180 países, desagregación por nivel de PIB y regiones incluyendo América Latina)
- **Alcance temporal / horizonte:** 29 septiembre – 7 octubre 2026 (contraste exploratorio con diciembre 2025)
- **Base empírica / encuestas:** Sí (490,074 entrevistas vía Anthropic Interviewer; 187,098 transcripciones públicas; correlaciones PIB-seguridad r=0.886 y PIB-costo r=−0.894; 22,285 anécdotas económicas propias y 9,062 de terceros)
- **Componente de escenarios / prospectiva:** Parcial (visiones ciudadanas deseadas y límites normativos sobre el futuro de la IA en educación, trabajo, gobierno y arte)
- **Foco en capacidades y funcionalidades de IA:** Demanda ciudadana de seguridad vs acceso/asequibilidad, impactos económicos diferenciales por ocupación, ámbitos a proteger (trabajo, amistad, arte) vs transformar (educación, trabajo, gobierno)
- **Síntesis de contenido:** Estudio masivo con 490,074 usuarios de Claude en 180 países: revela una fractura global por ingreso entre demanda de IA más segura en países ricos (32% global; r=0.886 con PIB) y mejor acceso/menor costo en países de menores ingresos como ALC y África (27% global; r=−0.894). Muestra la paradoja optimismo propio vs pesimismo social (76% reporta mejora económica propia, pero 82% ve perjuicio para otros) y prioriza educación (29%), trabajo (29%) y gobierno (27%) como áreas a transformar.
- **Estructura y secciones clave:** Resumen y diseño del estudio (pp.1-2); 01 Seguridad vs acceso por ingreso y ritmo de progreso (pp.3-7); 02 Paradoja económica propio vs otros y brecha ocupacional (pp.8-12); 03 Ámbitos a proteger: empleo, amistades y artes (pp.13-15); 04 Ámbitos a transformar: educación, trabajo y gobierno (pp.16-20); Apéndice metodológico y comparación dic 2025 vs oct 2026 (pp.22-30).
- **Referencia APA 7:** Handa, K., Carter, S., Turman, K., Zhang, M., Hong, J., Larsson, C., Julapalli, M., Chen, B., Swannack, J., Kuokka, D., Wilmers, N., Zou, C., Massenkoff, M., Huang, S., McCain, M., Keenan, A., Rathi, A., Whitney, H., Farina, A., ... Stern, M. (2026, December 10). What half a million people want from AI. The Anthropic Institute.

## 5. Acervos Estructurados Adicionales Incorporados (Capital Humano, Educación, Inglés y Demanda Laboral)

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
