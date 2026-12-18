# Costa Rica frente a la Inteligencia Artificial (2030–2040)

**Paquete científico reproducible, análisis prospectivo mixto, árbol divergente de decisiones y repositorio bibliográfico**

- **Plataforma interactiva en línea (GitHub Pages):** https://agmelendez.github.io/ia-2030-2040-costarica/
- **Autoría y dirección científica:** Agustín Gómez Meléndez — Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica (UCR)
- **ID de Proyecto:** `PROJ-IA-CORPUS-2026-2027` · **Versión:** `3.6.0` · **Fecha de corte:** Diciembre de 2026
- **Licenciamiento abierto dual:**
  - Contenidos, análisis, gráficos, glosario y datos derivados: **Creative Commons Atribución 4.0 Internacional (`CC BY 4.0`)** ([`LICENSE-CC-BY-4.0.md`](LICENSE-CC-BY-4.0.md)).
  - Código fuente (scripts Python, HTML5, CSS3 y JavaScript): **Licencia MIT** ([`LICENSE-MIT.txt`](LICENSE-MIT.txt)).

---

## 1. Resumen del proyecto

Este repositorio articula, documenta y permite **replicar de principio a fin** la infraestructura analítica y la plataforma interactiva sobre el posicionamiento de **Costa Rica frente a la inteligencia artificial hacia 2030 y 2040**. El estudio triangula:

1. **22 informes PDF internacionales, regionales y técnicos** sobre IA (`1.628` páginas, `670.128` palabras, extracción nativa con calidad media `0,929` y control de integridad SHA-256).
2. **6 acervos longitudinales y primarios estructurados:**
   - `OCDE PISA 2018–2025` (microdatos auditados BRR-Fay, `n = 6.881` estudiantes en 202 centros de Costa Rica + módulo *Learning in the Digital World* / IA generativa).
   - `OCDE Education at a Glance 2026` (Nota País Costa Rica y protocolo QA).
   - `EF English Proficiency Index 2011–2026` (escala homogénea `1–800` para 2020–2026 + 4 habilidades).
   - `WEF Future of Jobs 2023–2027` (habilidades y demanda laboral ALC vs Global; Costa Rica ausente).
   - `PNUD AILA Costa Rica (marzo 2026)` (encuestas anonimizadas a expertos `n = 36` y partes interesadas `n = 45`, con IC 95 % Wilson).
   - `OMPI Global Innovation Index 2011–2026` (auditoría longitudinal v2.1, UE-27 constante, `33/33` cotejo visual PASS).
3. **Estadísticas nacionales oficiales y microdatos internacionales:** INEC (`ENAHO`, `ECE`, `ENAMEH`, `ENIGH`), MICITT, PROSIC-UCR y microdatos ponderados `OCDE GES-AI` (`n = 71.652` en 62 países; Costa Rica `n = 1.000`, `n_eff = 251,8`).
4. **Referentes prospectivos globales:** *AI 2027* (`EXT-01`) y *AI 2040: Plan A* (`EXT-02`).

**Resultados principales reproducibles en este repositorio:**
- **28 fuentes catalogadas**, **83 registros de evidencia trazable (`EV-001`–`EV-083`)** y **21 afirmaciones auditadas (`CLM-001`–`CLM-021`)**.
- **71 indicadores globales/regionales** (`IND-001`–`IND-071`) y **52 indicadores nacionales y comparados de Costa Rica (`CR-01`–`CR-52`)** con IC 95 % y citas APA 7.
- **Matriz estructural MICMAC de 12 variables**, **5 rutas divergentes (`A`–`E`)** bajo dependencia de trayectoria (*path-dependence*), **simulador de 8 palancas**, **48 términos de glosario** y **38 referencias APA 7**.
- **Base de datos relacional SQLite (28 tablas + índice FTS5 sobre 1.628 páginas)** reconstruible en ~1 segundo.

---

## 2. Requisitos previos

- **Python 3.9 o superior** (`python3 --version`).
- **Cero dependencias externas:** todos los scripts utilizan únicamente la **biblioteca estándar de Python 3** (`csv`, `json`, `sqlite3`, `math`, `hashlib`, `pathlib`, `argparse`). No se requiere `pip install`, entornos virtuales ni conexión a Internet para replicar los resultados.
- **Git** (para clonar el repositorio) y cualquier navegador web moderno para visualizar la plataforma HTML5 offline.

