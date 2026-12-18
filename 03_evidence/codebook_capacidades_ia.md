# Libro de Códigos — Taxonomía de Temas y Marco de Capacidades y Funcionalidades de la IA

> **Proyecto:** Articulación, Indexación y Análisis Comparativo del Corpus de Informes de IA (2025–2027)  
> **Versión del Codebook:** `1.0.0` · **Estándar:** `investigacion-ucr-uned` / `scientific-research-pipeline` (v0.3.0)

---

## 1. Propósito y Regla de Estabilidad

Este libro de códigos define de manera operacional:
1. Las **7 Dimensiones del Marco Analítico de Capacidades y Funcionalidades de la IA (`CAP-01` a `CAP-07`)**, utilizadas para estructurar el archivo de datos comparativos (`04_analysis/datos_encuestas_e_indicadores_ia.csv`).
2. Los **14 Tópicos Transversales (`T01` a `T14`)**, utilizados para codificar los 22 informes en [`matriz_temas_topicos.csv`](matriz_temas_topicos.csv) y calcular su entrelazamiento en [`matriz_cruces_tematicos.csv`](matriz_cruces_tematicos.csv).
3. La **Escala Ordinal Anclada de Cobertura (0–3)** aplicada de manera uniforme a todo el corpus.

---

## 2. Escala Ordinal de Cobertura Temática (0–3)

| Puntaje | Etiqueta | Definición operacional y criterio de evidencia |
|---:|---|---|
| **0** | **Ausente** | El tópico no es abordado en el documento (o aparece solo en referencias bibliográficas sin desarrollo en el texto). |
| **1** | **Mención contextual** | El tópico aparece de forma tangencial o como contexto general, sin sección dedicada, indicadores propios ni análisis sustantivo. |
| **2** | **Tratamiento sustantivo** | El documento dedica al menos una sección, subsección, recuadro, indicador empírico o bloque de recomendaciones al tópico, verificable en páginas específicas. |
| **3** | **Eje central** | El tópico constituye uno de los objetivos principales, marco estructurador o contribución empírica/normativa central del informe. |

> **Regla de co-ocurrencia:** Se contabiliza un **cruce temático sustantivo** entre dos tópicos `(Ti, Tj)` en un documento únicamente cuando ambos alcanzan puntaje **≥ 2** en dicho documento.

---

## 3. Marco Analítico de Capacidades y Funcionalidades de la IA (7 Dimensiones)

| ID Dimensión | Dimensión de Capacidad / Funcionalidad IA | Qué permite comparar entre informes | Tópicos asociados |
|---|---|---|---|
| **`CAP-01`** | **Capacidades técnicas, generativas y agénticas** | Nivel de autonomía (chat vs agentes/Claude Code/API), delegación vs aumentación, modelos de razonamiento, *Small AI* vs frontera y colapso de modelos. | `T11` |
| **`CAP-02`** | **Productividad, economía y brechas de desarrollo** | Ganancias de productividad laboral y PTF, impacto simulado en PIB (10 años), gasto regional en IA y asimetrías Norte Global vs ALC/países en desarrollo. | `T02`, `T14` |
| **`CAP-03`** | **Trabajo, empleo y reconversión de habilidades** | Exposición ocupacional (teórica, observada, reportada, anticipada), creación/desplazamiento de puestos, salarios, disrupción de competencias y erosión de habilidades. | `T03` |
| **`CAP-04`** | **Adopción empresarial y transformación organizacional** | Tasas de penetración por país, tamaño (PyME vs grande) y sector, canales de valor corporativo, MLOps/LLMOps y FinOps. | `T04` |
| **`CAP-05`** | **Gobernanza, sector público, datos y medición** | Regulación basada en riesgo (AI Act), estándares de datos personales (RIPD), calidad estadística aumentada por IA (OECD QAF), índices nacionales (OECD.AI) e IA en la sombra en el Estado. | `T05`, `T06`, `T07`, `T13` |
| **`CAP-06`** | **Educación, evaluación del aprendizaje y talento** | Validez e integridad de evaluaciones universitarias, uso no permitido, competencias STEM, transformación digital escolar/superior y alfabetización docente. | `T09` |
| **`CAP-07`** | **Prospectiva, sociedad, seguridad y sostenibilidad** | Escenarios alternativos de futuro, bienestar psicológico e intencionalidad de uso, demandas ciudadanas globales, riesgos catastróficos y huella energética/hídrica/CO2e. | `T01`, `T08`, `T10`, `T12` |

