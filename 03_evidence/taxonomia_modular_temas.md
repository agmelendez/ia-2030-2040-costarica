# Taxonomía Modular de Temas Separados y Tabla de Unificación de Criterios

> **Archivos editables:** [`temas_separados_granulares.csv`](temas_separados_granulares.csv) (24 fuentes × 28 temas atómicos) · [`tabla_unificacion_temas_y_criterios.csv`](tabla_unificacion_temas_y_criterios.csv) (mapa editable de reagrupación).

## 1. Lógica de Diseño: Separar Primero, Unificar Después

Para evitar que categorías amplias oculten fenómenos distintos (por ejemplo, mezclar *Small AI* con *superinteligencia*, o *calidad estadística* con *privacidad de datos*), el corpus de **22 informes PDF + 2 referentes externos (`EXT-01` AI-2027 y `EXT-02` AI-2040)** se desagregó en **28 temas atómicos separados (`ST-01` a `ST-28`)**.

Cada tema atómico mantiene tres llaves de agrupación independientes —y una cuarta columna editable (`criterio_unificado_usuario`)— para que usted pueda unificar criterios posteriormente según el informe, capítulo o escenario que desee construir (o interactivamente en el tablero web):
- **Llave 1 (`topico_padre_T`):** vincula con la matriz `T01`–`T14`.
- **Llave 2 (`dimension_capacidad_IA`):** vincula con el Marco de Capacidades y Funcionalidades IA (`CAP-01`–`CAP-07`).
- **Llave 3 (`eje_prospectivo_sugerido`):** agrupa en 6 ejes de diseño de escenarios (*Capacidades de Modelos*, *Economía y Productividad*, *Gobernanza e Instituciones*, *Geopolítica y Poder*, *Educación y Talento*, *Sociedad y Sostenibilidad*, *Escenarios y Prospectiva*, *Territorio ALC y Costa Rica*).

## 2. Catálogo de los 28 Temas Separados (`ST-01`–`ST-28`)

| ID | Tema Separado (Atómico) | Tópico Padre | Capacidad IA | Eje Prospectivo | Fuentes ≥2 | Fuentes Eje (=3) |
|---|---|---|---|---|---:|---:|
| `ST-01` | **Agentes autónomos y delegación de tareas** | `T11` | `CAP-01` | Capacidades de Modelos | **10** | 3 |
| `ST-02` | **Modelos de razonamiento y frontera técnica** | `T11` | `CAP-01` | Capacidades de Modelos | **4** | 2 |
| `ST-03` | **Small AI, modelos locales e idiomas de bajos recursos** | `T11` | `CAP-01` | Capacidades de Modelos | **1** | 0 |
| `ST-04` | **Colapso de modelos, alucinaciones y confiabilidad técnica** | `T11` | `CAP-01` | Capacidades de Modelos | **3** | 0 |
| `ST-05` | **Productividad laboral, PTF y crecimiento del PIB** | `T02` | `CAP-02` | Economía y Productividad | **8** | 2 |
| `ST-06` | **Inversión, gasto en IA y capital de riesgo** | `T02` | `CAP-02` | Economía y Productividad | **6** | 0 |
| `ST-07` | **Exposición ocupacional, creación y desplazamiento laboral** | `T03` | `CAP-03` | Economía y Productividad | **5** | 2 |
| `ST-08` | **Salarios, participación laboral y brecha distributiva** | `T03` | `CAP-03` | Economía y Productividad | **6** | 2 |
| `ST-09` | **Reskilling, upskilling y erosión de habilidades** | `T03` | `CAP-03` | Educación y Talento | **4** | 1 |
| `ST-10` | **Brecha PyME vs grandes empresas y adopción sectorial** | `T04` | `CAP-04` | Economía y Productividad | **2** | 1 |
| `ST-11` | **Estrategia corporativa, modelo operativo y LLMOps** | `T04` | `CAP-04` | Economía y Productividad | **1** | 1 |
| `ST-12` | **Modernización estatal, servicios públicos y trámites** | `T05` | `CAP-05` | Gobernanza e Instituciones | **4** | 1 |
| `ST-13` | **IA en la sombra, protocolos y trazabilidad institucional** | `T05` | `CAP-05` | Gobernanza e Instituciones | **1** | 0 |
| `ST-14` | **Regulación basada en riesgo y marcos normativos (AI Act)** | `T06` | `CAP-05` | Gobernanza e Instituciones | **3** | 2 |
| `ST-15` | **Protección de datos personales, privacidad y explicabilidad** | `T07` | `CAP-05` | Gobernanza e Instituciones | **6** | 2 |
| `ST-16` | **Calidad estadística, metadatos e índices nacionales de IA** | `T07` | `CAP-05` | Gobernanza e Instituciones | **3** | 2 |
| `ST-17` | **Soberanía tecnológica, cadena de cómputo y geopolítica** | `T08` | `CAP-05` | Geopolítica y Poder | **9** | 4 |
| `ST-18` | **Ciberseguridad, confianza digital y desinformación** | `T08` | `CAP-07` | Geopolítica y Poder | **6** | 2 |
| `ST-19` | **Seguridad de frontera, riesgos catastróficos y alineamiento** | `T08` | `CAP-07` | Geopolítica y Poder | **5** | 3 |
| `ST-20` | **Evaluación universitaria, integridad académica y plagio IA** | `T09` | `CAP-06` | Educación y Talento | **10** | 2 |
| `ST-21` | **Transformación digital educativa, STEM y matrícula superior** | `T09` | `CAP-06` | Educación y Talento | **5** | 4 |
| `ST-22` | **Bienestar psicológico, intencionalidad y vínculos humanos** | `T10` | `CAP-07` | Sociedad y Sostenibilidad | **5** | 2 |
| `ST-23` | **Demandas ciudadanas, juventudes, derechos humanos y género** | `T10` | `CAP-07` | Sociedad y Sostenibilidad | **6** | 2 |
| `ST-24` | **Huella energética, consumo hídrico y transición climática** | `T12` | `CAP-07` | Sociedad y Sostenibilidad | **8** | 3 |
| `ST-25` | **Escenarios macroeconómicos y laborales cuantitativos** | `T01` | `CAP-02` | Escenarios y Prospectiva | **3** | 1 |
| `ST-26` | **Escenarios sociopolíticos, poder y futuros sistémicos** | `T01` | `CAP-07` | Escenarios y Prospectiva | **4** | 4 |
| `ST-27` | **Horizontes de aceleración vs pausa coordinada (2027–2040)** | `T01` | `CAP-01` | Escenarios y Prospectiva | **7** | 3 |
| `ST-28` | **Informalidad, brechas estructurales ALC y posicionamiento Costa Rica** | `T14` | `CAP-02` | Territorio ALC y Costa Rica | **5** | 4 |