---

## 3. Guía paso a paso para clonar y replicar los resultados

### Opción A — Replicación completa automática (1 comando, ~2 segundos)

```bash
# 1. Clonar el repositorio
git clone https://github.com/agmelendez/ia-2030-2040-costarica.git
cd ia-2030-2040-costarica

# 2. Ejecutar toda la tubería de datos, base SQLite, bibliografía, plataforma HTML5 y verificación
python3 reproducir_todo.py
```

Al finalizar, la suite automatizada (`verificar_reproducibilidad.py`) confirmará **`RESULTADO FINAL: PASS (39/39 verificaciones exitosas)`**.

### Opción B — Ejecución manual paso a paso (auditoría etapa por etapa)

Si desea inspeccionar cada etapa de forma independiente, ejecute los scripts en el siguiente orden desde la raíz del repositorio:

```bash
# Paso 1: Extraer y armonizar PISA 2018–2025, EF EPI 2020–2026, EAG 2026 y WEF 2023–2027
# Insumos: 02_corpus/insumos_estructurados/{pisa,ef_epi,wef}/
# Salidas: 04_analysis/extraccion_{pisa,ef_epi,eag,wef}_*.csv
python3 04_analysis/scripts/extract_new4_datasets.py

# Paso 2: Extraer PNUD AILA Costa Rica (cálculo exacto de IC 95 % Wilson) y OMPI GII 2011–2026
# Insumos: 02_corpus/insumos_estructurados/{aila,gii}/
# Salidas: 04_analysis/extraccion_{aila,gii}_*.csv
python3 04_analysis/scripts/extract_aila_gii_datasets.py

# Paso 3: Integrar los 6 acervos en catálogo (28 fuentes), matrices de temas/co-ocurrencia,
#         evidencia (EV-001..EV-083) e indicadores maestros (71 registros en CSV y JSON)
python3 04_analysis/scripts/update_corpus_matrices_new4.py

# Paso 4: Compilar los 52 indicadores de Costa Rica con IC 95 % y APA 7,
#         matriz MICMAC de 12 variables, 48 términos de glosario, 38 APA 7 y 5 escenarios
# Salidas: 04_analysis/datos_nacionales_cr_inec_micitt_prosic.csv,
#          04_analysis/prospectiva_cr_matriz_estructural_micmac.csv,
#          04_analysis/prospectiva_cr_escenarios_2030_2040.json
python3 04_analysis/scripts/build_cr_prospective_data.py

# Paso 5: Generar exportaciones bibliográficas consolidadas (BibTeX + APA 7 Markdown)
# Salidas: 02_corpus/referencias_proyecto.bib y 02_corpus/referencias_apa7.md
python3 04_analysis/scripts/build_bibliography.py

# Paso 6: Reconstruir desde cero la base relacional SQLite (28 tablas) + índice FTS5 (1.628 págs.)
# Salida: 04_analysis/corpus_ia.sqlite (excluida de Git por ser binario regenerable)
python3 04_analysis/scripts/build_sqlite_db.py

# Paso 7: Compilar la plataforma interactiva unificada HTML5 (offline-ready)
# Salidas: 06_documentos/tablero_interactivo_ia/{index.html, prospectiva_cr_2030_2040.html}
python3 04_analysis/scripts/build_prospective_article_cr.py

# Paso 8: Compilar el visor del repositorio bibliográfico (28 fuentes) y data_bundle.json
# Salidas: 06_documentos/tablero_interactivo_ia/{repositorio_bibliografico.html, data_bundle.json}
python3 04_analysis/scripts/build_dashboard.py

# Paso 9: Sincronizar las salidas HTML/JSON/datos hacia la raíz de publicación GitHub Pages
python3 04_analysis/scripts/sync_github_pages.py

# Paso 10: Ejecutar la suite de auditoría y verificación de integridad (39 pruebas)
python3 04_analysis/scripts/verificar_reproducibilidad.py
```

### Abrir la plataforma interactiva localmente

No requiere servidor obligatorio (funciona 100 % offline), pero se recomienda servirla localmente para habilitar todas las rutas compartibles (`?ruta=A` a `?ruta=E`):