---

## 4. Definición Operacional de los 14 Tópicos Transversales

| Código | Tópico | Dimensión IA | Definición operacional |
|---|---|---|---|
| `T01` | **Escenarios y Prospectiva** | `CAP-07` | Construcción de escenarios, horizontes 2027-2036+, fuerzas motrices, anticipación y futuros alternativos de IA. |
| `T02` | **Productividad y Economía** | `CAP-02` | Crecimiento del PIB, productividad laboral y PTF, valor agregado, inversión en IA y modelos macro/sectoriales. |
| `T03` | **Empleo, Trabajo y Habilidades** | `CAP-03` | Creación/desplazamiento de empleo, exposición ocupacional, salarios, reskilling/upskilling y erosión de habilidades. |
| `T04` | **Adopción Empresarial y Estrategia** | `CAP-04` | Penetración en empresas y PyMEs, portafolio de casos de uso, gobierno corporativo, LLMOps, FinOps y competitividad. |
| `T05` | **Gestión Pública y Estado** | `CAP-05` | Modernización estatal, servicios públicos digitales, trámites, tributación, compras públicas e IA en la sombra en el Estado. |
| `T06` | **Gobernanza, Ética y Regulación** | `CAP-05` | Regulación (AI Act UE), principios éticos, clasificación de riesgos, transparencia, derechos fundamentales y rendición de cuentas. |
| `T07` | **Datos, Privacidad y Calidad Estadística** | `CAP-05` | Protección de datos personales, metadatos, cadena de valor estadística aumentada por IA, aseguramiento de calidad e interoperabilidad. |
| `T08` | **Seguridad de Frontera y Riesgos Catastróficos** | `CAP-07` | Riesgos extremos (bioseguridad, ciberofensiva, pérdida de control, I+D automatizada), system cards, vigilancia de usos prohibidos. |
| `T09` | **Educación Superior y Evaluación** | `CAP-06` | Integridad académica, rediseño de evaluación, plataformas de aprendizaje, transformación digital escolar/universitaria y formación docente. |
| `T10` | **Bienestar, Percepción y Sociedad** | `CAP-07` | Salud mental/bienestar subjetivo, intencionalidad de uso, vínculos sociales, juventud, ciudadanía global, paz y demandas ciudadanas. |
| `T11` | **Capacidades Agénticas y Uso Técnico** | `CAP-01` | Agentes autónomos, Claude Code/Cowork/API, delegación vs aumentación, modelos de razonamiento, Small AI y colapso de modelos. |
| `T12` | **Infraestructura, Energía y Sostenibilidad** | `CAP-07` | Centros de datos, consumo eléctrico e hídrico directo/indirecto, emisiones CO2e, cómputo, conectividad y transición climática. |
| `T13` | **Medición, Índices y Encuestas Empíricas** | `CAP-05` | Encuestas a usuarios/empleadores/sector público, telemetría, índices compuestos (OECD.AI), econometría y brechas de medición. |
| `T14` | **Enfoque ALC y Brechas de Desarrollo** | `CAP-02` | Evidencia y políticas específicas para América Latina y el Caribe, Costa Rica, Iberoamérica y países de ingresos bajos y medios. |

---

## 5. Criterios de Separación Inferencial (Principios CIOdD-UCR)

Al codificar y comparar evidencia entre informes, cada dato debe etiquetarse según su **naturaleza epistemológica**:
- `observado_encuesta`: dato reportado por personas o empleadores en encuestas/entrevistas (especificando si es probabilística o intencional).
- `observado_telemetria`: medición directa de uso, tokens, energía o agua en plataformas digitales.
- `observado_administrativo`: estadística oficial o registro institucional (BEA, BLS, IEU, Cetic.br, DANE, INEGI).
- `estimado_econometrico`: predicción o coeficiente derivado de modelos de regresión/PCA/DID (con especificación de incertidumbre).
- `simulado_prospectivo`: proyección bajo supuestos explícitos o escenario contrafactual (no debe presentarse como pronóstico determinista).
- `indice_compuesto`: puntaje agregado normalizado (sujeto a supuestos de imputación y ponderación).
