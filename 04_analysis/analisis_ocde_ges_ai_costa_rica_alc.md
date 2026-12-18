# Diagnóstico Empírico de Microdatos: Encuesta Global de la OCDE sobre IA (`GES-AI`, dic. 2026)
## Evidencia Ponderada para Costa Rica (`n = 1,000`), América Latina (`7 países, n = 7,000`), OCDE (`36 países`) y Global (`62 países, n = 71,652`)

> **Fuente primaria:** OECD, Google & Ipsos (`ECO/CPE/WP1(2026)17`) — [`GES-AI_11Dec2026.csv`](../GES-AI_11Dec2026/GES-AI_11Dec2026.csv) y [`GES-AI_11Dec2026_codebook.pdf`](../GES-AI_11Dec2026/GES-AI_11Dec2026_codebook.pdf) · Referencia base: Filippucci et al. (2026), *AI adoption is widespread but still shallow: Evidence from a new global survey* (OECD AI Papers, No. 71, https://doi.org/10.1787/ab2795bf-en).  
> **Tablas procesadas:** [`extraccion_ocde_ges_ai_paises_62.csv`](extraccion_ocde_ges_ai_paises_62.csv) · [`extraccion_ocde_ges_ai_barreras_q16.csv`](extraccion_ocde_ges_ai_barreras_q16.csv) · [`extraccion_ocde_ges_ai_costa_rica_desagregado.csv`](extraccion_ocde_ges_ai_costa_rica_desagregado.csv).

---

## 1. Auditoría Técnica de la Base de Datos y Reglas Metodológicas

- **Estructura validada:** El archivo CSV contiene **71,652 respondientes válidos** (fila 1: nombres de 50 variables; fila 2: etiquetas descriptivas; filas 3–71,654: microdatos individuales) en **62 países**, incluyendo **7 países de América Latina** (`Argentina`, `Brasil`, `Chile`, `Colombia`, `Costa Rica`, `México` y `Perú`, con `n = 1,000` cada uno).
- **Preguntas omitidas temporalmente en esta entrega** (según Introducción del Codebook, p. 1): `Q7`, `Q7a` y `Q9`–`Q13_1` no están presentes aún en el microdato publicado (la OCDE indica que se liberarán posteriormente). Las variables disponibles cubren `Q1`, `Q2`, `Q3_1`, `Q3_2`, `Q4`, `Q5`, `Q6`, `Q8`, `Q14_1..4`, `Q15_1..4`, `Q16_1..12`, demográficos `demo_*`, suplementarios `supp_demo_*` y ponderador `weights`.
- **Auditoría de tamaño muestral efectivo (`n_eff` de Kish — Codebook §4):**
  - **Costa Rica (`n = 1,000`):** `n_eff = 251.8` — **supera holgadamente** el umbral de alerta `n_eff < 100` definido por la OCDE.
  - **Colombia (`285.3`)**, **Argentina (`201.3`)**, **México (`179.9`)** y **Chile (`132.4`)**: todos con `n_eff > 100`.
  - **⚠️ Alerta metodológica en ALC:** **Brasil (`n_eff = 98.7`)** y **Perú (`n_eff = 78.1`)** presentan `n_eff < 100` debido a alta concentración de pesos muestrales (congruente con el asterisco de cautela señalado en el Codebook §4).
- **Cobertura muestral en Costa Rica:** La muestra corresponde a un **panel online ponderado** (`96.5 %` reporta acceso a internet en el hogar, `97.5 %` teléfono inteligente y `84.3 %` computadora). Por ello, las cifras reflejan población adulta conectada y no deben extrapolarse sin cautela a hogares desconectados rurales.

---

## 2. Hallazgos Principales: Costa Rica Lidera Adopción y Entusiasmo en ALC

| País / Agregado | `n` | `n_eff` Kish | Conoce IA (`Q1`) | Uso GenAI (`Q2`) | Uso Trabajo en Ocupados (`Q3_1`) | Uso Trabajo Semanal+ (`Q5`) | Ayuda Tareas Centrales (`Q8`) | Entusiasmado (`Q6`) | Mejora Trabajo 5a (`Q15_1`) | Mejora Ingresos 5a (`Q15_2`) | Empeora Mundo 5a (`Q15_4`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Costa Rica** | **1,000** | **251.8** | **95.3 %** | **79.8 %** | **53.2 %** | **71.4 %** | **69.9 %** | **67.4 %** | **65.7 %** | **49.8 %** | **15.0 %** |
| México | 1,000 | 179.9 | 91.6 % | 74.7 % | 51.3 % | 68.5 % | 63.8 % | 66.8 % | 65.7 % | 43.1 % | 11.4 % |
| Argentina | 1,000 | 201.3 | 92.8 % | 72.8 % | 50.6 % | 50.0 % | 51.7 % | 59.1 % | 47.2 % | 32.2 % | 24.3 % |
| Colombia | 1,000 | 285.3 | 93.3 % | 72.6 % | 51.0 % | 71.1 % | 64.3 % | 55.8 % | 56.7 % | 37.6 % | 26.9 % |
| Brasil* | 1,000 | *98.7* | 90.5 % | 69.4 % | 46.9 % | 70.7 % | 57.0 % | 64.0 % | 48.3 % | 35.0 % | 15.6 % |
| Chile | 1,000 | 132.4 | 88.6 % | 61.8 % | 46.6 % | 63.8 % | 63.3 % | 51.8 % | 53.7 % | 34.7 % | 23.4 % |
| Perú* | 1,000 | *78.1* | 89.5 % | 57.1 % | 45.8 % | 63.0 % | 62.0 % | 57.6 % | 62.9 % | 51.5 % | 19.7 % |
| **América Latina (7, prom.)** | **7,000** | 175.4 | **91.7 %** | **69.8 %** | **49.3 %** | **65.5 %** | **61.7 %** | **60.4 %** | **57.2 %** | **40.6 %** | **19.5 %** |
| **OCDE (36, prom.)** | **42,324** | 572.8 | **93.0 %** | **69.4 %** | **50.0 %** | **61.9 %** | **42.9 %** | **55.0 %** | **41.8 %** | **23.2 %** | **27.1 %** |
| **Global (62, prom.)** | **71,652** | 509.1 | **84.8 %** | **59.4 %** | **41.0 %** | **62.4 %** | **51.1 %** | **56.0 %** | **45.5 %** | **29.7 %** | **22.4 %** |

*\*Nota: Brasil y Perú presentan `n_eff < 100` (advertencia de concentración de pesos muestrales, Codebook §4).*

---

## 3. Barreras Laborales (`Q16`): Capacitación Domina en Costa Rica

Entre los trabajadores que ya usan IA en el trabajo en Costa Rica (`n = 434`), la **falta de capacitación (`37.3 %`)** supera en **+15.4 puntos porcentuales** al promedio de la OCDE (`21.8 %`) y en **+7.6 pp** al promedio de ALC (`29.7 %`), mientras que apenas **`7.2 %`** reporta que su empleador prohíba o desaliente el uso:

| Barrera Laboral (`Q16`) | Costa Rica (`n=434`) | ALC-7 (`n=3,220`) | OCDE-36 (`n=13,755`) | Global-62 (`n=21,138`) | Cruce con el Corpus PDF |
|---|---:|---:|---:|---:|---|
| **Falta de conocimiento o capacitación (`Q16_2`)** | **37.3 %** | 29.7 % | 21.8 % | 21.8 % | Converge con CEPAL-ILPES `DOC-14` (`69.9 %` #1) y WEF `DOC-21` (`44 %`). |
| **Riesgo de sesgo o manipulación (`Q16_9`)** | **29.0 %** | 27.2 % | 28.4 % | 27.9 % | Converge con `DOC-12` (AI Act) y `DOC-14` (`30.9 %` ética). |
| **Preocupación por privacidad de datos (`Q16_6`)** | **26.9 %** | 29.4 % | 28.6 % | 27.9 % | Converge con `DOC-09` (Estándares RIPD) y `DOC-15` (OECD QAF). |
| **Miedo a pérdida de empleo (`Q16_7`)** | **21.5 %** | 24.0 % | 18.6 % | 19.7 % | Converge con `DOC-03` y `DOC-22` (trabajo #1 a proteger). |
| **Falta de acceso a herramientas/software/internet (`Q16_3`)** | **20.5 %** | 18.6 % | 12.1 % | 14.4 % | Converge con `DOC-22` (acceso/precio #1 en ALC). |
| **Falta de transparencia (`Q16_8`)** | **13.2 %** | 15.2 % | 21.1 % | 19.7 % | Menor preocupación relativa que en OCDE. |
| **IA no relevante para tareas del puesto (`Q16_1`)** | **13.1 %** | 18.8 % | 22.2 % | 20.3 % | Menor que en OCDE: alta aplicabilidad percibida en CR. |
| **Restricción o prohibición del empleador (`Q16_4`)** | **7.2 %** | 9.5 % | 7.8 % | 8.2 % | Confirma la **IA en la sombra**: uso tolerado sin gobernanza ni formación. |

---

## 4. Radiografía Interna de Costa Rica (`n = 1,000`, `n_eff = 251.8`)

1. **Brecha generacional de preocupación (triangulación directa con `DOC-06` Anthropic Wellbeing):** Aunque los jóvenes de **18–24 años** lideran el uso de IA generativa en Costa Rica (**`86.1 %`**), presentan menor uso laboral formal (**`38.1 %`**) y **casi cuadruplican** el temor de que la IA empeore el mundo en 5 años (**`23.2 %`** en 18–24 y **`26.1 %`** en 25–34, frente a solo **`6.5 %`** en 55+ años).
2. **Brecha ocupacional y de cuello blanco/azul:** El uso laboral alcanza **`61.0 %`** en trabajadores *White collar* (`n_eff = 137.9`) frente a **`46.7 %`** en *Blue collar* (`n_eff = 113.4`). Destacan **oficina/administrativos (`76.5 %`, `n_eff = 77.8`)** y **profesionales/técnicos (`60.2 %`, `n_eff = 66.1`)**, justamente los roles más expuestos en el `Cuadro 2.1` del BID (`DOC-07`) y en el `WEF 2027` (`DOC-21`). *(Categorías con `n_eff < 30`, como trabajo manual `n_eff=18.4` o agricultura `n_eff=8.0`, deben tratarse solo como exploratorias).*
3. **Brecha educativa:** El uso laboral pasa de **`43.1 %`** en educación secundaria incompleta o menor (`ISCED 0–2`) a **`67.2 %`** en secundaria completa/técnica (`ISCED 3–5`) y **`58.0 %`** en universitaria (`ISCED 6–8`, que muestra el mayor entusiasmo: **`80.8 %`** y mayor expectativa de mejora laboral a 5 años: **`79.4 %`**).
4. **Paridad de género en población conectada:** Las mujeres reportan **`82.0 %`** de uso de IA generativa y **`54.8 %`** de uso laboral (vs **`77.5 %`** y **`51.9 %`** en hombres), aunque expresan mayor cautela sobre el impacto mundial a 5 años (`17.6 %` vs `12.3 %`).

---

## 5. Implicación Directa para los Escenarios Prospectivos de Costa Rica (2027–2040)

El cruce entre **`GES-AI` (microdatos individuales)** y **`DOC-10` CEPAL / `DOC-14` CEPAL-ILPES (organizaciones)** revela la **Paradoja Estructural de Costa Rica**:
- **Adopción individual récord:** `79.8 %` de adultos conectados y `53.2 %` de personas ocupadas ya usan IA generativa, con `67.4 %` de entusiasmo y `65.7 %` de optimismo laboral a 5 años.
- **Rezagos organizacionales e institucionales:** solo `10.3 %` de empresas formales (`8.1 %` en pequeñas, `DOC-10`) han integrado la IA en procesos de negocio y solo `33.3 %` la usa en prospectiva pública (`DOC-14`), mientras **`37.3 %`** de los trabajadores señala la falta de capacitación como freno principal (`Q16_2`) y solo **`7.2 %`** reporta restricciones patronales (`Q16_4`).

Esto confirma con evidencia primaria que **el riesgo más probable en el corto plazo para Costa Rica no es la resistencia cultural**, sino quedar atrapada en el **Escenario 3 (*IA en la Sombra*, `X+/Y−`)** o sufrir un choque asimétrico en puestos administrativos/de oficina (`76.5 %` de uso laboral) bajo el **Escenario 2 (*Enclave de Dos Velocidades*, `X−/Y+`)** si no convierte esa masiva adopción individual en capacitación formal, protocolos de privacidad/sesgos y transformación PyME.