```bash
python3 -m http.server 8000
# Luego abra en su navegador: http://localhost:8000/
```

---

## 4. Consultas analíticas con el motor CLI (SQLite + FTS5)

Una vez ejecutado el Paso 6 (o `reproducir_todo.py`; si la base aún no existe, el CLI la reconstruye automáticamente), puede consultar los 28 documentos, las 1.628 páginas y los 71 indicadores desde la terminal:

```bash
# Resumen general del corpus, dimensiones CAP-01..CAP-07 y tipos epistemológicos
python3 04_analysis/scripts/analizar_corpus_ia.py resumen

# Búsqueda de texto completo (FTS5) con cita exacta de documento y página PDF
python3 04_analysis/scripts/analizar_corpus_ia.py buscar "Costa Rica" --limit 8

# Filtrar indicadores por dimensión de capacidad IA, geografía o tipo epistemológico
python3 04_analysis/scripts/analizar_corpus_ia.py indicadores --geo "Costa Rica"
python3 04_analysis/scripts/analizar_corpus_ia.py indicadores --cap CAP-02

# Comparativa ALC: adopción empresarial CEPAL vs escenarios PIB 10 años del BID
python3 04_analysis/scripts/analizar_corpus_ia.py comparar-alc --pais "Costa Rica"

# Listar los 13 escenarios prospectivos del corpus o cruzar dos tópicos (puntaje >= 2)
python3 04_analysis/scripts/analizar_corpus_ia.py escenarios
python3 04_analysis/scripts/analizar_corpus_ia.py cruce T01 T03
```

---

## 5. Arquitectura del repositorio (lógica de reproducibilidad)

El repositorio sigue la secuencia modular del estándar de investigación reproducible **CIOdD-UCR / UNED** (`01_charter/` → `07_auditoria/`), manteniendo en la raíz los artefactos compilados para GitHub Pages:

