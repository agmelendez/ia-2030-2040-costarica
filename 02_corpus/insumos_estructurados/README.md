# Insumos Estructurados Reproducibles (`02_corpus/insumos_estructurados/`)

Esta carpeta almacena únicamente los **12 archivos CSV tabulares livianos (~628 KB en total)** requeridos para ejecutar de principio a fin los scripts de extracción (`extract_new4_datasets.py` y `extract_aila_gii_datasets.py`) tras clonar el repositorio sin depender de archivos binarios pesados (`.pdf`, `.sav`, `.dta`) ni rutas locales.

## Inventario y procedencia

| Subcarpeta | Archivos | Fuente institucional / procesamiento | Nota de privacidad y calidad |
|---|---|---|---|
| `pisa/` | `PISA01_cobertura.csv`, `PISA02_medias.csv`, `PISA03_niveles.csv` | OCDE PISA 2018–2025 (microdatos auditados BRR-Fay 80 réplicas, 10 valores plausibles; CIOdD-UCR, 2026). | Tablas agregadas oficiales y auditadas (`45/45` medias PASS). Sin datos personales. |
| `ef_epi/` | `fact_pais_anio.csv`, `fact_habilidades_anio.csv` | EF English Proficiency Index 2011–2026 (`ef_epi_db`, escala homogénea `1–800` para `2020–2026`). | Datos agregados por país y año. Sin datos personales. |
| `wef/` | `habilidades_2027_global_ALC.csv` | Foro Económico Mundial (*The Future of Jobs Report 2027*, perfil ALC y Global). | Datos agregados de encuesta a grandes empleadores. Sin datos personales. |
| `aila/` | `AILA Costa Rica Encuesta a Expertos.csv`, `AILA Costa Rica Encuesta a Partes Interesadas.csv` | PNUD *Artificial Intelligence Landscape Assessment (AILA)* Costa Rica (marzo 2026; `n=36` expertos y `n=45` partes interesadas). | **Verificado 100 % anonimizado** (columna `Email = anonymous`, `Name = vacío`, cumplimiento Ley 8968 de Costa Rica). Muestra intencional no probabilística. |
| `gii/` | `gii_comparativo.csv`, `pilares_2020_2026.csv`, `cr_perfiles_2021_2026.csv`, `subidx.csv` | OMPI / WIPO *Global Innovation Index* 2011–2026 (auditoría longitudinal CIOdD-UCR v2.1, `33/33` cotejo visual PASS). | Datos agregados por economía y edición. `COMPARABILIDAD = limitada` entre 2011–2017 y 2022–2026 por quiebre 2022. |

> **Nota sobre fuentes primarias pesadas no redistribuidas:** Los 22 informes PDF originales (cuyos hashes SHA-256 figuran en `02_corpus/corpus_manifest.json` y cuyo texto limpio por página está en `02_corpus/processed/pages.jsonl`), las bases SPSS de INEC (`ENAHO`, `ECE`, `ENAMEH`, `ENIGH`) y los microdatos crudos OCDE GES-AI (`GES-AI_11Dec2026.csv`, 42 MB, DOI `https://doi.org/10.1787/ab2795bf-en`) no se redistribuyen en Git por volumen o licencia; sus tablas procesadas verificadas se encuentran en `04_analysis/`.