```text
ia-2030-2040-costarica/
├── README.md                          # Esta guía paso a paso de reproducibilidad
├── reproducir_todo.py                 # Orquestador maestro (ejecuta los 9 pasos + verificación)
├── CITATION.cff                       # Metadatos estándar de citación académica (GitHub)
├── LICENSE / LICENSE-CC-BY-4.0.md / LICENSE-MIT.txt
├── .gitignore / .nojekyll
│
├── index.html                         # Plataforma interactiva unificada (raíz GitHub Pages)
├── prospectiva_cr_2030_2040.html      # Alias sincronizado de index.html
├── repositorio_bibliografico.html     # Visor bibliográfico interactivo de 28 fuentes
├── data_bundle.json                   # Paquete JSON consolidado del repositorio bibliográfico
├── bitacora_uso_ia.md                 # Bitácora de uso de IA (enlace directo desde la web)
├── datos/                             # 4 tablas clave de descarga rápida desde la web
│
├── 01_charter/                        # Protocolo de investigación, hipótesis y reglas de calidad
│   ├── protocolo_investigacion_y_analisis.md
│   ├── research_charter.md
│   └── research_protocol.json
│
├── 02_corpus/                         # Componentes bibliográficos, manifiesto SHA-256 e insumos
│   ├── biblioteca_conocimiento.md     # Fichas técnicas detalladas de las 28 fuentes
│   ├── corpus_catalog.csv             # Catálogo tabular completo (28 fuentes + APA 7 + SHA-256)
│   ├── corpus_manifest.json           # Manifiesto versionado de los 22 PDFs primarios
│   ├── referencias_apa7.md            # Lista bibliográfica consolidada en APA 7.ª edición
│   ├── referencias_proyecto.bib       # Exportación BibTeX (Zotero / Mendeley / LaTeX / Quarto)
│   ├── processed/                     # Capa textual extraída (pages.jsonl, documents.jsonl, quality_report.json)
│   └── insumos_estructurados/         # 12 CSV auditados y anonimizados (PISA, EF EPI, WEF, AILA, GII)
│
├── 03_evidence/                       # Taxonomía, libro de códigos y matrices verificadas
│   ├── codebook_capacidades_ia.md     # Definición de 14 tópicos y 7 dimensiones CAP-01..CAP-07
│   ├── taxonomia_modular_temas.md     # Desagregación en 28 subtemas atómicos (ST-01..ST-28)
│   ├── evidence_matrix.csv            # 83 registros de evidencia verificada (EV-001..EV-083)
│   ├── matriz_temas_topicos.csv       # Matriz 28 fuentes × 14 tópicos (escala 0–3)
│   ├── matriz_cruces_tematicos.csv    # Matriz de co-ocurrencia 14 × 14
│   ├── temas_separados_granulares.csv # Matriz granular 30 fuentes × 28 subtemas
│   ├── tabla_unificacion_temas_y_criterios.csv
│   ├── matriz_escenarios_prospectiva.csv  # 13 escenarios del corpus comparados
│   └── escenarios_alc_costa_rica.csv      # 4 ejes prospectivos ALC / Costa Rica
│
├── 04_analysis/                       # Datos procesados, análisis y scripts Python
│   ├── diccionario_datos.md           # Diccionario completo de las 25 tablas CSV y 28 tablas SQLite
│   ├── analisis_comparativo_capacidades_ia.md
│   ├── analisis_ocde_ges_ai_costa_rica_alc.md
│   ├── datos_encuestas_e_indicadores_ia.{csv,json}     # 71 indicadores maestros
│   ├── datos_nacionales_cr_inec_micitt_prosic.csv      # 52 indicadores CR con IC 95 % y APA 7
│   ├── prospectiva_cr_matriz_estructural_micmac.csv    # 12 variables MICMAC
│   ├── prospectiva_cr_analisis_morfologico.csv         # Espacio morfológico (5 rutas)
│   ├── prospectiva_cr_escenarios_2030_2040.json        # Paquete completo CR (indicadores, MICMAC, glosario, APA 7)
│   ├── extraccion_*.csv / adopcion_*.csv / escenarios_*.csv  # Tablas armonizadas por fuente
│   ├── fuentes_externas_prospectiva.json               # AI 2027 y AI 2040: Plan A
│   └── scripts/                       # 11 scripts Python 3 estándar (100 % rutas relativas)
│
├── 05_ia_registro/                    # Transparencia en el uso de IA
│   └── bitacora_uso_ia.md             # Registro cronológico + Declaración AID (Weaver, 2024)
│
├── 06_documentos/                     # Manuscritos narrativos y salidas compiladas
│   ├── articulo_prospectivo_costa_rica_2030_2040.md
│   ├── escenarios_prospectivos_alc_costa_rica_2027_2040.md
│   └── tablero_interactivo_ia/        # Artefactos HTML5/JSON compilados antes de sincronizar
│
└── 07_auditoria/                      # Auditoría científica y trazabilidad
    ├── audit_report.md                # Compuertas de calidad y semáforo final
    └── traceability_matrix.csv        # Matriz de trazabilidad (CLM-001..CLM-021 → EV-001..EV-083)
```

---

## 6. Componentes bibliográficos y gestión de referencias

Todas las referencias están sincronizadas y disponibles en múltiples formatos:

| Formato | Archivo | Uso recomendado |
|---|---|---|
| **APA 7.ª edición (lista consolidada)** | [`02_corpus/referencias_apa7.md`](02_corpus/referencias_apa7.md) | Citación directa en artículos, informes técnicos y tesis (38 refs. CR + 28 corpus + 2 externas). |
| **BibTeX (`.bib`)** | [`02_corpus/referencias_proyecto.bib`](02_corpus/referencias_proyecto.bib) | Importación directa en **Zotero**, **Mendeley**, **JabRef**, **LaTeX** y **Quarto**. |
| **Fichas analíticas completas** | [`02_corpus/biblioteca_conocimiento.md`](02_corpus/biblioteca_conocimiento.md) | Revisión de alcance, metodología, estructura por páginas y alertas de cada fuente. |
| **Catálogo tabular + SHA-256** | [`02_corpus/corpus_catalog.csv`](02_corpus/corpus_catalog.csv) y [`02_corpus/corpus_manifest.json`](02_corpus/corpus_manifest.json) | Auditoría de integridad y filtrado programático de las 28 fuentes. |
| **Visor interactivo** | [`repositorio_bibliografico.html`](repositorio_bibliografico.html) | Exploración visual sin código con filtros por eje, tema, país e indicador. |
| **Citación del repositorio** | [`CITATION.cff`](CITATION.cff) | Botón automático *"Cite this repository"* en GitHub. |

---

## 7. Procedencia de datos primarios y alertas metodológicas

### Fuentes primarias no redistribuidas por peso o licencia
Para mantener el repositorio liviano (~11 MB, 100 % texto plano auditable) y respetar licencias de terceros, no se suben a Git los archivos binarios originales pesados:
- **22 informes PDF originales:** sus hashes SHA-256 figuran en [`02_corpus/corpus_manifest.json`](02_corpus/corpus_manifest.json) y su capa textual limpia página a página en [`02_corpus/processed/pages.jsonl`](02_corpus/processed/pages.jsonl).
- **Microdatos crudos OCDE GES-AI (`GES-AI_11Dec2026.csv`, 42 MB):** disponibles públicamente vía OCDE ([`https://doi.org/10.1787/ab2795bf-en`](https://doi.org/10.1787/ab2795bf-en)); sus tablas ponderadas verificadas (con tamaño efectivo de Kish) residen en `04_analysis/extraccion_ocde_ges_ai_*.csv`.
- **Microdatos oficiales INEC (`.sav`):** disponibles en el portal público del INEC Costa Rica; las estimaciones auditadas con IC 95 % residen en `04_analysis/datos_nacionales_cr_inec_micitt_prosic.csv`.
- **Microdatos PNUD AILA Costa Rica (marzo 2026):** incluidos en `02_corpus/insumos_estructurados/aila/` tras verificar **100 % de anonimización** (`Email = anonymous`, `Name = vacío`, cumplimiento de la Ley 8968 de Costa Rica).

### Reglas metodológicas obligatorias (ver [`04_analysis/diccionario_datos.md`](04_analysis/diccionario_datos.md))
- **No mezclar tipos epistemológicos:** prevalencias de encuestas probabilísticas (`INEC`, `MICITT`, `OCDE PISA`), muestras intencionales (`PNUD AILA`, `CEPAL-ILPES`), pruebas autoseleccionadas (`EF EPI`), expectativas de grandes empleadores (`WEF`) y trayectorias prospectivas ilustrativas (`Rutas A–E`) se reportan estrictamente separadas.
- **Alertas QA preservadas:** exclusión de anomalía impresa Grado D en `EAG 2026` Tabla A2.2 mujeres 2025; ausencia de `ESCS` post-2018 y del módulo de inglés `FLA` en `PISA 2025 CR`; ruptura de captación `ENAHO 2018→2019`; no mezcla de escalas `EF EPI` (`0–100` vs `1–800`); ausencia de perfil país de Costa Rica en `WEF Future of Jobs`; y `COMPARABILIDAD = limitada` entre 2011–2017 y 2022–2026 en `OMPI GII`.

---

## 8. Transparencia en el uso de IA y auditoría

- **Bitácora cronológica y Declaración AID (Weaver, 2024):** [`05_ia_registro/bitacora_uso_ia.md`](05_ia_registro/bitacora_uso_ia.md).
- **Informe de auditoría y matriz de trazabilidad:** [`07_auditoria/audit_report.md`](07_auditoria/audit_report.md) y [`07_auditoria/traceability_matrix.csv`](07_auditoria/traceability_matrix.csv).

---

## 9. Cómo citar este proyecto

### Formato APA 7.ª edición

> Gómez Meléndez, A. (2026). *Costa Rica frente a la inteligencia artificial (2030–2040): Análisis prospectivo mixto e interactivo y repositorio bibliográfico* [Plataforma interactiva y conjunto de datos reproducibles, v3.6.0]. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica. https://agmelendez.github.io/ia-2030-2040-costarica/

### Formato BibTeX

```bibtex
@misc{gomez_melendez_2026_ia_cr,
  author       = {Gómez Meléndez, Agustín},
  title        = {{Costa Rica frente a la inteligencia artificial (2030--2040): Análisis prospectivo mixto e interactivo y repositorio bibliográfico}},
  year         = {2026},
  month        = dec,
  publisher    = {Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica},
  url          = {https://agmelendez.github.io/ia-2030-2040-costarica/},
  note         = {Repositorio reproducible: https://github.com/agmelendez/ia-2030-2040-costarica (Licencia dual CC BY 4.0 / MIT)}
}
```
