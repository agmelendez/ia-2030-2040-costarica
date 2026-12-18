#!/usr/bin/env python3
"""
Compila el paquete verificado de evidencia nacional y comparada de Costa Rica (52 indicadores) con:
- Intervalos de confianza al 95 % (IC 95 %) exactos para todas las encuestas con microdatos/reporte oficial.
- Integración completa de los 6 acervos estructurados: OCDE PISA 2018-2025, OCDE Education at a Glance 2026,
  EF English Proficiency Index (EF EPI) 2011-2026, Foro Económico Mundial (WEF) Future of Jobs 2023-2027,
  PNUD AILA Costa Rica 2026 y OMPI Global Innovation Index (GII) 2011-2026.
- Nombres completos de centros, instituciones, informes y laboratorios de IA en formato APA 7.ª ed.
- Etiquetas humanas legibles para las 12 variables estructurales MICMAC (sin códigos crípticos V01-V12 ni D1-A).
- Glosario interactivo completo (48 términos) y 38 referencias bibliográficas APA 7.
- Metadatos de autoría intelectual, filiación y doble licenciamiento (CC BY 4.0 + Licencia MIT).

Autoría intelectual y dirección científica:
  Agustín Gómez Meléndez
  Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica (UCR)
"""

import csv
import json
import os
import sqlite3
from pathlib import Path

BASE = str(Path(__file__).resolve().parent.parent.parent)
AN_DIR = os.path.join(BASE, "04_analysis")
DB_PATH = os.path.join(AN_DIR, "corpus_ia.sqlite")

# ==============================================================================
# 1. INDICADORES NACIONALES Y COMPARADOS VERIFICADOS (52 indicadores con IC 95 % y APA 7)
# ==============================================================================
CR_INDICATORS = [
    # --- A. ACCESO Y EQUIPAMIENTO DIGITAL ---
    {
        "id": "CR-01", "dimension": "Acceso y Equipamiento", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Hogares con servicio de Internet", "valor": 87.30, "unidad": "%",
        "periodo": "Julio de 2025", "valor_previo": 86.36, "periodo_previo": "Julio de 2019 (tramo post-ruptura)",
        "ic95": "IC 95 %: [86,5 %; 88,1 %] (EE = 0,41 pp; n = 10.588 hogares; factor de inflación k = 1,25)",
        "ee_ic": "IC 95 %: [86,5 %; 88,1 %] (EE = 0,41; n = 10.588; k = 1,25)",
        "brecha_clave": "Quintil V: 96,4 % frente a Quintil I: 75,4 % (−21,0 pp); Zona urbana: 89,3 % frente a Zona rural: 82,0 %",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Nacional de Hogares (ENAHO), julio de 2025; procesamiento auditado del Centro de Investigación Observatorio del Desarrollo de la Universidad de Costa Rica (2026).",
        "cita_apa7": "Instituto Nacional de Estadística y Censos [INEC]. (2025). Encuesta Nacional de Hogares (ENAHO), julio 2025 [Base de microdatos; procesamiento auditado del Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica, 2026].",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "Ruptura de captación 2018→2019 (+13,2 pp al incorporarse el Módulo N TIC); debe analizarse por segmentos 2016–2018 y 2019–2025."
    },
    {
        "id": "CR-02", "dimension": "Acceso y Equipamiento", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Hogares con computadora (portátil o de escritorio)", "valor": 43.84, "unidad": "%",
        "periodo": "Julio de 2025", "valor_previo": 46.40, "periodo_previo": "Julio de 2016",
        "ic95": "IC 95 %: [42,6 %; 45,0 %] (EE = 0,61 pp; n = 10.588 hogares; k = 1,25)",
        "ee_ic": "IC 95 %: [42,6 %; 45,0 %] (EE = 0,61; n = 10.588; k = 1,25)",
        "brecha_clave": "Quintil V: 77,3 % frente a Quintil I: 16,2 % (brecha de 61,1 pp); Zona urbana: 50,0 % frente a Zona rural: 27,7 %",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Nacional de Hogares (ENAHO), julio de 2025; procesamiento auditado del Centro de Investigación Observatorio del Desarrollo de la Universidad de Costa Rica (2026).",
        "cita_apa7": "Instituto Nacional de Estadística y Censos [INEC]. (2025). Encuesta Nacional de Hogares (ENAHO), julio 2025 [Procesamiento auditado del Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica, 2026].",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "Excluye tableta según convención oficial del Cuadro 34 del INEC; tenencia estancada o en retroceso durante nueve años."
    },
    {
        "id": "CR-03", "dimension": "Acceso y Equipamiento", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Hogares con Internet sin computadora ni tableta (conectividad solo móvil o sin equipo productivo)", "valor": 42.07, "unidad": "%",
        "periodo": "Julio de 2025", "valor_previo": 20.18, "periodo_previo": "Julio de 2016",
        "ic95": "IC 95 %: [40,9 %; 43,3 %] (EE = 0,61 pp; n = 10.588 hogares; k = 1,25)",
        "ee_ic": "IC 95 %: [40,9 %; 43,3 %] (EE = 0,61; n = 10.588; k = 1,25)",
        "brecha_clave": "Quintil I: 57,7 % frente a Quintil V: 17,7 %; Zona rural: 53,4 % frente a Zona urbana: 37,7 %",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Nacional de Hogares (ENAHO), julio de 2025; procesamiento del Centro de Investigación Observatorio del Desarrollo de la Universidad de Costa Rica (2026).",
        "cita_apa7": "Gómez Meléndez, A. (2026a). Brecha digital en Costa Rica: Acceso, equipamiento y uso de tecnologías de información y comunicación en hogares y personas, 2016–2025. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "La expansión del acceso a Internet entre 2016 y 2025 se concentró casi exclusivamente en hogares sin equipo de cómputo."
    },
    {
        "id": "CR-04", "dimension": "Acceso y Equipamiento", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Personas de 5 años o más que usan computadora", "valor": 35.81, "unidad": "%",
        "periodo": "Julio de 2025", "valor_previo": 43.94, "periodo_previo": "Julio de 2016",
        "ic95": "IC 95 %: [34,8 %; 36,8 %] (EE = 0,51 pp; n = 28.899 personas)",
        "ee_ic": "IC 95 %: [34,8 %; 36,8 %] (EE = 0,51; n = 28.899)",
        "brecha_clave": "Quintil V: 72,1 % frente a Quintil I: 14,0 % (brecha de 58,1 pp); Zona rural: 22,4 % frente a Zona urbana: 40,9 %",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Nacional de Hogares (ENAHO), julio de 2025.",
        "cita_apa7": "Instituto Nacional de Estadística y Censos [INEC]. (2025). Encuesta Nacional de Hogares (ENAHO), julio 2025 [Procesamiento auditado del Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica, 2026].",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "Frente a 90,0 % (IC 95 %: [89,4 %; 90,5 %]) que usa Internet y 92,3 % que usa teléfono celular, el uso de computadora cayó 8,1 pp desde 2016."
    },
    {
        "id": "CR-05", "dimension": "Acceso y Equipamiento", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Hogares conectados que dependen exclusivamente de conexión móvil (tarjeta SIM sin conexión fija)", "valor": 16.35, "unidad": "%",
        "periodo": "Julio de 2025", "valor_previo": 16.85, "periodo_previo": "Julio de 2023",
        "ic95": "IC 95 %: [15,4 %; 17,3 %] (EE = 0,48 pp; n = 9.165 hogares conectados)",
        "ee_ic": "IC 95 %: [15,4 %; 17,3 %] (EE = 0,48; n = 9.165)",
        "brecha_clave": "Quintil I: 29,6 % frente a Quintil V: 5,7 %; Zona rural: 28,7 % frente a Urbana: 12,0 %; Región Huetar Norte: 32,8 %",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Nacional de Hogares (ENAHO), julio de 2025.",
        "cita_apa7": "Gómez Meléndez, A. (2026a). Brecha digital en Costa Rica: Acceso, equipamiento y uso de TIC en hogares y personas, 2016–2025. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "Serie disponible únicamente desde 2023 por cambio a pregunta de respuesta múltiple sobre tecnología de conexión."
    },
    {
        "id": "CR-06", "dimension": "Acceso y Equipamiento", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Hogares sin Internet que señalan el costo elevado como razón principal", "valor": 42.59, "unidad": "%",
        "periodo": "Julio de 2025", "valor_previo": 40.27, "periodo_previo": "Julio de 2024",
        "ic95": "IC 95 %: [39,3 %; 46,0 %] (EE = 1,72 pp; n = 1.400 hogares sin Internet)",
        "ee_ic": "IC 95 %: [39,3 %; 46,0 %] (EE = 1,72; n = 1.400)",
        "brecha_clave": "Quintil I: 52,3 % frente a Quintil V: 15,9 %; falta de cobertura en la zona representa únicamente 4,3 % (IC 95 %: [3,1 %; 5,8 %])",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Nacional de Hogares (ENAHO), julio de 2025 (base compendio corregida del Centro de Investigación Observatorio del Desarrollo, UCR).",
        "cita_apa7": "Instituto Nacional de Estadística y Censos [INEC]. (2025). Encuesta Nacional de Hogares (ENAHO), julio 2025 [Serie corregida de motivos de desconexión, Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica, 2026].",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "No comparable con 2018–2022 por eliminación de la categoría «No lo necesitan» en 2023; incorpora corrección de recodificación del código de respuesta «No saben cómo utilizarlo»."
    },
    {
        "id": "CR-07", "dimension": "Acceso y Equipamiento", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Hogares sin Internet cuya razón principal es «No saben cómo utilizarlo»", "valor": 18.76, "unidad": "%",
        "periodo": "Julio de 2025", "valor_previo": 21.19, "periodo_previo": "Julio de 2024",
        "ic95": "IC 95 %: [16,2 %; 21,6 %] (EE = 1,37 pp; n = 1.400 hogares sin Internet)",
        "ee_ic": "IC 95 %: [16,2 %; 21,6 %] (EE = 1,37; n = 1.400)",
        "brecha_clave": "Zona urbana: 19,9 % frente a Zona rural: 17,1 %; Quintil I: 17,6 %",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Nacional de Hogares (ENAHO), julio de 2025 (serie corregida).",
        "cita_apa7": "Instituto Nacional de Estadística y Censos [INEC]. (2025). Encuesta Nacional de Hogares (ENAHO), julio 2025 [Serie corregida del Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica, 2026].",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "Cifra oficial verificada tras corregir la exclusión involuntaria de la categoría en versiones preliminares."
    },

    # --- B. HABILIDADES DIGITALES, ALFABETIZACIÓN EN IA Y PERCEPCIÓN ---
    {
        "id": "CR-08", "dimension": "Habilidades y Alfabetización", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Escala nacional de habilidades computacionales (0 a 100 puntos)", "valor": 22.90, "unidad": "puntos (0–100)",
        "periodo": "2025 (publicado en 2026)", "valor_previo": 24.90, "periodo_previo": "2024 (17,4 en 2018)",
        "ic95": "IC 95 %: [20,4; 25,5] (Central: 25,9 [22,1; 29,8] frente a Brunca: 15,1 [11,8; 18,4]; Hombres: 27,9 [23,2; 32,6] frente a Mujeres: 18,4 [15,9; 21,0])",
        "ee_ic": "IC 95 %: [20,4; 25,5] (Cuadro 4, MICITT 2026)",
        "brecha_clave": "Ingresos ≥₡1,5 millones: 53,9 frente a <₡500 mil: 15,5; Universitaria: 42,4 frente a Sin educación formal: 1,6; 25–34 años: 36,0 [30,1; 41,8] frente a 75+: 2,4",
        "fuente": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones (MICITT), Habilidades computacionales en Costa Rica: Resultados 2025 (2026).",
        "cita_apa7": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2026b). Habilidades computacionales en Costa Rica: Resultados 2025 (ISBN 978-9930-651-10-0). MICITT.",
        "tipo_dato": "Dato observado (encuesta probabilística compleja)",
        "advertencia": "Batería de 15 actividades en los últimos 12 meses; los hombres superan a las mujeres en las 15 actividades evaluadas."
    },
    {
        "id": "CR-09", "dimension": "Habilidades y Alfabetización", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Población que escribe código en un lenguaje de programación", "valor": 7.50, "unidad": "%",
        "periodo": "2025 (publicado en 2026)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Estimación puntual publicada en Gráficos 1–2 (el informe MICITT no publica IC por ítem individual; escala agregada con IC 95 % [20,4; 25,5])",
        "ee_ic": "Sin IC publicado por ítem individual (MICITT 2026, Gráficos 1–2)",
        "brecha_clave": "Hombres: 12,1 % frente a Mujeres: 3,3 % (razón 3,7×); funciones avanzadas en hoja de cálculo: 18,8 %; envío de correo con adjuntos: 41,9 %",
        "fuente": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones (MICITT), Habilidades computacionales en Costa Rica: Resultados 2025 (2026).",
        "cita_apa7": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2026b). Habilidades computacionales en Costa Rica: Resultados 2025. MICITT.",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "Evidencia una base reducida de talento técnico avanzado para auditar, adaptar o desarrollar sistemas de inteligencia artificial."
    },
    {
        "id": "CR-10", "dimension": "Habilidades y Alfabetización", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Escala de uso de Internet para Productividad frente a Interacción social (0 a 100)", "valor": 37.40, "unidad": "puntos (0–100)",
        "periodo": "2025 (publicado en 2026)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Media = 37,4 (DE = 28,5); Índice global de uso = 43,0 (DE = 24,5; diferencias regionales significativas: F de Wald = 6,551, p < 0,001)",
        "ee_ic": "DE = 28,5; Índice global = 43,0 (DE = 24,5; F = 6,551, p < 0,001)",
        "brecha_clave": "Interacción social: 70,9 frente a Productividad: 37,4 frente a Habilitación ciudadana: 25,2; Región Central: 41,8 frente a Región Brunca: 23,7",
        "fuente": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones (MICITT), Usos de Internet en Costa Rica: Informe 2025 (2026).",
        "cita_apa7": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2026c). Usos de Internet en Costa Rica: Informe 2025 (ISBN 978-9930-651-08-7). MICITT.",
        "tipo_dato": "Dato observado (encuesta probabilística compleja)",
        "advertencia": "No es estrictamente comparable con 2018–2024 debido a la reformulación del cuestionario de 33 a 25 actividades en 2025."
    },
    {
        "id": "CR-11", "dimension": "Habilidades y Alfabetización", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Población adulta (18+ años) en el perfil de «Usuario intensivo» de Internet", "valor": 38.50, "unidad": "%",
        "periodo": "2025 (publicado en 2026)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Análisis de conglomerados K-medias (población 18+ años): 38,5 % intensivo, 31,6 % informativo-social y 30,0 % uso mínimo (sin IC publicado por clúster)",
        "ee_ic": "Conglomerados K-medias sobre 5 escalas (sin IC publicado por clúster)",
        "brecha_clave": "Región Central: 44,2 % frente a Región Brunca: 20,3 % (donde 55,1 % es de uso mínimo); Universitaria: 67,3 % frente a Primaria: 20,6 %",
        "fuente": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones (MICITT), Usos de Internet en Costa Rica: Informe 2025 (2026).",
        "cita_apa7": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2026c). Usos de Internet en Costa Rica: Informe 2025. MICITT.",
        "tipo_dato": "Dato observado (análisis de conglomerados)",
        "advertencia": "El 61,6 % de las personas adultas se ubica en perfiles de uso mínimo o meramente informativo-social."
    },
    {
        "id": "CR-12", "dimension": "Habilidades y Alfabetización", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Población (15+ años) que declara «poco o nada» de conocimiento sobre IA (encuesta presencial)", "valor": 68.80, "unidad": "%",
        "periodo": "2024 (publicado en 2025)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Encuesta nacional presencial en hogares bajo Manual de Antigua (RICYT); el informe publicado reporta porcentajes puntuales sin IC explícito",
        "ee_ic": "Encuesta presencial en hogares (sin IC publicado en informe MICITT 2025)",
        "brecha_clave": "Mujeres: 75,3 % frente a Hombres: 62,2 %; solo 7,1 % declara conocimiento «mucho» (6,2 %) o «experto» (0,9 %)",
        "fuente": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones (MICITT), Percepción social de la ciencia y la tecnología en Costa Rica 2024 (2025), Capítulo 8.",
        "cita_apa7": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2025b). Percepción social de la ciencia y la tecnología en Costa Rica 2024 (Cap. 8, pp. 73–80). MICITT.",
        "tipo_dato": "Dato observado (encuesta presencial en hogares)",
        "advertencia": "A diferencia del panel en línea de la OCDE, esta encuesta presencial refleja la brecha real de alfabetización en toda la población."
    },
    {
        "id": "CR-13", "dimension": "Percepción y Gobernanza", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Disposición ciudadana a usar productos con IA en la vida diaria (encuesta presencial)", "valor": 33.70, "unidad": "%",
        "periodo": "2024 (publicado en 2025)", "valor_previo": None, "periodo_previo": "",
        "ic95": "42,2 % en desacuerdo; 53,6 % no se siente protegido en privacidad; 63,5 % teme pérdida laboral (porcentajes puntuales publicados sin IC)",
        "ee_ic": "Encuesta presencial en hogares (sin IC publicado en informe MICITT 2025)",
        "brecha_clave": "73,0 % respalda enseñar IA desde temprana edad; confianza en regulación del MICITT: 38,0 %; confianza en ética del sector privado: 32,2 %",
        "fuente": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones (MICITT), Percepción social de la ciencia y la tecnología en Costa Rica 2024 (2025), Cuadros 8.5–8.8.",
        "cita_apa7": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2025b). Percepción social de la ciencia y la tecnología en Costa Rica 2024. MICITT.",
        "tipo_dato": "Dato observado (encuesta presencial en hogares)",
        "advertencia": "La baja confianza en privacidad y regulación frena la adopción ciudadana confiable en servicios públicos y financieros."
    },

    # --- C. USO INDIVIDUAL FRENTE A ADOPCIÓN PRODUCTIVA ---
    {
        "id": "CR-14", "dimension": "Uso frente a Adopción", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Uso individual de inteligencia artificial generativa alguna vez (panel en línea)", "valor": 79.80, "unidad": "%",
        "periodo": "Diciembre de 2026", "valor_previo": None, "periodo_previo": "",
        "ic95": "IC 95 %: [74,4 %; 84,3 %] (cálculo Wilson ajustado por tamaño efectivo de Kish n_eff = 251,8; muestra n = 1.000; #1 de 10 países de América Latina)",
        "ee_ic": "IC 95 %: [74,4 %; 84,3 %] (n = 1.000; n_eff Kish = 251,8)",
        "brecha_clave": "Costa Rica: 79,8 % frente a América Latina: 69,8 % y OCDE: 69,4 %; jóvenes 18–24 años: 86,1 % de uso general pero solo 38,1 % uso laboral",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), Global Economic Survey on Artificial Intelligence (GES-AI), microdatos ponderados de diciembre de 2026.",
        "cita_apa7": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026b). Global Economic Survey on Artificial Intelligence (GES-AI) [Microdatos y libro de códigos ECO/CPE/WP1(2026)17]. https://doi.org/10.1787/ab2795bf-en",
        "tipo_dato": "Dato observado (encuesta ponderada en panel en línea)",
        "advertencia": "Panel en línea sobrerrepresenta población conectada (96,5 % con Internet en hogar); mide prueba/uso individual, no adopción organizacional."
    },
    {
        "id": "CR-15", "dimension": "Uso frente a Adopción", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Uso de inteligencia artificial en el trabajo entre personas ocupadas", "valor": 53.20, "unidad": "%",
        "periodo": "Diciembre de 2026", "valor_previo": None, "periodo_previo": "",
        "ic95": "IC 95 %: [46,5 %; 59,8 %] (cálculo Wilson ajustado por Kish n_eff = 214,3; submuestra ocupada n = 583)",
        "ee_ic": "IC 95 %: [46,5 %; 59,8 %] (n = 583 ocupados; n_eff = 214,3)",
        "brecha_clave": "Restricción del empleador apenas 7,2 % (IC 95 %: [4,2 %; 12,0 %]) frente a OCDE 12,2 %: confirma fenómeno masivo de «IA en la sombra»",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), Global Economic Survey on Artificial Intelligence (GES-AI), diciembre de 2026.",
        "cita_apa7": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026b). Global Economic Survey on Artificial Intelligence (GES-AI). https://doi.org/10.1787/ab2795bf-en",
        "tipo_dato": "Dato observado (encuesta ponderada en panel en línea)",
        "advertencia": "El uso informal con cuentas personales en el puesto laboral no implica integración corporativa ni gobernanza de datos."
    },
    {
        "id": "CR-16", "dimension": "Uso frente a Adopción", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Principal barrera laboral reportada: falta de capacitación en IA", "valor": 37.30, "unidad": "%",
        "periodo": "Diciembre de 2026", "valor_previo": None, "periodo_previo": "",
        "ic95": "IC 95 %: [30,4 %; 44,7 %] (Kish n_eff = 173,1; n = 434 personas trabajadoras usuarias de IA; +15,4 pp por encima del promedio OCDE de 21,8 %)",
        "ee_ic": "IC 95 %: [30,4 %; 44,7 %] (n = 434; n_eff = 173,1; +15,4 pp sobre OCDE)",
        "brecha_clave": "Seguida de sesgo o manipulación (29,0 %, IC 95 %: [22,8 %; 36,2 %]) y privacidad de datos (26,9 %, IC 95 %: [20,8 %; 34,0 %])",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), Global Economic Survey on Artificial Intelligence (GES-AI), diciembre de 2026.",
        "cita_apa7": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026b). Global Economic Survey on Artificial Intelligence (GES-AI). https://doi.org/10.1787/ab2795bf-en",
        "tipo_dato": "Dato observado (encuesta ponderada en panel en línea)",
        "advertencia": "Incluso dentro de la población ya conectada y usuaria, la brecha formativa excede ampliamente el estándar de los países de la OCDE."
    },
    {
        "id": "CR-17", "dimension": "Uso frente a Adopción", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Difusión poblacional estimada de herramientas de IA en Costa Rica", "valor": 29.70, "unidad": "%",
        "periodo": "Segundo trimestre de 2026", "valor_previo": 25.10, "periodo_previo": "Primer semestre de 2025",
        "ic95": "Métrica agregada de telemetría de plataforma (#1 de 16 países de América Latina; #32 de 147 países del mundo; sin IC publicado)",
        "ee_ic": "Telemetría global agregada (sin IC publicado; #1 ALC, #32/147 global)",
        "brecha_clave": "Supera a Colombia (25,9 %), Uruguay (25,7 %), Chile (24,0 %), México (21,4 %) y Brasil (20,2 %); cerca de Estados Unidos (33,0 %)",
        "fuente": "Microsoft, AI Diffusion Report (Q2 2026), procesado en el estudio multiplataforma del Centro de Investigación Observatorio del Desarrollo de la Universidad de Costa Rica (2026).",
        "cita_apa7": "Microsoft. (2026). Microsoft AI Diffusion Report: Q2 2026 Update [Conjunto de datos]. GitHub / Microsoft Research.",
        "tipo_dato": "Dato observado (telemetría agregada de plataforma)",
        "advertencia": "Refleja liderazgo en difusión individual y experimentación, pero no distingue uso productivo de uso recreativo."
    },
    {
        "id": "CR-18", "dimension": "Uso frente a Adopción", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Proporción de mensajes con fines laborales en ChatGPT en Costa Rica", "valor": 31.77, "unidad": "%",
        "periodo": "Tercer trimestre de 2026 (jul.–sep.)", "valor_previo": 43.80, "periodo_previo": "Segundo semestre de 2024 (jul.–dic.)",
        "ic95": "Telemetría poblacional agregada de OpenAI Signals v3.0 (sin IC publicado; puesto per cápita de Costa Rica pasó de #66 en 2025-T1 a #56 en 2026-T3)",
        "ee_ic": "Telemetría de plataforma OpenAI Signals v3.0 (sin IC publicado)",
        "brecha_clave": "Caída de −12,0 pp en peso laboral: el 68,2 % del uso en 2026 es no laboral; 61,2 % corresponde a edades 18–34 años y 54,8 % a nombres típicamente femeninos",
        "fuente": "OpenAI, OpenAI Signals v3.0 (2024–2026), analizado en el Informe Técnico de Uso Multiplataforma del Centro de Investigación Observatorio del Desarrollo de la Universidad de Costa Rica (2026).",
        "cita_apa7": "OpenAI. (2026). OpenAI Signals v3.0: Country-level usage indicators [Conjunto de datos]. OpenAI Economic Research.",
        "tipo_dato": "Dato observado (telemetría agregada de plataforma)",
        "advertencia": "Evidencia directa de que el crecimiento acelerado del consumo de IA generativa en Costa Rica se desplaza hacia usos personales o cotidianos."
    },
    {
        "id": "CR-19", "dimension": "Uso frente a Adopción", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Adopción empresarial efectiva de inteligencia artificial en Costa Rica", "valor": 10.30, "unidad": "%",
        "periodo": "2025", "valor_previo": None, "periodo_previo": "",
        "ic95": "Estimación nacional basada en huella tecnológica web empresarial (CEPAL, Cuadro A1.1; 7.º de 17 países de América Latina; sin IC publicado)",
        "ee_ic": "Estimación comparada de huella empresarial (CEPAL 2025, sin IC publicado)",
        "brecha_clave": "Empresas pequeñas: 8,1 % frente a Medianas: 15,2 % y Grandes: 33,0 % (razón 4,1×); Sector TIC: 38,8 % frente a Construcción: 4,8 %",
        "fuente": "Comisión Económica para América Latina y el Caribe (CEPAL), Panorama Digital / Adopción de IA en empresas de América Latina (2025), Cuadro A1.1.",
        "cita_apa7": "Comisión Económica para América Latina y el Caribe [CEPAL]. (2025). Inteligencia artificial y transformación productiva en América Latina y el Caribe (Cuadro A1.1, p. 74). Naciones Unidas.",
        "tipo_dato": "Estimación empresarial comparada",
        "advertencia": "Contraste de 7,7× frente al 79,8 % de uso individual (OCDE GES-AI): evidencia central de que usar IA no equivale a adoptarla productivamente."
    },
    {
        "id": "CR-20", "dimension": "Percepción y Gobernanza", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Uso de inteligencia artificial en prospectiva y planificación pública en Costa Rica", "valor": 33.30, "unidad": "%",
        "periodo": "2025", "valor_previo": None, "periodo_previo": "",
        "ic95": "IC 95 %: [20,2 %; 49,7 %] (n = 36 personas/instituciones respondientes; por debajo de la media de América Latina de 41,8 %)",
        "ee_ic": "IC 95 %: [20,2 %; 49,7 %] (n = 36; muestra no probabilística regional)",
        "brecha_clave": "En América Latina y el Caribe, 54,5 % de entidades carece de protocolos de IA, solo 9,0 % documenta prompts y apenas 11,1 % alcanza nivel analítico avanzado",
        "fuente": "Comisión Económica para América Latina y el Caribe — Instituto Latinoamericano y del Caribe de Planificación Económica y Social (CEPAL-ILPES), Prospectiva e Inteligencia Artificial en ALC (2025).",
        "cita_apa7": "Comisión Económica para América Latina y el Caribe [CEPAL-ILPES]. (2025). La inteligencia artificial en la prospectiva y la planificación pública en América Latina y el Caribe (Cuadros 6, 25 y 27). Naciones Unidas.",
        "tipo_dato": "Dato observado (encuesta institucional no probabilística)",
        "advertencia": "Muestra acotada (n = 36) con intervalo de confianza amplio; sugiere rezago de institucionalización pública frente a la media regional."
    },

    # --- D. MERCADO LABORAL Y EXPOSICIÓN OCUPACIONAL A IA ---
    {
        "id": "CR-21", "dimension": "Mercado Laboral y Exposición IA", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Población ocupada en subgrupos de alta concentración de uso de Claude (índice IRCU-C ≥ 1)", "valor": 24.07, "unidad": "%",
        "periodo": "Trimestres I–III de 2026 (promedio)", "valor_previo": 21.29, "periodo_previo": "Trimestres I–III de 2024",
        "ic95": "IC 95 %: [22,2 %; 26,3 %] (EE = 1,09 pp por bootstrap sincronizado de Rao-Wu; 525.413 personas ocupadas)",
        "ee_ic": "IC 95 %: [22,2 %; 26,3 %] (EE = 1,09; bootstrap Rao-Wu sincronizado)",
        "brecha_clave": "Equivalente OpenAI (IRCU-O): 27,5 % (IC 95 %: [25,3 %; 30,0 %]); Microsoft (IRCU-M): 24,0 % (IC 95 %: [21,9 %; 26,3 %]); concordancia ρ = 0,79; Quintil V es 11,6× Quintil I (ENIGH 2024)",
        "fuente": "Gómez Meléndez, A. (2026), Informe de Síntesis Técnica: Concentración ocupacional, estructura del empleo y efectos tempranos de la IA generativa en Costa Rica (2019–2026), CIOdD-UCR, con INEC ECE, Anthropic Economic Index, OpenAI Signals y Microsoft.",
        "cita_apa7": "Gómez Meléndez, A. (2026c). Informe de síntesis técnica: Concentración ocupacional, estructura del empleo y evaluación de efectos tempranos de la inteligencia artificial generativa en Costa Rica (2019–2026). Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Estimación de diseño muestral complejo",
        "advertencia": "Mide concentración relativa de tareas en uso observado, NO sustitución causal de empleos; 120.949 ocupados en grupos expuestos (17,7 %) carecían de computadora en su hogar."
    },
    {
        "id": "CR-22", "dimension": "Mercado Laboral y Exposición IA", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Efecto diferencial temprano en empleo juvenil (22–25 años) en ocupaciones más expuestas (estimador triple diferencia)", "valor": -1.47, "unidad": "pp/año",
        "periodo": "2022–2026 (31 trimestres ECE: 2019-T1 a 2026-T3)", "valor_previo": None, "periodo_previo": "",
        "ic95": "IC 95 %: [−14,0; +9,7] pp/año (EE = 6,26; p = 0,814; Efecto Mínimo Detectable = 14,4 pp/año, superior al umbral de 6 pp)",
        "ee_ic": "IC 95 %: [−14,0; +9,7] (EE = 6,26; p = 0,814; EMD = 14,4 pp/año)",
        "brecha_clave": "Resultado estadísticamente inconcluso por baja potencia muestral de la ECE: no permite confirmar ni descartar un desplazamiento de la magnitud reportada en EE. UU. (−3,8 % a −5,8 % anual)",
        "fuente": "Gómez Meléndez, A. (2026), réplica del Stanford Canaries Dashboard con Encuesta Continua de Empleo (INEC) y puntaje de exposición de Eloundou et al. (2024), Centro de Investigación Observatorio del Desarrollo, UCR.",
        "cita_apa7": "Gómez Meléndez, A. (2026c). Nota técnica: Evaluación de efectos tempranos de la IA generativa en el empleo juvenil de Costa Rica (2019–2026). Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Estimación cuasiexperimental (triple diferencia)",
        "advertencia": "La ausencia de significancia estadística no demuestra ausencia de riesgo laboral hacia 2030, sino falta de potencia para efectos moderados."
    },
    {
        "id": "CR-23", "dimension": "Mercado Laboral y Exposición IA", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Tasa de empleo informal en Costa Rica", "valor": 36.70, "unidad": "%",
        "periodo": "Tercer trimestre de 2026 (III-2026)", "valor_previo": 37.80, "periodo_previo": "Cuarto trimestre de 2025",
        "ic95": "810.770 personas informales de 2.210.329 ocupados; tasa de desempleo = 6,5 % (aumento significativo reportado por el INEC desde 5,7 % en III-2025)",
        "ee_ic": "Cifra oficial INEC (publicación 5 nov. 2026; estable desde 2025)",
        "brecha_clave": "Trabajadores independientes: 82,0 % informal frente a Dependientes: 22,1 %; Hombres: 37,6 % frente a Mujeres: 35,1 %",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Continua de Empleo (ECE), III trimestre de 2026 (publicación del 5 de noviembre de 2026).",
        "cita_apa7": "Instituto Nacional de Estadística y Censos [INEC]. (2026a). Encuesta Continua de Empleo (ECE): Resultados del III trimestre de 2026. INEC Costa Rica.",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "No debe mezclarse con la tasa armonizada del Banco Interamericano de Desarrollo 2018–2022 (24,93 %), que emplea distinta definición y período."
    },
    {
        "id": "CR-24", "dimension": "Mercado Laboral y Exposición IA", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Personas asalariadas que teletrabajan", "valor": 9.55, "unidad": "%",
        "periodo": "Tercer trimestre de 2026 (III-2026)", "valor_previo": 9.64, "periodo_previo": "Segundo trimestre de 2023",
        "ic95": "IC 95 % aproximado: [7,0 %; 12,1 %] (158.524 asalariados; EE variación interanual = 1,32 pp; cambio +0,79 pp no significativo, p = 0,551)",
        "ee_ic": "EE = 1,32 pp; variación interanual +0,79 pp (p = 0,551, no significativa)",
        "brecha_clave": "Estancado alrededor de 9 %–10 % de las personas asalariadas desde 2023; concentrado en empleo formal urbano calificado",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Continua de Empleo (ECE), Módulo J de teletrabajo (procesamiento CIOdD-UCR, 2026).",
        "cita_apa7": "Instituto Nacional de Estadística y Censos [INEC]. (2026a). Encuesta Continua de Empleo (ECE): Módulo de teletrabajo (II-2023 a III-2026) [Microdatos procesados por el Centro de Investigación Observatorio del Desarrollo, UCR].",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "El módulo público de teletrabajo existe únicamente desde el segundo trimestre de 2023."
    },
    {
        "id": "CR-25", "dimension": "Mercado Laboral y Exposición IA", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Participación del sector Información y Comunicaciones en el empleo nacional", "valor": 2.50, "unidad": "%",
        "periodo": "Tercer trimestre de 2026 (III-2026)", "valor_previo": 1.82, "periodo_previo": "Tercer trimestre de 2019",
        "ic95": "IC 95 %: [1,9 %; 3,4 %] (55.315 personas ocupadas; EE = 0,38 pp; CV = 15,1 %; variación 2025→2026 p = 0,517)",
        "ee_ic": "IC 95 %: [1,9 %; 3,4 %] (EE = 0,38 pp; CV = 15,1 %)",
        "brecha_clave": "Aunque duplicó su peso desde 2010 (1,07 %), sigue siendo un núcleo productivo acotado de ~55 mil personas ocupadas",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Continua de Empleo (ECE), Rama de actividad Información y Comunicaciones (procesamiento CIOdD-UCR, 2026).",
        "cita_apa7": "Instituto Nacional de Estadística y Censos [INEC]. (2026a). Encuesta Continua de Empleo (ECE), III trimestre de 2026 [Microdatos procesados por el Centro de Investigación Observatorio del Desarrollo, UCR].",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "Variación interanual 2025-T3 → 2026-T3 (+0,30 pp) no es estadísticamente significativa (p = 0,517)."
    },

    # --- E. PYMES Y ESTRUCTURA PRODUCTIVA DUAL ---
    {
        "id": "CR-26", "dimension": "PyMEs y Estructura Productiva", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Microempresas de los hogares que no llevan contabilidad formal", "valor": 69.00, "unidad": "%",
        "periodo": "2025", "valor_previo": None, "periodo_previo": "",
        "ic95": "Encuesta Nacional de Microempresas de los Hogares (ENAMEH 2025; universo de 494.564 microempresas; cifras oficiales publicadas sin IC por celda)",
        "ee_ic": "Base: 494.564 microempresas (ENAMEH 2025; cifras oficiales INEC)",
        "brecha_clave": "73,9 % son unipersonales, 96,8 % de sus puestos es informal, solo 14,5 % tiene cuenta bancaria exclusiva y apenas 13,2 % espera contratar personal permanente",
        "fuente": "Instituto Nacional de Estadística y Censos (INEC), Encuesta Nacional de Microempresas de los Hogares (ENAMEH 2025), compilado en Gómez Meléndez (2026), Centro de Investigación Observatorio del Desarrollo, UCR.",
        "cita_apa7": "Gómez Meléndez, A. (2026b). Generación de empleo: ¿Cómo sobrevive una pyme en Costa Rica? Nota de evidencia verificada con datos oficiales 2024–2026. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Dato observado (encuesta probabilística)",
        "advertencia": "El incremento interanual de microempresas (+13,5 %) aparece en ENAMEH y ENAHO, pero no se refleja en la ECE (discrepancia entre encuestas del INEC documentada por el autor)."
    },
    {
        "id": "CR-27", "dimension": "PyMEs y Estructura Productiva", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Participación de las mipymes en el parque formal frente a su peso en el empleo registrado", "valor": 98.70, "unidad": "% de empresas",
        "periodo": "2024", "valor_previo": None, "periodo_previo": "",
        "ic95": "Registro administrativo censal (299.426 empresas formales en el Registro de Variables Económicas del Banco Central de Costa Rica; no aplica IC muestral)",
        "ee_ic": "Registro administrativo censal (BCCR REVEC; no aplica IC muestral)",
        "brecha_clave": "Las mipymes son el 98,7 % de las empresas formales pero solo concentran el 24,0 % del empleo registrado (369.925 puestos); supervivencia al 5.º año: micro 53 % frente a grande 95 %",
        "fuente": "Banco Central de Costa Rica (BCCR — Registro de Variables Económicas), Instituto Costarricense sobre Drogas (2026) y Programa Estado de la Nación (2023), en Gómez Meléndez (2026).",
        "cita_apa7": "Programa Estado de la Nación [PEN]. (2023). Informe Estado de la Nación 2023 (Gráfico 3.20, con datos del Banco Central de Costa Rica). CONARE.",
        "tipo_dato": "Registro administrativo",
        "advertencia": "Muestra alta concentración del empleo formal y de la capacidad tecnológica en el 1,3 % de empresas grandes."
    },
    {
        "id": "CR-28", "dimension": "PyMEs y Estructura Productiva", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Generación neta anual de empleo de empresas multinacionales en Costa Rica", "valor": 3259, "unidad": "puestos netos/año",
        "periodo": "2025", "valor_previo": 18988, "periodo_previo": "2022",
        "ic95": "Registro administrativo consolidado (caída de −82,8 % entre 2022 y 2025; no aplica IC muestral)",
        "ee_ic": "Registro administrativo consolidado (PEN 2026, cap. 3, p. 148)",
        "brecha_clave": "Desacoplamiento estructural: entre 2015 y 2025 la producción manufacturera creció +89,3 %, pero el empleo creció apenas +8,4 %",
        "fuente": "Programa Estado de la Nación (PEN), Informe Estado de la Nación 2026, Capítulo 3, pp. 143 y 148 (citado en Gómez Meléndez, 2026).",
        "cita_apa7": "Programa Estado de la Nación [PEN]. (2026). Informe Estado de la Nación 2026 (Cap. 3, pp. 143 y 148). CONARE.",
        "tipo_dato": "Registro administrativo compilado",
        "advertencia": "El motor tradicional del empleo formal ya pierde elasticidad-empleo antes de la consolidación plena de los agentes autónomos de IA."
    },
    {
        "id": "CR-29", "dimension": "PyMEs y Estructura Productiva", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Exposición de la masa salarial a la inteligencia artificial y corredor de ganancia del PIB a 10 años", "valor": 18.23, "unidad": "% masa salarial",
        "periodo": "Estimación de 2025", "valor_previo": None, "periodo_previo": "",
        "ic95": "Simulación macroeconómica condicional (rango de sensibilidad a 10 años: +0,27 % adopción/impacto bajos, +1,08 % medios y +5,57 % altos; PTF hasta +2,85 %)",
        "ee_ic": "Corredor de sensibilidad BID: +0,27 % a +5,57 % PIB a 10 años",
        "brecha_clave": "Costa Rica registra la 3.ª mayor exposición salarial de América Latina (19,19 % en el sector formal) y una diferencia de 20,6× entre captura inercial y captura alta",
        "fuente": "Banco Interamericano de Desarrollo (BID), Inteligencia Artificial en América Latina y el Caribe (2025), Cuadros 2.1 y 2.2.",
        "cita_apa7": "Banco Interamericano de Desarrollo [BID]. (2025). Inteligencia artificial en América Latina y el Caribe: Oportunidades y desafíos para el desarrollo (Cuadros 2.1 y 2.2). BID.",
        "tipo_dato": "Estimación econométrica y simulación",
        "advertencia": "Las ganancias de PIB son escenarios condicionales bajo elasticidades estilizadas, no pronósticos deterministas."
    },

    # --- F. CIENCIA, TECNOLOGÍA, INNOVACIÓN E INFRAESTRUCTURA ---
    {
        "id": "CR-30", "dimension": "Ciencia, Tecnología e I+D", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Inversión nacional en Investigación y Desarrollo (I+D) como porcentaje del PIB", "valor": 0.29, "unidad": "% del PIB",
        "periodo": "2024 (publicado en 2025)", "valor_previo": 0.32, "periodo_previo": "2023 (0,37 % en 2022)",
        "ic95": "Operación censal/institucional bajo estándar OCDE-RICYT (caída de −1,6 % total y −32,0 % en I+D del sector público; no aplica IC en componente institucional)",
        "ee_ic": "Consulta institucional + encuesta empresarial OCDE/RICYT (MICITT 2025)",
        "brecha_clave": "Costa Rica: 0,29 % frente a América Latina y el Caribe: 0,56 % (2022) y promedio OCDE: 2,70 % (2023) — 9,3 veces por debajo de la OCDE",
        "fuente": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones (MICITT), Indicadores Nacionales de Ciencia, Tecnología e Innovación, Costa Rica 2024 (2025).",
        "cita_apa7": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2025a). Indicadores nacionales de ciencia, tecnología e innovación, Costa Rica 2024 (ISBN 978-9930-651-02-5, pp. 12–14). MICITT.",
        "tipo_dato": "Dato observado (estadística oficial CTI)",
        "advertencia": "El 54,4 % de la I+D es ejecutada por universidades; el sector empresarial invierte únicamente US$81 millones (97 % con fondos propios)."
    },
    {
        "id": "CR-31", "dimension": "Ciencia, Tecnología e I+D", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Graduaciones de doctorado otorgadas en Costa Rica", "valor": 112, "unidad": "doctorados/año",
        "periodo": "2024 (publicado en 2025)", "valor_previo": 131, "periodo_previo": "2023",
        "ic95": "Registro administrativo nacional de títulos universitarios (112 doctorados de 49.588 diplomas totales; −3,0 % vs 2023; no aplica IC muestral)",
        "ee_ic": "Registro censal de diplomas universitarios (CONARE/CONESUP vía MICITT 2025)",
        "brecha_clave": "Solo el 0,23 % de los diplomas anuales son doctorados, pese a un gasto público en educación superior de 1,27 % del PIB (4.º más alto de ALC, UNESCO IESALC)",
        "fuente": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones (MICITT), Indicadores Nacionales CTI 2024 (2025) y UNESCO IESALC (2025).",
        "cita_apa7": "Organización de las Naciones Unidas para la Educación, la Ciencia y la Cultura — Instituto Internacional para la Educación Superior en América Latina y el Caribe [UNESCO IESALC]. (2025). Inteligencia artificial y educación superior en América Latina y el Caribe (Figura 8, p. 23). UNESCO.",
        "tipo_dato": "Registro administrativo",
        "advertencia": "Alta inversión pública universitaria no acompañada todavía de masa crítica de investigación doctoral ni de transferencia tecnológica empresarial."
    },
    {
        "id": "CR-32", "dimension": "Ciencia, Tecnología e I+D", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Bondad de ajuste del modelo de crecimiento endógeno entre ecosistema digital y PIB per cápita", "valor": 97.84, "unidad": "% R²",
        "periodo": "2026", "valor_previo": None, "periodo_previo": "",
        "ic95": "Modelo econométrico de crecimiento endógeno (R² = 0,9784) y sistema estructural de 4 ecuaciones; asequibilidad positiva y altamente significativa",
        "ee_ic": "R² = 0,9784 (modelo de crecimiento endógeno, MICITT 2026)",
        "brecha_clave": "La digitalización amplifica el retorno del capital físico únicamente cuando coexisten redes modernas, asequibilidad efectiva y competencias complementarias",
        "fuente": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones (MICITT), Del bit/s al PIB: Estudio macroeconómico de las telecomunicaciones como motor del crecimiento en Costa Rica (2026).",
        "cita_apa7": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2026a). Del bit/s al PIB: Estudio macroeconómico de las telecomunicaciones como motor del crecimiento en Costa Rica (ISBN 978-9930-651-09-4, pp. 6, 74–78). MICITT.",
        "tipo_dato": "Estimación econométrica",
        "advertencia": "El propio estudio advierte que el tamaño de serie temporal de un único país limita la inferencia causal absoluta."
    },

    # --- G. EDUCACIÓN BÁSICA, COHORTE 2030 Y COMPETENCIAS DIGITALES (PISA 2025) ---
    {
        "id": "CR-33", "dimension": "Educación Básica y Cohorte 2030 (PISA)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Desempeño en Matemática de estudiantes de 15 años (OCDE PISA 2025)", "valor": 387.1, "unidad": "puntos PISA",
        "periodo": "2025 (publicado en 2026)", "valor_previo": 402.3, "periodo_previo": "2018 (384,6 en 2022)",
        "ic95": "IC 95 %: [382,7; 391,5] (EE = 2,3; n = 6.881 estudiantes en 202 centros; diseño BRR-Fay 80 réplicas y 10 valores plausibles; caída 2018→2025 de −15,2 pts significativa, p Holm = 0,004)",
        "ee_ic": "IC 95 %: [382,7; 391,5] (EE = 2,3; n = 6.881; BRR-Fay 80)",
        "brecha_clave": "−78,4 pts bajo OCDE-35 (465,5); 69,5 % (EE 1,3 pp) bajo Nivel 2 básico y solo 0,12 % (EE 0,07 pp) en Niveles 5–6; brecha de género se amplió a +22,3 pts (EE 2,4) a favor de hombres (37,1 % vs 24,0 % en Nivel ≥ 2)",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), PISA 2025 Volume I (2026); microdatos auditados por el Centro de Investigación Observatorio del Desarrollo de la Universidad de Costa Rica (2026, 45/45 medias cotejadas).",
        "cita_apa7": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026c). PISA 2025 Results (Volume I): Learning in a Digital World and Core Competencies [Microdatos auditados por el Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica, 2026]. OECD Publishing.",
        "tipo_dato": "Dato observado (evaluación probabilística compleja BRR-Fay)",
        "advertencia": "La cohorte de 15 años evaluada en 2025 ingresará al mercado laboral entre 2028 y 2031 con apenas 30,5 % sobre el umbral mínimo matemático. En Lectura alcanzó 416,0 [410,6; 421,4] (brecha −14,3 pts a favor de mujeres) y en Ciencias 424,0 [418,9; 429,0]."
    },
    {
        "id": "CR-34", "dimension": "Educación Básica y Cohorte 2030 (PISA)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Resolución computacional de problemas — Módulo Aprendizaje en el Mundo Digital (PISA 2025)", "valor": 452.0, "unidad": "puntos PISA",
        "periodo": "2025 (publicado en 2026)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Cifra oficial OCDE PISA 2025 Vol. I (n = 6.881 estudiantes; brecha de −48 puntos frente a la referencia OCDE de 500 puntos; módulo innovador de primera aplicación en 2025)",
        "ee_ic": "OCDE PISA 2025 Vol. I (brecha −48 pts vs referencia OCDE = 500)",
        "brecha_clave": "Costa Rica: 452 pts frente a promedio OCDE: 500 pts (−48 pts), equivalente a más de un año escolar completo de rezago en pensamiento computacional aplicado",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), PISA 2025: Learning in the Digital World (2026); compilado en el Informe Componente Inglés e IA PISA 2025 del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "Gómez Meléndez, A. (2026d). Análisis del desempeño de Costa Rica en PISA 2018–2025 y componente de inglés e inteligencia artificial [Nota técnica e informe auditado]. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Dato observado (evaluación probabilística internacional)",
        "advertencia": "Demuestra que los adolescentes costarricenses que ingresarán al trabajo en 2030 tienen rezago sustantivo en resolución algorítmica y manejo crítico de entornos digitales."
    },
    {
        "id": "CR-35", "dimension": "Educación Básica y Cohorte 2030 (PISA)", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Estudiantes de 15 años que usan IA generativa semanal o diariamente para aprender (PISA 2025)", "valor": 50.06, "unidad": "%",
        "periodo": "2025 (publicado en 2026)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Suma descriptiva de categorías publicadas (semanal + diario) en OCDE PISA 2025 Tabla I.B1.4.53 (50,06 % frente a 45,52 % promedio OCDE; sin matriz de covarianza publicada para EE de la suma)",
        "ee_ic": "Suma descriptiva sin EE de covarianza (Tabla I.B1.4.53; no inferir significancia)",
        "brecha_clave": "Reproduce en adolescentes de 15 años la misma paradoja adulta: mayor frecuencia de uso de IA generativa (50,1 % vs 45,5 % OCDE) coexistiendo con 452 vs 500 en resolución computacional y 69,5 % bajo Nivel 2 en Matemática",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), PISA 2025 Volume I, Tabla I.B1.4.53; análisis auditado del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026c). PISA 2025 Results (Volume I): Tabla I.B1.4.53. OECD Publishing.",
        "tipo_dato": "Dato observado (estadística descriptiva sin contraste de significancia)",
        "advertencia": "Regla metodológica obligatoria: al sumarse categorías publicadas sin covarianza, NO debe afirmarse significancia estadística frente al promedio OCDE; su valor analítico es confirmar uso masivo sin base computacional sólida."
    },
    {
        "id": "CR-36", "dimension": "Educación Básica y Cohorte 2030 (PISA)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Cobertura efectiva del sistema escolar en PISA 2025 (Coverage Index 3)", "valor": 73.0, "unidad": "% de jóvenes de 15 años",
        "periodo": "2025 (publicado en 2026)", "valor_previo": 63.0, "periodo_previo": "2018 (72,0 % en 2022)",
        "ic95": "Población representada oficial: 54.313 de 74.394 adolescentes de 15 años (27,0 %, ~20.081 jóvenes, fuera de secundaria o rezagados bajo 7.º grado). En Ciencias 2022→2025 hubo la única mejora significativa (+13,0 pts; EE 4,71; p Holm = 0,017)",
        "ee_ic": "Cobertura poblacional oficial OCDE (CI3 = 73,0 %; Ciencias +13,0 pts, p Holm = 0,017)",
        "brecha_clave": "Pese a excluir al 27 % más rezagado, los puntajes siguen lejos de la OCDE; además, Costa Rica carece de datos públicos del índice socioeconómico ESCS desde 2018 (cuando la brecha Q4−Q1 fue 71,5 pts en Matemática y 78,5 en Ciencias)",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), PISA 2025 (PISA01, PISA04 y PISA07); auditoría de microdatos del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "Gómez Meléndez, A. (2026d). Nota técnica y hallazgo de ausencia de ESCS en microdatos PISA Costa Rica (2018–2025). Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Dato observado (marco muestral poblacional y tendencias BRR-Fay)",
        "advertencia": "Alerta crítica: NO existe análisis oficial de equidad socioeconómica ESCS en Costa Rica para 2022 ni 2025 por variables familiares faltantes en los archivos públicos; además, Costa Rica NO aplicó el módulo opcional de inglés (FLA) de PISA 2025."
    },

    # --- H. CAPITAL HUMANO, FINANCIAMIENTO Y TRANSICIÓN JUVENIL (OCDE EDUCATION AT A GLANCE 2026) ---
    {
        "id": "CR-37", "dimension": "Capital Humano y Financiamiento (EAG)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Jóvenes adultos (25–34 años) sin educación secundaria superior (OCDE Education at a Glance 2026)", "valor": 35.0, "unidad": "%",
        "periodo": "2025 (publicado sep. 2026)", "valor_previo": 51.0, "periodo_previo": "2015",
        "ic95": "Indicador oficial armonizado OCDE (Tabla A1.2, control QA PC1a/PC1b PASS; 2,9 veces el promedio OCDE de 12 %; estimación de encuesta de hogares sin IC publicado por celda en EAG)",
        "ee_ic": "OCDE EAG 2026 Tabla A1.2 (QA Grado A PASS; sin IC publicado por celda)",
        "brecha_clave": "Hombres 25–34: 39 % frente a Mujeres: 31 %. En adultos 25–64 años, solo 28 % tiene educación terciaria (vs 43 % OCDE) y ~51 % carece de secundaria superior; solo 2 % tiene secundaria vocacional como credencial máxima (vs 21 % OCDE)",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), Education at a Glance 2026: OECD Indicators — Country Note Costa Rica (publicado el 29 de septiembre de 2026), Tablas A1.1, A1.2 y A1.3.",
        "cita_apa7": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026a). Education at a Glance 2026: OECD Indicators (Country Note: Costa Rica; Tablas A1.1–A1.3). OECD Publishing.",
        "tipo_dato": "Dato observado (indicador oficial armonizado de encuesta de hogares)",
        "advertencia": "El 2 % de credencial máxima vocacional en Tabla A1.3 no equivale a matrícula técnica actual: admite hipótesis rivales entre clasificación CINE de doble titulación en Colegios Técnicos Profesionales y baja proporción terminal."
    },
    {
        "id": "CR-38", "dimension": "Capital Humano y Financiamiento (EAG)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Jóvenes de 18 a 24 años que no estudian ni trabajan — NEET (OCDE Education at a Glance 2026)", "valor": 20.0, "unidad": "%",
        "periodo": "2025 (publicado sep. 2026)", "valor_previo": 23.0, "periodo_previo": "2015",
        "ic95": "Indicador oficial armonizado OCDE (Tabla A2.1, control QA PC3 PASS; frente a 13 % promedio OCDE; compuesto por 11 % desempleados y 8 % inactivos, suma redondeada a 20 %)",
        "ee_ic": "OCDE EAG 2026 Tabla A2.1 (QA Grado A PASS; 11 % desemp. + 8 % inact.)",
        "brecha_clave": "A diferencia de pares regionales donde predomina inactividad (México 3 de 19, Chile 7 de 19, Colombia 9 de 26), en Costa Rica la mayoría NEET busca empleo; además, jóvenes terciarios (25–34) enfrentan 8 % de desempleo vs 5 % OCDE (Tabla A3.3)",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), Education at a Glance 2026, Tablas A2.1 y A3.3; protocolo QA del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026a). Education at a Glance 2026: OECD Indicators (Tablas A2.1 y A3.3). OECD Publishing.",
        "tipo_dato": "Dato observado (indicador oficial armonizado)",
        "advertencia": "Alerta QA Grado D obligatoria: se excluye expresamente la desagregación femenina impresa en la Tabla A2.2 de 2025 («100 % en educación / m NEET») por anomalía de compilación documentada en el protocolo."
    },
    {
        "id": "CR-39", "dimension": "Capital Humano y Financiamiento (EAG)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Gasto público en educación (primaria a terciaria) como porcentaje del PIB (EAG 2026)", "valor": 4.70, "unidad": "% del PIB",
        "periodo": "2023 (publicado sep. 2026)", "valor_previo": 6.40, "periodo_previo": "2015",
        "ic95": "Contabilidad fiscal educativa armonizada OCDE (Figura 3 y Tablas C1.1 / C1.4; caída acelerada de −1,7 pp del PIB frente a descenso moderado OCDE de 4,4 % a 4,2 %; no aplica IC muestral)",
        "ee_ic": "Registro financiero oficial OCDE (Tablas C1.1 y C1.4; solo gasto público)",
        "brecha_clave": "El gasto público por estudiante tiempo completo en Costa Rica es de USD 7.028 PPA frente a USD 13.601 PPA en la OCDE (−48,3 %); trabajadores sin secundaria superior sufren penalización salarial de −36 % bajo la media nacional (Fig. A4.1)",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), Education at a Glance 2026, Figura 3, Figura A4.1 y Tablas C1.1 y C1.4.",
        "cita_apa7": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026a). Education at a Glance 2026: OECD Indicators (Tablas C1.1, C1.4 y Figura A4.1). OECD Publishing.",
        "tipo_dato": "Registro financiero oficial armonizado",
        "advertencia": "El gasto total (público+privado) aparece faltante ('m') para Costa Rica, por lo que toda comparación debe hacerse estrictamente sobre columnas de gasto público. No mezclar Figura A4.1 (media nacional = 100) con Tabla A4.1 (secundaria superior = 100)."
    },
    {
        "id": "CR-40", "dimension": "Capital Humano y Financiamiento (EAG)", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Variación demográfica proyectada de la población infantil de 5 a 14 años (2024–2033)", "valor": -28.0, "unidad": "% cambio proyectado",
        "periodo": "2024–2033 (EAG 2026)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Proyección demográfica oficial OCDE (EAG 2026 Tabla 7 y Nota de País Costa Rica; frente a −8 % promedio OCDE; no aplica IC muestral)",
        "ee_ic": "Proyección demográfica oficial OCDE (EAG 2026 Tabla 7)",
        "brecha_clave": "Oportunidad fiscal irrepetible: caída de −28 % en matrícula base + planta docente joven (solo 9 % de docentes de secundaria tiene 55+ años vs 25 % OCDE; solo 2,9 % sin calificación plena vs 9,1 % OCDE) permite multiplicar la inversión por estudiante en STEM, inglés e IA",
        "fuente": "Organización para la Cooperación y el Desarrollo Económicos (OCDE), Education at a Glance 2026: Country Note Costa Rica (Tabla 7 y sección docente).",
        "cita_apa7": "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026a). Education at a Glance 2026: OECD Indicators (Country Note: Costa Rica, Tabla 7). OECD Publishing.",
        "tipo_dato": "Proyección demográfica y registro administrativo oficial",
        "advertencia": "Si el país utiliza la contracción demográfica para recortar aún más el presupuesto educativo en lugar de reinvertir por alumno, perderá la principal ventana fiscal de la década."
    },

    # --- I. DOMINIO DEL INGLÉS Y COMPETITIVIDAD BILINGÜE (EF EPI 2011-2026) ---
    {
        "id": "CR-41", "dimension": "Dominio del Inglés (EF EPI)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Índice nacional de dominio del inglés en personas adultas (EF EPI 2026, escala 1–800)", "valor": 488.0, "unidad": "puntos (1–800)",
        "periodo": "2026 (edición 16.ª)", "valor_previo": 534.0, "periodo_previo": "2024 (516 en 2025; 530 en 2020)",
        "ic95": "Prueba en línea autoseleccionada EF SET sin IC muestral publicado; caída real confirmada en paneles fijos balanceados: puesto #35→#58 en panel de 94 países (−23 posiciones) y #19→#29 en panel de 41 países (−10 posiciones)",
        "ee_ic": "Prueba EF SET autoseleccionada (sin IC; −46 pts en 2 años; −23 puestos panel fijo 94)",
        "brecha_clave": "Banda «Low Proficiency» (B1 sup.) por primera vez desde 2016; cayó de #2 a #14 de 20 en América Latina (−16,8 pts bajo media ALC balanceada de 504,8), #5 de 6 en Centroamérica y #24 de 28 en OCDE no angloparlante (−68,5 pts bajo media OCDE de 556,5)",
        "fuente": "EF Education First, EF English Proficiency Index (ediciones 2011–2026); procesamiento y análisis longitudinal en paneles balanceados del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "EF Education First. (2026). EF English Proficiency Index 2026: A ranking of 123 countries and regions by English skills (16.ª ed.) [Procesamiento en paneles balanceados por el Centro de Investigación Observatorio del Desarrollo, UCR, 2026]. EF Education First.",
        "tipo_dato": "Dato observado (evaluación en línea autoseleccionada de gran escala)",
        "advertencia": "Reglas obligatorias: (1) NUNCA mezclar la escala 0–100 (2011–2019) con la escala 1–800 (2020–2026); (2) la mayor penetración de Internet en CR hace su muestra más heterogénea que la de países con menor conectividad, pero esto NO explica la caída propia de −46 pts en 2024→2026 (el Apéndice E confirmó 0 pts de impacto por añadir Speaking/Writing en 2025) ni el rezago frente a Argentina (563), Uruguay (547) y Chile (521)."
    },
    {
        "id": "CR-42", "dimension": "Dominio del Inglés (EF EPI)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Comprensión auditiva en inglés — Listening (EF EPI 2026, cuatro habilidades)", "valor": 466.0, "unidad": "puntos (1–800)",
        "periodo": "2026 (edición 16.ª)", "valor_previo": 496.0, "periodo_previo": "2025",
        "ic95": "Desagregación anual directa de EF EPI 2026 sin suavizamiento AR(2) (sin IC muestral publicado; caída de −30 pts en un año frente a brecha de −76,1 pts bajo promedio OCDE de 542,1)",
        "ee_ic": "Desagregación anual EF EPI 2026 (sin IC; −30 pts 2025→2026)",
        "brecha_clave": "Paradoja de 4 habilidades: Lectura (Reading) = 522, Escritura (Writing) = 495, Expresión oral (Speaking) = 483 (empata con España y Francia), mientras Comprensión auditiva (Listening) se desplomó a 466",
        "fuente": "EF Education First, EF EPI 2026 (fact_habilidades_anio); Informe Técnico Costa Rica EF EPI 2011–2026 del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "Gómez Meléndez, A. (2026e). Informe técnico Costa Rica en el EF English Proficiency Index (2011–2026): Análisis longitudinal en paneles balanceados y cuatro habilidades. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Dato observado (evaluación en línea autoseleccionada)",
        "advertencia": "La erosión en comprensión auditiva y nivel general compromete la ventaja bilingüe histórica para servicios globales, centros compartidos y uso avanzado de documentación y agentes de IA en inglés."
    },
    {
        "id": "CR-43", "dimension": "Dominio del Inglés (EF EPI)", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Dualidad territorial y brecha de género en dominio del inglés (EF EPI 2026)", "valor": 562.0, "unidad": "puntos Heredia (brecha género 40 pts)",
        "periodo": "2026 (edición 16.ª)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Datos subnacionales y por sexo EF EPI 2026 (Heredia = 562 [Nivel Alto, sobre OCDE 556,7], San José = 542 [+54 pts sobre país], cohorte 26–30 años = 545; sin IC muestral publicado)",
        "ee_ic": "Desagregación territorial/sexo EF EPI 2026 (brecha género = 40 pts, 3.ª mayor mundial)",
        "brecha_clave": "Costa Rica de dos velocidades: polos de zonas francas (Heredia 562, San José 542) rinden a nivel OCDE mientras el país cae a 488; la brecha de género de 40 pts a favor de hombres es la 3.ª más amplia del mundo (~3× la media ALC de 14 pts)",
        "fuente": "EF Education First, EF EPI 2026; Informe Técnico Costa Rica EF EPI 2011–2026 del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "Gómez Meléndez, A. (2026e). Informe técnico Costa Rica en el EF English Proficiency Index (2011–2026). Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Dato observado (evaluación en línea autoseleccionada)",
        "advertencia": "Replica exactamente la fractura dual del mercado laboral y digital: un enclave competitivo en la Gran Área Metropolitana frente a un rezago agudo fuera de ella y en mujeres."
    },

    # --- J. DEMANDA LABORAL Y HABILIDADES EN AMÉRICA LATINA (WEF FUTURE OF JOBS 2023-2027) ---
    {
        "id": "CR-44", "dimension": "Demanda Laboral ALC (WEF 2027)", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Disrupción esperada de habilidades laborales en América Latina a 5 años (WEF 2027)", "valor": 45.0, "unidad": "% de habilidades",
        "periodo": "Horizonte 2027–2032 (edición 2027)", "valor_previo": 42.0, "periodo_previo": "Edición 2025 (serie homogénea empresas con sede ALC)",
        "ic95": "Encuesta de expectativas a grandes empleadores encuestados (WEF Future of Jobs 2027; muestra de conveniencia/Dynata, sin IC muestral; Costa Rica NO tiene perfil país)",
        "ee_ic": "Encuesta de grandes empleadores (WEF 2027; sin IC; CR ausente — referencia ALC)",
        "brecha_clave": "América Latina (45 %) supera el promedio global (40 %; 44 % en 2023 → 39 % en 2025 → 40 % en 2027); países ALC 2027: Perú 49 %, Argentina 46 %, Colombia 45 %, México 42 %, Brasil 40 %",
        "fuente": "Foro Económico Mundial (WEF), The Future of Jobs Report 2023, 2025 y 2027; Informe Armonizado de Habilidades 2023–2027 del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "Foro Económico Mundial [WEF]. (2027). The Future of Jobs Report 2027 (Perfiles globales y de América Latina y el Caribe) [Armonización metodológica CIOdD-UCR, 2026]. World Economic Forum.",
        "tipo_dato": "Expectativa empresarial comparada (referencia regional ALC)",
        "advertencia": "Reglas obligatorias: (1) Costa Rica no tiene perfil país en ninguna edición WEF; (2) representa grandes empresas formales (excluye PyMEs e informalidad); (3) NUNCA comparar ALC 2023 (empresas que operan) con ALC 2025/2027 (empresas con sede regional) ni sumar millones brutos de empleos entre ediciones."
    },
    {
        "id": "CR-45", "dimension": "Demanda Laboral ALC (WEF 2027)", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Crecimiento neto de habilidades de IA y escasez crítica de talento IA y multilingüe en ALC (WEF 2027)", "valor": 83.0, "unidad": "pp netos (44 % escasez IA; 21 % idiomas)",
        "periodo": "Horizonte 2027–2032 (edición 2027)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Balance neto (% aumenta − % disminuye) entre empleadores encuestados en ALC (WEF 2027; sin IC muestral; error de lectura visual ±1 pp donde aplica)",
        "ee_ic": "Balance neto WEF 2027 ALC (sin IC; muestra grandes empleadores)",
        "brecha_clave": "Aplicación de IA/datos: habilidad núcleo #1 en ALC (57,1 %), +83 pp netos (vs +75 global) y #1 más difícil de contratar (44 % vs 33 % global); Alfabetización en IA: +83 pp (38 % difícil); Multilingüismo: 21 % difícil de contratar en ALC (casi 2× global de 11 %); Programación modera a +12 pp global / +23 pp ALC",
        "fuente": "Foro Económico Mundial (WEF), The Future of Jobs Report 2027; base armonizada habilidades_2027_global_ALC del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "Gómez Meléndez, A. (2026f). Armonización longitudinal de habilidades y demanda laboral en América Latina y el Caribe (WEF Future of Jobs 2023–2027) [Informe técnico y protocolo de alertas]. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Expectativa empresarial comparada (referencia regional ALC)",
        "advertencia": "La doble escasez regional —44 % en aplicación de IA y 21 % en multilingüismo— coincide exactamente con los dos cuellos de botella más agudos de Costa Rica (habilidades 22,9/100 y EF EPI cayendo a 488)."
    },
    {
        "id": "CR-46", "dimension": "Demanda Laboral ALC (WEF 2027)", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Proporción de personas trabajadoras en América Latina que requerirán capacitación hacia 2032 (WEF 2027)", "valor": 65.0, "unidad": "de cada 100 trabajadores",
        "periodo": "Horizonte 2027–2032 (edición 2027)", "valor_previo": None, "periodo_previo": "",
        "ic95": "Distribución reportada por empleadores encuestados en ALC (WEF 2027; sin IC muestral): 35 no requiere capacitación, 32 actualización en puesto actual, 20 reconversión/reubicación y 13 difícilmente recibirá capacitación",
        "ee_ic": "Encuesta grandes empleadores ALC (WEF 2027; 65/100 requieren formación)",
        "brecha_clave": "Roles con mayor crecimiento neto en ALC: Especialistas en IA y aprendizaje automático (+44 %) y Analistas/científicos de datos (+19 %); mayor contracción: Asistentes administrativos (−18 %), Auxiliares contables/nómina (−18 %) y Servicio al cliente (−17 %)",
        "fuente": "Foro Económico Mundial (WEF), The Future of Jobs Report 2027 (perfil regional de América Latina y el Caribe).",
        "cita_apa7": "Foro Económico Mundial [WEF]. (2027). The Future of Jobs Report 2027. World Economic Forum.",
        "tipo_dato": "Expectativa empresarial comparada (referencia regional ALC)",
        "advertencia": "Expectativas de grandes empleadores ≠ resultados laborales observados; funciona como señal adelantada de la presión sobre centros de servicios compartidos, soporte al cliente y tareas administrativas en Costa Rica."
    },

    # --- K. EVALUACIÓN DEL PAISAJE DE IA EN COSTA RICA (PNUD AILA, MARZO 2026) ---
    {
        "id": "CR-47", "dimension": "Paisaje Institucional de IA (PNUD AILA)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Personas expertas que evalúan como «pobre o muy pobre» la capacidad nacional de cómputo HPC para IA (PNUD AILA CR)", "valor": 63.6, "unidad": "%",
        "periodo": "Marzo de 2026", "valor_previo": None, "periodo_previo": "",
        "ic95": "IC 95 % Wilson de referencia: [46,6 %; 77,8 %] (21/33 personas expertas; muestra intencional no probabilística PNUD AILA Costa Rica, n = 36 expertos + n = 45 partes interesadas)",
        "ee_ic": "IC 95 % Wilson: [46,6 %; 77,8 %] (21/33 expertos; muestra intencional)",
        "brecha_clave": "51,5 % (17/33) indica ausencia total o mayoritaria de aceleradores GPU/TPU; 57,8 % (26/45 partes interesadas) reporta HPC inaccesible al público y 66,7 % (30/45) señala falta de habilidades de IA como barrera #1 para pequeñas empresas (seguida de infraestructura 60,0 %)",
        "fuente": "Programa de las Naciones Unidas para el Desarrollo (PNUD), Evaluación del Paisaje de Inteligencia Artificial — AILA Costa Rica (Encuesta a Expertos n = 36 y Partes Interesadas n = 45, marzo de 2026); procesamiento CIOdD-UCR.",
        "cita_apa7": "Programa de las Naciones Unidas para el Desarrollo [PNUD]. (2026). Artificial Intelligence Landscape Assessment (AILA) — Costa Rica: Encuesta a personas expertas (n = 36) y partes interesadas (n = 45) [Microdatos procesados por el CIOdD-UCR]. PNUD.",
        "tipo_dato": "Dato observado (encuesta intencional a informantes clave)",
        "advertencia": "Muestra intencional no probabilística de personas expertas y partes interesadas en Costa Rica; los IC Wilson reflejan incertidumbre sobre el panel consultado, no inferencia poblacional nacional."
    },
    {
        "id": "CR-48", "dimension": "Paisaje Institucional de IA (PNUD AILA)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Personas expertas que califican al Estado como «poco o nada efectivo» para atraer y retener talento técnico en IA (PNUD AILA CR)", "valor": 78.6, "unidad": "%",
        "periodo": "Marzo de 2026", "valor_previo": None, "periodo_previo": "",
        "ic95": "IC 95 % Wilson de referencia: [60,5 %; 89,8 %] (22/28 personas expertas en sección IA en el Gobierno; muestra intencional PNUD AILA Costa Rica)",
        "ee_ic": "IC 95 % Wilson: [60,5 %; 89,8 %] (22/28 expertos; muestra intencional)",
        "brecha_clave": "Entre funcionarios públicos consultados (n = 31): 67,7 % reporta capacitación formal en IA mínima o nula, 64,5 % ausencia/mínimo de guías de uso, 67,7 % intercambio fragmentado de datos y 54,8 % uso interno nulo o no implementado",
        "fuente": "Programa de las Naciones Unidas para el Desarrollo (PNUD), AILA Costa Rica (marzo de 2026); procesamiento CIOdD-UCR.",
        "cita_apa7": "Programa de las Naciones Unidas para el Desarrollo [PNUD]. (2026). Artificial Intelligence Landscape Assessment (AILA) — Costa Rica [Microdatos procesados por el CIOdD-UCR]. PNUD.",
        "tipo_dato": "Dato observado (encuesta intencional a informantes clave)",
        "advertencia": "Triangula directamente con CEPAL-ILPES (33,3 % uso de IA en prospectiva pública): confirma que el Estado costarricense carece hoy de equipo técnico, guías e interoperabilidad para gobernar la IA."
    },
    {
        "id": "CR-49", "dimension": "Paisaje Institucional de IA (PNUD AILA)", "hipotesis_vinculada": "Condicionamiento por modelos globales",
        "indicador": "Personas expertas que reportan ausencia de marco ético de rendición de cuentas en IA (PNUD AILA CR)", "valor": 79.3, "unidad": "%",
        "periodo": "Marzo de 2026", "valor_previo": None, "periodo_previo": "",
        "ic95": "IC 95 % Wilson de referencia: [61,6 %; 90,2 %] (23/29 personas expertas en sección Regulación y Ética; 16 nulo + 7 solo informal/voluntario)",
        "ee_ic": "IC 95 % Wilson: [61,6 %; 90,2 %] (23/29 expertos; muestra intencional)",
        "brecha_clave": "72,4 % (21/29) señala ausencia de agencia operativa reguladora, de mecanismos de impugnación y de evaluaciones de impacto obligatorias; 65,5 % califica las leyes de privacidad como pobres/muy pobres ante IA. Confianza depende de: privacidad (73,3 %), seguridad (71,1 %) y transparencia (71,1 %)",
        "fuente": "Programa de las Naciones Unidas para el Desarrollo (PNUD), AILA Costa Rica (marzo de 2026); procesamiento CIOdD-UCR.",
        "cita_apa7": "Programa de las Naciones Unidas para el Desarrollo [PNUD]. (2026). Artificial Intelligence Landscape Assessment (AILA) — Costa Rica [Microdatos procesados por el CIOdD-UCR]. PNUD.",
        "tipo_dato": "Dato observado (encuesta intencional a informantes clave)",
        "advertencia": "Evidencia primaria local del vacío regulatorio y ético que amplifica la vulnerabilidad frente a escenarios acelerados de modelos globales."
    },

    # --- L. INNOVACIÓN, ENCLAVE IED Y BRECHA DE PRODUCTOS (OMPI GII 2011-2026) ---
    {
        "id": "CR-50", "dimension": "Innovación Nacional (OMPI GII 2026)", "hipotesis_vinculada": "Rezago estructural y alfabetización",
        "indicador": "Posición de Costa Rica en el Índice Mundial de Innovación (OMPI GII 2026, rango sobre 139 economías)", "valor": 70.0, "unidad": "puesto de 139 (percentil 50,0)",
        "periodo": "Edición 2026 (serie 2011–2026)", "valor_previo": 56.0, "periodo_previo": "2021 (56/132; percentil 58,0; pico 39/142 en 2013)",
        "ic95": "Intervalo de confianza de rango de la auditoría estadística JRC (Comisión Europea) para 2026: [63, 75] (puntaje 29,8; #1/6 Centroamérica, #5/20 ALC; 33/33 cotejo visual PASS)",
        "ee_ic": "IC de rango JRC 2026: [63, 75] (oscilaciones 2022–2026 no concluyentes)",
        "brecha_clave": "Puntaje de Costa Rica cayó de 60–69 % del de EE. UU. (2011–2017) a 44–48 % (2022–2026); brecha frente a la mediana UE-27 (composición constante) se amplió de −10,7 a −16,9 puntos",
        "fuente": "Organización Mundial de la Propiedad Intelectual (OMPI), Global Innovation Index 2026 (y serie 2011–2026); auditoría longitudinal v2.1 del Centro de Investigación Observatorio del Desarrollo, UCR (2026).",
        "cita_apa7": "Organización Mundial de la Propiedad Intelectual [OMPI]. (2026). Global Innovation Index 2026 (N = 139 economías) [Serie longitudinal auditada v2.1 por el CIOdD-UCR, 2026]. WIPO.",
        "tipo_dato": "Índice compuesto internacional auditado (con IC de rango JRC)",
        "advertencia": "COMPARABILIDAD = limitada entre Período I (2011–2017) y Período II (2022–2026) por revisión metodológica de 2022; puntajes no comparables entre ediciones (usar percentil y denominador N obligatorio); medianas excluyen a CR; no inferir causalidad."
    },
    {
        "id": "CR-51", "dimension": "Innovación Nacional (OMPI GII 2026)", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Brecha Insumos frente a Productos de Innovación y deterioro del pilar Capital Humano (OMPI GII 2026)", "valor": 95.0, "unidad": "puesto Capital Humano (de 139)",
        "periodo": "Edición 2026", "valor_previo": 61.0, "periodo_previo": "2021 (Capital humano #61; Productos #49)",
        "ic95": "Perfil oficial OMPI GII 2026 (pág. PDF 169; N = 139 economías): Insumos = #62 vs Productos = #76; Capital humano e investigación cayó a #95, Sofisticación de mercado #88 y Producción creativa #88",
        "ee_ic": "Perfil OMPI GII 2026 (N = 139; sin pilares en 2018–2019)",
        "brecha_clave": "Debilidades críticas locales: graduados en ciencia e ingeniería 17,1 % (#99), vínculo universidad-industria (#96), financiamiento para startups (#79), capital de riesgo tardío 0,0 % (#88) y formación bruta de capital 15,2 % (#124)",
        "fuente": "Organización Mundial de la Propiedad Intelectual (OMPI), Global Innovation Index 2026 (perfil Costa Rica p. 169); auditoría v2.1 CIOdD-UCR (2026).",
        "cita_apa7": "Gómez Meléndez, A. (2026h). Costa Rica en el Índice Mundial de Innovación (GII), 2011–2026: Comparación con Centroamérica, América Latina y el Caribe, EE. UU. y la UE-27 (v2.1 auditada). Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
        "tipo_dato": "Índice compuesto internacional auditado",
        "advertencia": "El quiebre de 2022 se concentró en el subíndice de Productos (#49 → #71), mientras Insumos casi no cambió (#66 → #67). Sin datos por pilar en 2018–2019."
    },
    {
        "id": "CR-52", "dimension": "Innovación Nacional (OMPI GII 2026)", "hipotesis_vinculada": "Paradoja uso ≠ adopción",
        "indicador": "Paradoja del enclave exportador: IED high-tech/I+D greenfield (#1 mundial) y exportaciones de servicios TIC (#14) (OMPI GII 2026)", "valor": 1.0, "unidad": "puesto mundial IED high-tech (de 139)",
        "periodo": "Edición 2026", "valor_previo": None, "periodo_previo": "",
        "ic95": "Perfil oficial OMPI GII 2026 (pág. PDF 169; 12 fortalezas frente a 10 debilidades generales y 46 debilidades frente al grupo de ingreso alto)",
        "ee_ic": "Perfil oficial OMPI GII 2026 (33/33 cotejo visual PASS)",
        "brecha_clave": "Fortalezas de enclave: #1 mundial en IED greenfield de I+D y alta tecnología (8,9), #7 en pagos de propiedad intelectual, #9 en absorción de conocimiento y eficiencia energética, #13 energía baja en carbono (39,2 %), #14 servicios TIC (7,1 %) y #40 en Sofisticación empresarial — coexistiendo con #95 en Capital Humano y #96 en vínculo universidad-industria",
        "fuente": "Organización Mundial de la Propiedad Intelectual (OMPI), Global Innovation Index 2026 (perfil Costa Rica p. 169); auditoría v2.1 CIOdD-UCR (2026).",
        "cita_apa7": "Organización Mundial de la Propiedad Intelectual [OMPI]. (2026). Global Innovation Index 2026 (Perfil de economía: Costa Rica, p. 169). WIPO.",
        "tipo_dato": "Índice compuesto internacional auditado",
        "advertencia": "Sintetiza la fractura dual de Costa Rica: excelencia en atracción de inversión extranjera y sostenibilidad energética desacoplada del ecosistema local de innovación, financiamiento y talento STEM."
    }
]

# ==============================================================================
# 2. ANÁLISIS ESTRUCTURAL MICMAC AMPLIADO (12 VARIABLES LEGIBLES, SIN CÓDIGOS V01)
# ==============================================================================
STRUCTURAL_VARS = [
    ("trayectoria_modelos", "Trayectoria global de modelos de IA", "Modelos globales (exógena)", "Fuerza externa global",
     "Velocidad de innovación, costos de inferencia, apertura de modelos y gobernanza de cómputo en laboratorios de frontera (Anthropic, OpenAI, Google DeepMind, Meta) y escenarios AI-2027 / AI-2040; demanda regional ALC +83 pp en habilidades de IA (WEF 2027)."),
    ("base_educativa_pisa", "Base educativa, competencias PISA y transición juvenil", "Base educativa y PISA", "Capital humano temprano",
     "Cohorte 2030 en PISA 2025: Matemática 387,1 (IC 95 %: [382,7; 391,5]; 69,5 % bajo Nivel 2), resolución computacional 452 vs 500 OCDE, 27 % fuera del universo escolar; EAG 2026: 35 % de 25–34 sin secundaria superior, 20 % NEET y caída del gasto público educativo de 6,4 % a 4,7 % del PIB (con ventana demográfica de −28 % en 5–14 años)."),
    ("dominio_ingles_bilingue", "Dominio del inglés y competitividad bilingüe", "Inglés y bilingüismo", "Competitividad global",
     "EF EPI 2026 cayó −46 pts en dos años (534→488, nivel Bajo; #14/20 en ALC y #24/28 OCDE; Listening 466; brecha de género de 40 pts), mientras Heredia (562) y San José (542) sostienen el enclave y el multilingüismo es 2× más escaso de contratar en ALC (21 % vs 11 % global, WEF 2027)."),
    ("alfabetizacion_habilidades", "Alfabetización en IA y habilidades computacionales adultas", "Alfabetización y habilidades", "Talento nacional",
     "Escala nacional de habilidades computacionales de 22,9/100 (IC 95 %: [20,4; 25,5]; MICITT 2026), solo 7,5 % escribe código, 68,8 % declara poco o nada de conocimiento de IA (MICITT 2025) y 44 % de empleadores ALC reporta escasez crítica en aplicación de IA (WEF 2027)."),
    ("equipamiento_conectividad", "Equipamiento productivo y conectividad fija", "Equipamiento productivo (PC)", "Infraestructura física",
     "Hogares con computadora estancados en 43,8 % (IC 95 %: [42,6 %; 45,0 %]), brecha de 61,1 pp entre quintiles V y I, y 42,1 % de hogares conectados sin computadora ni tableta (INEC ENAHO, julio de 2025)."),
    ("adopcion_pymes", "Adopción empresarial efectiva en PyMEs y formalización", "Adopción efectiva en PyMEs", "Tejido productivo",
     "Adopción empresarial de IA de 10,3 % (8,1 % en pequeñas empresas; CEPAL 2025), 69,0 % de microempresas de hogares sin contabilidad formal (INEC ENAMEH 2025) y 98,7 % del parque formal compuesto por mipymes."),
    ("inversion_id_cti", "Inversión en Investigación y Desarrollo (I+D) y posgrados", "Inversión en I+D y posgrados", "Ciencia y tecnología",
     "Inversión en I+D/PIB cayó a 0,29 % en 2024 (frente a 0,56 % en América Latina y 2,70 % en la OCDE), recorte de −32,0 % en I+D pública y solo 112 doctorados otorgados al año (MICITT 2025)."),
    ("gobernanza_protocolos", "Gobernanza pública, protocolos y regulación confiable", "Gobernanza y protocolos", "Institucionalidad pública",
     "Uso de IA en prospectiva pública de 33,3 % (IC 95 %: [20,2 %; 49,7 %]; CEPAL-ILPES 2025), 54,5 % sin protocolos en la región, 38,0 % de confianza en regulación del MICITT (2025) y ausencia de datos ESCS post-2018 en PISA."),
    ("mercado_laboral_mnc", "Empleo formal, multinacionales y reconversión laboral", "Empleo formal y reconversión", "Mercado de trabajo",
     "Informalidad en 36,7 % (INEC ECE III-2026), 24,1 %–27,5 % de ocupados en alta concentración de IA (Gómez Meléndez, 2026c), caída de −82,8 % en empleo neto de multinacionales (PEN 2026) y 65/100 trabajadores ALC requiriendo capacitación hacia 2032 (WEF 2027)."),
    ("capacitacion_sombra", "Capacitación laboral y gestión de la «IA en la sombra»", "Capacitación e IA en la sombra", "Gestión organizacional",
     "Falta de capacitación es la barrera #1 laboral con 37,3 % (IC 95 %: [30,4 %; 44,7 %]; OCDE GES-AI 2026), solo 7,2 % enfrenta reglas patronales, uso laboral de ChatGPT cayó a 31,8 % y 50,1 % de estudiantes PISA 2025 usa IA generativa semanal/diariamente."),
    ("confianza_territorio", "Confianza social, privacidad de datos y cohesión territorial", "Confianza social y territorio", "Cohesión social",
     "El 53,6 % no se siente protegido en su privacidad y el 63,5 % teme pérdida de empleo (MICITT 2025); Región Brunca concentra 55,1 % de uso mínimo; brecha territorial de inglés de +54 pts en San José y +74 pts en Heredia."),
    ("productividad_equidad", "Captura macroeconómica de productividad (PIB) y equidad", "Productividad (PIB) y equidad", "Resultado macroeconómico",
     "Corredor de ganancia acumulada del PIB a 10 años entre +0,27 % y +5,57 % según absorción (BID 2025), concentración ocupacional de IA 11,6× en quintil V vs quintil I y penalización salarial de −36 % por no completar secundaria (EAG 2026).")
]

# 12x12 direct influence matrix (0=none, 1=weak, 2=moderate, 3=strong)
# Order:
# 0: trayectoria_modelos
# 1: base_educativa_pisa
# 2: dominio_ingles_bilingue
# 3: alfabetizacion_habilidades
# 4: equipamiento_conectividad
# 5: adopcion_pymes
# 6: inversion_id_cti
# 7: gobernanza_protocolos
# 8: mercado_laboral_mnc
# 9: capacitacion_sombra
# 10: confianza_territorio
# 11: productividad_equidad
INF_MATRIX = [
    # 0  1  2  3  4  5  6  7  8  9 10 11
    [ 0, 2, 1, 2, 1, 3, 2, 3, 3, 3, 2, 3 ], # 0: trayectoria_modelos (M=25, D=0)
    [ 0, 0, 3, 3, 1, 2, 3, 1, 3, 3, 2, 3 ], # 1: base_educativa_pisa (M=24, D=12)
    [ 0, 1, 0, 2, 0, 2, 2, 1, 3, 2, 2, 3 ], # 2: dominio_ingles_bilingue (M=18, D=11)
    [ 0, 2, 1, 0, 1, 3, 2, 2, 3, 3, 3, 3 ], # 3: alfabetizacion_habilidades (M=23, D=22)
    [ 0, 2, 1, 3, 0, 2, 1, 1, 2, 2, 2, 2 ], # 4: equipamiento_conectividad (M=18, D=11)
    [ 0, 1, 1, 2, 1, 0, 2, 1, 3, 3, 1, 3 ], # 5: adopcion_pymes (M=18, D=24)
    [ 0, 2, 1, 2, 1, 2, 0, 2, 2, 1, 1, 3 ], # 6: inversion_id_cti (M=17, D=18)
    [ 0, 2, 2, 3, 2, 3, 2, 0, 2, 3, 3, 2 ], # 7: gobernanza_protocolos (M=24, D=15)
    [ 0, 1, 2, 2, 2, 2, 1, 1, 0, 2, 2, 3 ], # 8: mercado_laboral_mnc (M=18, D=26)
    [ 0, 1, 1, 2, 0, 3, 1, 2, 2, 0, 2, 3 ], # 9: capacitacion_sombra (M=17, D=23)
    [ 0, 1, 1, 2, 1, 2, 1, 2, 1, 2, 0, 2 ], # 10: confianza_territorio (M=15, D=20)
    [ 0, 2, 1, 1, 2, 2, 2, 1, 2, 1, 2, 0 ], # 11: productividad_equidad (M=16, D=30)
]

n_v = len(STRUCTURAL_VARS)
motricity = [sum(row) for row in INF_MATRIX]
dependence = [sum(INF_MATRIX[i][j] for i in range(n_v)) for j in range(n_v)]
mean_m = sum(motricity) / n_v
mean_d = sum(dependence) / n_v

MICMAC_ROWS = []
for i, (slug, name, short_lbl, cat, anchor) in enumerate(STRUCTURAL_VARS):
    m = motricity[i]
    d = dependence[i]
    if m >= mean_m and d < mean_d:
        quad = "Fuerza motriz (determina el sistema)"
    elif m >= mean_m and d >= mean_d:
        quad = "Variable bisagra (alta influencia y alta sensibilidad)"
    elif m < mean_m and d >= mean_d:
        quad = "Variable resultado (depende del sistema)"
    else:
        quad = "Condición habilitadora de base"
    MICMAC_ROWS.append({
        "slug": slug, "variable": name, "etiqueta_corta": short_lbl, "categoria": cat,
        "motricidad_influencia": m, "dependencia": d,
        "cuadrante_micmac": quad, "ancla_empirica": anchor
    })

# ==============================================================================
# 3. GLOSARIO INTERACTIVO COMPLETO (45 TÉRMINOS — TOOLTIPS INLINE + MODAL)
# ==============================================================================
GLOSSARY = [
    # Instituciones y Encuestas Nacionales
    {"key": "INEC", "term": "INEC", "full": "Instituto Nacional de Estadística y Censos de Costa Rica", "cat": "Instituciones y Encuestas",
     "def": "Ente técnico rector del Sistema de Estadística Nacional de Costa Rica; produce las encuestas oficiales de hogares, empleo, ingresos y microempresas (ENAHO, ECE, ENIGH y ENAMEH)."},
    {"key": "ENAHO", "term": "ENAHO", "full": "Encuesta Nacional de Hogares (INEC)", "cat": "Instituciones y Encuestas",
     "def": "Encuesta probabilística anual levantada en julio por el INEC para medir pobreza, ingresos, acceso a Internet, tenencia de computadoras y uso de tecnologías en los hogares costarricenses."},
    {"key": "ECE", "term": "ECE", "full": "Encuesta Continua de Empleo (INEC)", "cat": "Instituciones y Encuestas",
     "def": "Encuesta trimestral probabilística del INEC que mide ocupación, desempleo, empleo informal, teletrabajo y estructura ocupacional en Costa Rica."},
    {"key": "ENIGH", "term": "ENIGH", "full": "Encuesta Nacional de Ingresos y Gastos de los Hogares (INEC)", "cat": "Instituciones y Encuestas",
     "def": "Encuesta detallada del INEC (última edición 2024, 634 unidades primarias de muestreo) sobre ingresos per cápita, consumo en comunicaciones y equipamiento del hogar."},
    {"key": "ENAMEH", "term": "ENAMEH", "full": "Encuesta Nacional de Microempresas de los Hogares (INEC)", "cat": "Instituciones y Encuestas",
     "def": "Encuesta oficial del INEC que caracteriza los negocios pequeños y autoempleos operados desde hogares, incluyendo su informalidad, contabilidad y expectativas de contratación."},
    {"key": "MICITT", "term": "MICITT", "full": "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones", "cat": "Instituciones y Encuestas",
     "def": "Ministerio rector de las políticas de ciencia, tecnología, innovación, telecomunicaciones y transformación digital en Costa Rica; publica las encuestas EAU, CTI y PCYT."},
    {"key": "EAU", "term": "EAU", "full": "Encuesta de Acceso y Uso de los Servicios de Telecomunicaciones (MICITT)", "cat": "Instituciones y Encuestas",
     "def": "Encuesta probabilística nacional del MICITT que mide la escala de habilidades computacionales (0–100) y las cinco escalas de uso de Internet en personas adultas."},
    {"key": "PCYT", "term": "PCYT", "full": "Encuesta de Percepción Social de la Ciencia y la Tecnología (MICITT)", "cat": "Instituciones y Encuestas",
     "def": "Encuesta presencial cara a cara en hogares (población de 15 años o más, metodología RICYT/Manual de Antigua) que mide conocimiento, confianza y actitudes hacia la ciencia y la inteligencia artificial."},
    {"key": "CTI", "term": "CTI", "full": "Ciencia, Tecnología e Innovación (Indicadores Nacionales MICITT)", "cat": "Instituciones y Encuestas",
     "def": "Sistema oficial de estadísticas de inversión en actividades científicas y tecnológicas (ACT), gasto en Investigación y Desarrollo (I+D) y graduaciones STEM/doctorales."},
    {"key": "CIOdD-UCR", "term": "CIOdD-UCR", "full": "Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica", "cat": "Instituciones y Encuestas",
     "def": "Centro de investigación de la Universidad de Costa Rica responsable de los estudios técnicos de brecha digital, concentración ocupacional de IA, empleo juvenil, PyMEs, PISA, EF EPI, EAG y WEF que respaldan este análisis."},
    {"key": "PROSIC", "term": "PROSIC", "full": "Programa Sociedad de la Información y el Conocimiento (Universidad de Costa Rica)", "cat": "Instituciones y Encuestas",
     "def": "Programa universitario que documentó entre 2006 y 2025 la evolución de las telecomunicaciones, el acceso digital y la gobernanza tecnológica en Costa Rica."},
    {"key": "PEN", "term": "PEN", "full": "Programa Estado de la Nación (CONARE)", "cat": "Instituciones y Encuestas",
     "def": "Programa de investigación del Consejo Nacional de Rectores (CONARE) que evalúa anualmente el desempeño económico, laboral, social y ambiental de Costa Rica."},

    # Organismos Internacionales, Evaluaciones Educativas y Laboratorios de IA
    {"key": "OCDE", "term": "OCDE", "full": "Organización para la Cooperación y el Desarrollo Económicos", "cat": "Organismos y Laboratorios de IA",
     "def": "Organismo internacional del cual Costa Rica es país miembro desde 2021; establece estándares comparados en productividad, educación (PISA y Education at a Glance), I+D e inteligencia artificial."},
    {"key": "GES-AI", "term": "GES-AI", "full": "Global Economic Survey on Artificial Intelligence (OCDE, 2026)", "cat": "Organismos y Laboratorios de IA",
     "def": "Encuesta económica global sobre inteligencia artificial aplicada por la OCDE en 62 países (71.652 personas; Costa Rica n = 1.000 en panel en línea) sobre uso, barreras laborales y expectativas."},
    {"key": "PISA", "term": "PISA", "full": "Programa para la Evaluación Internacional de Estudiantes (OCDE)", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Evaluación trienal de la OCDE que mide competencias en Matemática, Lectura, Ciencias y —desde 2025— Aprendizaje en el Mundo Digital en estudiantes de 15 años (Costa Rica n = 6.881 en 2025)."},
    {"key": "Mundo Digital", "term": "Aprendizaje en el Mundo Digital", "full": "Learning in the Digital World (Módulo PISA 2025)", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Dominio innovador de PISA 2025 que evalúa la resolución computacional de problemas y el aprendizaje autorregulado en entornos digitales; referencia OCDE = 500 puntos (Costa Rica obtuvo 452)."},
    {"key": "ESCS", "term": "ESCS", "full": "Índice de Estatus Económico, Social y Cultural (OCDE PISA)", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Indicador compuesto de nivel socioeconómico familiar en PISA. En los archivos públicos de Costa Rica solo es estimable hasta 2018 (brecha Q4−Q1 de 71,5 pts en Matemática), pues las variables familiares faltan en 2022 y 2025."},
    {"key": "Coverage Index 3", "term": "Coverage Index 3 (CI3)", "full": "Índice de Cobertura Poblacional 3 de OCDE PISA", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Proporción de la población total de 15 años de un país efectivamente representada por la muestra escolar PISA (en 7.º grado o superior). En Costa Rica fue 73,0 % en 2025, dejando fuera al 27 % más rezagado o fuera del sistema."},
    {"key": "EAG", "term": "Education at a Glance (EAG)", "full": "Panorama de la Educación — Indicadores de la OCDE", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Compendio anual oficial de la OCDE sobre escolaridad adulta y juvenil, NEET, salarios relativos, financiamiento educativo público, demografía escolar y planta docente (edición 2026 publicada el 29 de septiembre de 2026)."},
    {"key": "NEET", "term": "NEET", "full": "Jóvenes que no estudian ni trabajan (Not in Employment, Education or Training)", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Porcentaje de personas jóvenes (18 a 24 años en EAG) que no asisten a educación formal ni tienen empleo. En Costa Rica alcanzó 20 % en 2025 frente a 13 % en la OCDE, con predominio de personas desempleadas (11 %) sobre inactivas (8 %)."},
    {"key": "CINE", "term": "CINE / ISCED", "full": "Clasificación Internacional Normalizada de la Educación (UNESCO)", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Estándar estadístico internacional que clasifica los niveles educativos (primaria, secundaria inferior, secundaria superior general o vocacional y terciaria) para comparar países en Education at a Glance."},
    {"key": "EF EPI", "term": "EF EPI", "full": "EF English Proficiency Index (EF Education First)", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Índice internacional anual de dominio del inglés en adultos basado en la prueba en línea EF SET (escala homogénea 1–800 desde 2020). Al ser una muestra autoseleccionada no posee IC muestral, pero permite rastrear cambios en paneles fijos de países."},
    {"key": "MCER", "term": "MCER / CEFR", "full": "Marco Común Europeo de Referencia para las Lenguas", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Estándar internacional de niveles de dominio lingüístico desde A1 (principiante) hasta C2 (maestría). Costa Rica pasó en 2026 de banda Moderada (B2 inferior, 534 pts en 2024) a banda Baja (B1 superior, 488 pts)."},
    {"key": "WEF", "term": "Future of Jobs (WEF)", "full": "Informe El Futuro del Empleo del Foro Económico Mundial (2023–2027)", "cat": "Evaluación Educativa, Idiomas y Trabajo",
     "def": "Encuesta global bienal a grandes empleadores sobre disrupción de habilidades, roles emergentes y reconversión laboral. Costa Rica no tiene perfil país propio, por lo que se utiliza como referencia regional de demanda de grandes empresas en América Latina."},
    {"key": "AILA", "term": "AILA (PNUD)", "full": "Evaluación del Paisaje de Inteligencia Artificial (UNDP Artificial Intelligence Landscape Assessment)", "cat": "Organismos y Laboratorios de IA",
     "def": "Instrumento de diagnóstico nacional del PNUD aplicado en Costa Rica en marzo de 2026 mediante dos encuestas intencionales: 36 personas expertas (cómputo, gobierno y regulación) y 45 partes interesadas (ecosistema, PyMEs y confianza)."},
    {"key": "GII", "term": "GII (OMPI)", "full": "Índice Mundial de Innovación (Global Innovation Index, OMPI/WIPO)", "cat": "Organismos y Laboratorios de IA",
     "def": "Índice anual de la Organización Mundial de la Propiedad Intelectual (139 economías en 2026) que clasifica insumos y productos de innovación. No es una serie estrictamente comparable por construcción; se evalúa por rango percentil, denominador N e IC JRC."},
    {"key": "IC JRC", "term": "IC de rango JRC", "full": "Intervalo de confianza de rango del Centro Común de Investigación (Comisión Europea)", "cat": "Estadística, Economía y Prospectiva",
     "def": "Margen de incertidumbre estadística calculado en la auditoría externa del GII para el puesto de cada país (en Costa Rica 2026: puesto 70/139 con IC [63, 75], por lo que variaciones pequeñas entre 2022 y 2026 no son concluyentes)."},
    {"key": "CEPAL", "term": "CEPAL", "full": "Comisión Económica para América Latina y el Caribe (Naciones Unidas)", "cat": "Organismos y Laboratorios de IA",
     "def": "Comisión regional de la ONU que produce análisis comparativos de adopción tecnológica empresarial, productividad y planificación pública (a través del ILPES)."},
    {"key": "BID", "term": "BID", "full": "Banco Interamericano de Desarrollo", "cat": "Organismos y Laboratorios de IA",
     "def": "Organismo multilateral de financiamiento e investigación económica que estimó la exposición salarial a la IA y los escenarios de impacto en el PIB a 10 años para 13 países de la región."},
    {"key": "UNESCO", "term": "UNESCO IESALC", "full": "Instituto Internacional de la UNESCO para la Educación Superior en América Latina y el Caribe", "cat": "Organismos y Laboratorios de IA",
     "def": "Instituto especializado de la ONU que analiza inversión pública universitaria, evaluación del aprendizaje y gobernanza de la IA en universidades latinoamericanas."},
    {"key": "Anthropic", "term": "Anthropic Economic Index", "full": "Índice Económico de Anthropic (laboratorio desarrollador de Claude)", "cat": "Organismos y Laboratorios de IA",
     "def": "Iniciativa empírica de Anthropic que clasifica millones de conversaciones anonimizadas de Claude por tareas ocupacionales para medir cómo se usa la IA en el trabajo."},
    {"key": "OpenAI", "term": "OpenAI Signals", "full": "OpenAI Signals v3.0 (laboratorio desarrollador de ChatGPT)", "cat": "Organismos y Laboratorios de IA",
     "def": "Conjunto de indicadores agregados por país publicados por OpenAI sobre intensidad de uso de ChatGPT, proporción de mensajes laborales, edad y tendencias temporales."},
    {"key": "Microsoft", "term": "Microsoft AI Diffusion", "full": "Microsoft AI Diffusion Report (Microsoft Research)", "cat": "Organismos y Laboratorios de IA",
     "def": "Informe trimestral de Microsoft que estima la difusión poblacional de herramientas de inteligencia artificial generativa en 147 países."},

    # Indicadores Económicos, Estadísticos y de Prospectiva
    {"key": "PIB", "term": "PIB", "full": "Producto Interno Bruto", "cat": "Estadística, Economía y Prospectiva",
     "def": "Valor monetario total de los bienes y servicios finales producidos en una economía durante un período determinado. Los escenarios del estudio expresan las ganancias de IA como porcentaje acumulado del PIB."},
    {"key": "PTF", "term": "PTF", "full": "Productividad Total de los Factores", "cat": "Estadística, Economía y Prospectiva",
     "def": "Parte del crecimiento económico que no se explica por más horas trabajadas ni más capital físico, sino por mayor eficiencia tecnológica, innovación y organización."},
    {"key": "I+D", "term": "I+D", "full": "Investigación y Desarrollo Experimental", "cat": "Estadística, Economía y Prospectiva",
     "def": "Trabajo creativo y sistemático destinado a aumentar el conocimiento científico y diseñar nuevas aplicaciones tecnológicas; se compara internacionalmente como porcentaje del PIB."},
    {"key": "IC 95 %", "term": "IC 95 %", "full": "Intervalo de confianza al 95 %", "cat": "Estadística, Economía y Prospectiva",
     "def": "Rango estadístico alrededor de una estimación muestral que cuantifica su margen de incertidumbre. Dos estimaciones cuyos intervalos se traslapan ampliamente no siempre difieren de forma estadísticamente significativa."},
    {"key": "EE", "term": "EE", "full": "Error estándar de estimación", "cat": "Estadística, Economía y Prospectiva",
     "def": "Desviación estándar estimada de un indicador muestral; refleja cuánta variabilidad aleatoria introduce el diseño de encuesta (como réplicas BRR-Fay en PISA o bootstrap de Rao-Wu en la ECE)."},
    {"key": "n_eff", "term": "n_eff (Kish)", "full": "Tamaño muestral efectivo de Kish", "cat": "Estadística, Economía y Prospectiva",
     "def": "Tamaño equivalente de muestra tras descontar la pérdida de precisión causada por ponderadores desiguales. En OCDE GES-AI Costa Rica, n = 1.000 equivale a n_eff = 251,8."},
    {"key": "IRCU-C", "term": "IRCU-C / IRCU-O", "full": "Índice Relativo de Concentración del Uso de IA (Claude / OpenAI)", "cat": "Estadística, Economía y Prospectiva",
     "def": "Razón entre la participación de un subgrupo ocupacional en el uso observado de IA y su peso en el empleo nacional. Un valor ≥ 1 indica concentración alta de tareas asociadas a IA; NO mide despidos ni adopción individual."},
    {"key": "DDD", "term": "Triple diferencia (DDD)", "full": "Estimador cuasiexperimental de diferencia en diferencias en diferencias", "cat": "Estadística, Economía y Prospectiva",
     "def": "Método econométrico que compara el cambio temporal del empleo en personas jóvenes frente a mayores, dentro de ocupaciones muy expuestas a IA frente a poco expuestas."},
    {"key": "EMD", "term": "EMD", "full": "Efecto Mínimo Detectable", "cat": "Estadística, Economía y Prospectiva",
     "def": "Magnitud mínima de cambio que una encuesta puede detectar con 80 % de potencia estadística. Si el EMD supera el tamaño del efecto real esperado, un resultado no significativo es inconcluso."},
    {"key": "PyME", "term": "PyME / Mipyme", "full": "Micro, pequeña y mediana empresa", "cat": "Estadística, Economía y Prospectiva",
     "def": "Unidades productivas de menor escala que representan el 98,7 % del parque formal costarricense, pero concentran solo el 24 % del empleo registrado y enfrentan fuertes barreras de adopción tecnológica."},
    {"key": "IA en la sombra", "term": "IA en la sombra", "full": "Uso informal de IA sin gobernanza organizacional (Shadow AI)", "cat": "Estadística, Economía y Prospectiva",
     "def": "Situación en la que personas trabajadoras o estudiantes utilizan chatbots personales sin capacitación formal, sin protocolos institucionales ni integración en sistemas seguros."},
    {"key": "MICMAC", "term": "Análisis estructural (MICMAC)", "full": "Matriz de Impactos Cruzados — Multiplicación Aplicada a una Clasificación", "cat": "Estadística, Economía y Prospectiva",
     "def": "Técnica clásica de prospectiva estratégica que clasifica las variables de un sistema según cuánta influencia ejercen sobre las demás (motricidad) y cuánto dependen de ellas (dependencia)."},
    {"key": "AI-2027", "term": "AI-2027", "full": "Escenario prospectivo AI 2027 (AI Futures Project)", "cat": "Estadística, Economía y Prospectiva",
     "def": "Ejercicio prospectivo internacional que modela una carrera acelerada hacia agentes autónomos de investigación en IA entre 2025 y 2027, comparando una trayectoria de competencia cerrada frente a una desaceleración coordinada."},
    {"key": "AI-2040", "term": "AI-2040: Plan A", "full": "Escenario prospectivo AI 2040: Plan A", "cat": "Estadística, Economía y Prospectiva",
     "def": "Escenario prospectivo que plantea un acuerdo internacional verificable sobre cómputo y hardware de frontera, estableciendo techos temporales (2030–2035) y transparencia abierta (2035–2040) que amplían la ventana de convergencia institucional."},
    {"key": "Small AI", "term": "Small AI abierta", "full": "Modelos compactos eficientes de pesos abiertos (Banco Mundial / WDR)", "cat": "Estadística, Economía y Prospectiva",
     "def": "Arquitecturas de IA destiladas y livianas capaces de ejecutarse localmente en equipos de bajo costo y en español, reduciendo la dependencia de grandes centros de datos propietarios."}
]

# ==============================================================================
# 4. REFERENCIAS BIBLIOGRÁFICAS COMPLETAS EN FORMATO APA 7.ª EDICIÓN (35)
# ==============================================================================
REFERENCIAS_APA7 = [
    "Anthropic. (2026). Anthropic Economic Index: Geographic and occupational patterns of Claude usage (May 2026 release). Anthropic Research.",
    "Banco Interamericano de Desarrollo [BID]. (2025). Inteligencia artificial en América Latina y el Caribe: Oportunidades y desafíos para el desarrollo (Cuadros 2.1, 2.2 y 13.1). Banco Interamericano de Desarrollo.",
    "Comisión Económica para América Latina y el Caribe [CEPAL]. (2025). Inteligencia artificial y transformación productiva en América Latina y el Caribe (Cuadro A1.1, p. 74). Naciones Unidas.",
    "Comisión Económica para América Latina y el Caribe — Instituto Latinoamericano y del Caribe de Planificación Económica y Social [CEPAL-ILPES]. (2025). La inteligencia artificial en la prospectiva y la planificación pública en América Latina y el Caribe (Cuadros 6, 25 y 27). Naciones Unidas.",
    "EF Education First. (2026). EF English Proficiency Index 2026: A ranking of 123 countries and regions by English skills (16.ª ed.; serie longitudinal 2011–2026). EF Education First.",
    "Foro Económico Mundial [WEF]. (2023). The Future of Jobs Report 2023. World Economic Forum.",
    "Foro Económico Mundial [WEF]. (2025). The Future of Jobs Report 2025 (Perfiles globales y de América Latina y el Caribe). World Economic Forum.",
    "Foro Económico Mundial [WEF]. (2027). The Future of Jobs Report 2027 (Perfiles globales y de América Latina y el Caribe). World Economic Forum.",
    "Gómez Meléndez, A. (2026a). Brecha digital en Costa Rica: Acceso, equipamiento y uso de tecnologías de información y comunicación en hogares y personas, 2016–2025 [Informe técnico]. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
    "Gómez Meléndez, A. (2026b). Generación de empleo: ¿Cómo sobrevive una pyme en Costa Rica? Nota de evidencia verificada con datos oficiales 2024–2026. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
    "Gómez Meléndez, A. (2026c). Informe de síntesis técnica: Concentración ocupacional, estructura del empleo y evaluación de efectos tempranos de la inteligencia artificial generativa en Costa Rica (2019–2026). Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
    "Gómez Meléndez, A. (2026d). Protocolo auditado de microdatos OCDE PISA Costa Rica (2018–2025) e informe del componente de inglés e inteligencia artificial [Nota técnica]. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
    "Gómez Meléndez, A. (2026e). Informe técnico Costa Rica en el EF English Proficiency Index (2011–2026): Paneles balanceados, cuatro habilidades y brechas internas. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
    "Gómez Meléndez, A. (2026f). Armonización longitudinal de habilidades y demanda laboral en América Latina y el Caribe (WEF Future of Jobs 2023–2027) [Informe técnico y protocolo de alertas]. Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
    "Gómez Meléndez, A. (2026g). Protocolo de control de calidad y extracción de indicadores de Costa Rica en Education at a Glance de la OCDE (2009–2026). Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
    "Gómez Meléndez, A. (2026h). Costa Rica en el Índice Mundial de Innovación (GII), 2011–2026: Comparación con Centroamérica, América Latina y el Caribe, EE. UU. y la UE-27 (v2.1 auditada, cotejo visual 33/33). Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica.",
    "Instituto Nacional de Estadística y Censos [INEC]. (2025a). Encuesta Nacional de Hogares (ENAHO), julio 2016 a julio 2025 [Bases públicas de microdatos]. INEC Costa Rica.",
    "Instituto Nacional de Estadística y Censos [INEC]. (2025b). Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024 [Microdatos]. INEC Costa Rica.",
    "Instituto Nacional de Estadística y Censos [INEC]. (2026a). Encuesta Continua de Empleo (ECE): Resultados del III trimestre de 2026 (y serie III-2010 a III-2026). INEC Costa Rica.",
    "Instituto Nacional de Estadística y Censos [INEC]. (2026b). Encuesta Nacional de Microempresas de los Hogares (ENAMEH) 2025. INEC Costa Rica.",
    "Kokotajlo, D., Alexander, S., Larsen, T., Lifland, E., & Dean, R. (2025). AI 2027 [Escenario prospectivo interactivo]. AI Futures Project. https://ai-2027.com/",
    "Microsoft. (2026). Microsoft AI Diffusion Report: Q2 2026 Update [Conjunto de datos]. Microsoft Research.",
    "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2025a). Indicadores nacionales de ciencia, tecnología e innovación, Costa Rica 2024 (ISBN 978-9930-651-02-5). MICITT.",
    "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2025b). Percepción social de la ciencia y la tecnología en Costa Rica 2024 (Cap. 8: Inteligencia artificial, pp. 73–80). MICITT.",
    "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2026a). Del bit/s al PIB: Estudio macroeconómico de las telecomunicaciones como motor del crecimiento en Costa Rica (ISBN 978-9930-651-09-4). MICITT.",
    "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2026b). Habilidades computacionales en Costa Rica: Resultados 2025 (ISBN 978-9930-651-10-0). MICITT.",
    "Ministerio de Ciencia, Innovación, Tecnología y Telecomunicaciones [MICITT]. (2026c). Usos de Internet en Costa Rica: Informe 2025 (ISBN 978-9930-651-08-7). MICITT.",
    "OpenAI. (2026). OpenAI Signals v3.0: Country-level usage indicators [Conjunto de datos]. OpenAI Economic Research.",
    "Organización de las Naciones Unidas para la Educación, la Ciencia y la Cultura — Instituto Internacional para la Educación Superior en América Latina y el Caribe [UNESCO IESALC]. (2025). Inteligencia artificial y educación superior en América Latina y el Caribe. UNESCO.",
    "Organización Mundial de la Propiedad Intelectual [OMPI]. (2026). Global Innovation Index 2026 (y serie 2011–2025; ediciones 2011–2020 coeditadas con INSEAD y Cornell University). WIPO.",
    "Programa de las Naciones Unidas para el Desarrollo [PNUD]. (2026). Artificial Intelligence Landscape Assessment (AILA) — Costa Rica: Encuesta a personas expertas (n = 36) y partes interesadas (n = 45) [Microdatos, marzo 2026]. PNUD.",
    "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026a). Education at a Glance 2026: OECD Indicators (incluyendo Country Note: Costa Rica, publicado el 29 de septiembre de 2026). OECD Publishing.",
    "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026b). Global Economic Survey on Artificial Intelligence (GES-AI) [Microdatos y libro de códigos ECO/CPE/WP1(2026)17]. https://doi.org/10.1787/ab2795bf-en",
    "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026c). PISA 2025 Results (Volume I): Core Competencies and Learning in the Digital World [Microdatos y tablas oficiales]. OECD Publishing.",
    "Organización para la Cooperación y el Desarrollo Económicos [OCDE]. (2026d). PISA 2025 Technical Report [Diseño muestral BRR-Fay y valores plausibles]. OECD Publishing.",
    "Plan A Collective. (2026). AI 2040: Plan A [Escenario prospectivo interactivo]. https://ai-2040.com/",
    "Programa Estado de la Nación [PEN]. (2026). Informe Estado de la Nación 2026 (Cap. 3, pp. 143 y 148). Consejo Nacional de Rectores (CONARE).",
    "Programa Sociedad de la Información y el Conocimiento [PROSIC]. (2006–2025). Hacia la sociedad de la información y el conocimiento [Serie de informes anuales]. Universidad de Costa Rica."
]

# ==============================================================================
# 5. ESCENARIOS PROSPECTIVOS REFERENCIALES (CON 8 PALANCAS, INCLUYENDO INGLÉS Y PISA)
# ==============================================================================
SCENARIOS_CR = {
    "meta": {
        "titulo": "Costa Rica frente a la inteligencia artificial (2030–2040): análisis prospectivo mixto e interactivo",
        "autor": "Agustín Gómez Meléndez",
        "filiacion": "Centro de Investigación Observatorio del Desarrollo (CIOdD), Universidad de Costa Rica (UCR)",
        "fecha": "Diciembre de 2026",
        "licencia_contenido": "Creative Commons Atribución 4.0 Internacional (CC BY 4.0)",
        "licencia_contenido_url": "https://creativecommons.org/licenses/by/4.0/deed.es",
        "licencia_codigo": "Licencia MIT (MIT License)",
        "cita_sugerida_apa7": (
            "Gómez Meléndez, A. (2026). Costa Rica frente a la inteligencia artificial (2030–2040): "
            "Análisis prospectivo mixto e interactivo y repositorio bibliográfico [Plataforma interactiva y conjunto de datos]. "
            "Centro de Investigación Observatorio del Desarrollo, Universidad de Costa Rica."
        ),
        "advertencia_metodologica": (
            "Las trayectorias 2030 y 2040 del simulador son escenarios prospectivos ilustrativos bajo supuestos explícitos "
            "(no pronósticos deterministas). Toda línea base cuantitativa proviene de encuestas oficiales, evaluaciones internacionales "
            "y microdatos verificados (INEC, MICITT, OCDE GES-AI, OCDE PISA 2025, OCDE Education at a Glance 2026, EF Education First EPI 2026, "
            "Foro Económico Mundial Future of Jobs 2027, CEPAL, BID, Anthropic, OpenAI y Microsoft), reportando sus IC 95 % y alertas metodológicas."
        )
    },
    "hipotesis_central": {
        "enunciado": (
            "Costa Rica está llegando tarde a la transformación digital productiva, a la alfabetización en inteligencia artificial y al "
            "fortalecimiento del capital humano base (PISA, escolaridad e inglés); el alto uso individual de herramientas generativas "
            "no equivale a adopción organizacional ni competencia técnica, y la trayectoria global de los modelos de IA condicionará "
            "las oportunidades y riesgos del país hacia 2030 y 2040."
        ),
        "subhipotesis": [
            {
                "codigo": "Dimensión 1 · Rezago estructural y tubería de talento",
                "titulo": "Atraso en equipamiento, alfabetización digital, competencias PISA, escolaridad y dominio del inglés",
                "veredicto": "Contundentemente respaldada en toda la tubería de capital humano (15 años a adultos)",
                "evidencia_a_favor": [
                    "Cohorte laboral 2030 (OCDE PISA 2025, n = 6.881): Matemática en 387,1 puntos (IC 95 %: [382,7; 391,5]; −78,4 pts bajo OCDE-35 y 69,5 % bajo Nivel 2 básico), resolución computacional en 452 frente a 500 OCDE (−48 pts) y 27 % de jóvenes de 15 años fuera del universo PISA (Coverage Index 3 = 73,0 %).",
                    "Escolaridad y financiamiento (OCDE Education at a Glance 2026): 35 % de jóvenes de 25–34 años carece de secundaria superior (casi 3× el 12 % de la OCDE), 20 % de jóvenes 18–24 años es NEET (11 % desempleados), solo 28 % de adultos tiene terciaria (vs 43 % OCDE) y el gasto público educativo cayó de 6,4 % a 4,7 % del PIB (USD 7.028 vs 13.601 PPA en la OCDE).",
                    "Erosión bilingüe (EF EPI 2011–2026): Costa Rica perdió −46 puntos en dos años (534 en 2024 → 488 en 2026, banda Baja), cayó de #2 a #14 en América Latina y de #35 a #58 en el panel fijo de 94 países, con desplome de comprensión auditiva (466) y la 3.ª mayor brecha de género mundial (40 pts).",
                    "Adultos y hogar (INEC ENAHO 2025 y MICITT 2025–2026): solo 43,8 % de hogares tiene computadora (IC 95 %: [42,6 %; 45,0 %]; brecha de 61,1 pp entre quintiles V y I), habilidades computacionales en 22,9/100 (IC 95 %: [20,4; 25,5]), 7,5 % escribe código, 68,8 % declara poco o nada de conocimiento de IA y la inversión en I+D cayó a 0,29 % del PIB (9,3× menor que la OCDE)."
                ],
                "matices_y_contraevidencia": [
                    "Activos habilitadores reales: 87,3 % de hogares tiene Internet (IC 95 %: [86,5 %; 88,1 %]), Ciencias mejoró +13,0 pts en PISA 2022–2025 (p Holm = 0,017), la planta docente es joven y calificada (solo 9 % ≥55 años vs 25 % OCDE y 2,9 % sin calificación plena), y la contracción demográfica proyectada de −28 % en niños de 5–14 años (2024–2033) abre una ventana fiscal histórica para multiplicar la inversión por estudiante si no se recorta el presupuesto."
                ]
            },
            {
                "codigo": "Dimensión 2 · Paradoja uso ≠ adopción",
                "titulo": "Liderar el uso individual (adulto y adolescente) no significa adopción productiva ni competencia técnica",
                "veredicto": "Confirmada tanto en adultos (OCDE GES-AI / CEPAL / OpenAI) como en adolescentes (PISA 2025)",
                "evidencia_a_favor": [
                    "Paradoja adulta de 7,7 veces: Costa Rica es #1 de América Latina en uso individual de IA generativa en panel en línea (79,8 %; IC 95 %: [74,4 %; 84,3 %]; OCDE GES-AI 2026) y #1 en difusión Microsoft (29,7 %), pero solo 10,3 % de sus empresas adopta IA efectivamente (8,1 % en pequeñas empresas; CEPAL 2025).",
                    "Paradoja adolescente en PISA 2025: 50,06 % de estudiantes de 15 años reporta usar IA generativa semanal o diariamente para aprender (frente a 45,52 % OCDE; suma descriptiva sin contraste de significancia), pero puntúa 452 vs 500 en resolución computacional y solo 30,5 % alcanza Nivel ≥ 2 en Matemática.",
                    "Desplazamiento al uso no laboral e «IA en la sombra»: los mensajes laborales en ChatGPT cayeron de 43,8 % (2024) a 31,8 % (2026; OpenAI Signals); 53,2 % (IC 95 %: [46,5 %; 59,8 %]) usa IA en el trabajo, pero solo 7,2 % reporta reglas del empleador (OCDE GES-AI).",
                    "Tejido productivo y uso cotidiano: 69,0 % de las 494.564 microempresas de hogares carece de contabilidad (INEC ENAMEH 2025) y el uso de Internet prioriza interacción social (70,9/100) sobre productividad (37,4/100; MICITT 2026)."
                ],
                "matices_y_contraevidencia": [
                    "La economía es marcadamente dual: Heredia (562 en EF EPI, sobre OCDE) y San José (542), el 33,0 % de empresas grandes y el 38,8 % del sector TIC (CEPAL 2025), así como 24,1 %–27,5 % de ocupados en tareas de alta concentración de IA (11,6× mayor en el quintil V que en el I; Gómez Meléndez, 2026c), conforman un enclave moderno que ya opera cerca de la frontera."
                ]
            },
            {
                "codigo": "Dimensión 3 · Modelos globales y presión de demanda regional",
                "titulo": "Los modelos globales y la reconversión de habilidades ALC condicionarán a Costa Rica hacia 2030–2040",
                "veredicto": "Respaldada estructuralmente (con ventana de política abierta pero estrechándose hacia 2030)",
                "evidencia_a_favor": [
                    "En el análisis estructural MICMAC (12 variables), la trayectoria global de modelos de IA (influencia 25/33, dependencia 0), la base educativa PISA/escolaridad (24/33) y la gobernanza pública (24/33) comandan el comportamiento del sistema.",
                    "Demanda regional de grandes empleadores (WEF Future of Jobs 2027, perfil ALC — Costa Rica ausente): 45 % de disrupción de habilidades a 5 años (vs 40 % global), +83 pp netos en aplicación y alfabetización en IA, escasez crítica de 44 % en talento IA (#1 en ALC) y 21 % en multilingüismo (casi 2× global), con 65 de cada 100 trabajadores necesitando capacitación y contracción proyectada de −17 % a −18 % en roles administrativos, contables y de servicio al cliente.",
                    "Vulnerabilidad exportadora y corredor macroeconómico: Costa Rica tiene la 3.ª mayor exposición salarial de ALC (18,23 %; corredor BID de 20,6× entre +0,27 % y +5,57 % del PIB a 10 años) y el empleo neto anual de multinacionales ya cayó −82,8 % (18.988 en 2022 → 3.259 en 2025; PEN 2026)."
                ],
                "matices_y_contraevidencia": [
                    "El estimador cuasiexperimental de triple diferencia sobre empleo juvenil 22–25 años (31 trimestres ECE; Gómez Meléndez, 2026c) arroja −1,47 pp/año (IC 95 %: [−14,0; +9,7]; p = 0,814; EMD = 14,4 pp/año): inconcluso por potencia muestral. No hay prueba de desplazamiento masivo consumado hoy, pero un escenario cerrado estilo AI-2027 golpearía antes de que madure la reforma educativa; en cambio, AI-2040: Plan A o Small AI abierta amplían la ventana de convergencia."
                ]
            }
        ]
    },
    "escenarios_referencia": [
        {
            "id": "Ruta A · Escenario 1",
            "nombre": "Fractura Dual y Dependencia Algorítmica",
            "subtitulo": "Carrera cerrada (AI-2027) + inercia educativa/inglés + vacío ético y de cómputo (PNUD AILA)",
            "resumen_config": "Modelos: Carrera cerrada (AI-2027) · Base PISA/Inglés: Erosión acumulada · Estado: Vacío ético/HPC · PyMEs: IA en la sombra",
            "supuestos_palancas": {
                "modelo_global": "ai2027_race",
                "alfabetizacion_ia": 25,
                "equipamiento_pc": 44,
                "adopcion_pyme_politica": 15,
                "gobernanza_protocolos": 25,
                "id_pib_meta": 0.32,
                "formalizacion_reconversion": 20,
                "ingles_y_base_pisa": 25
            }
        },
        {
            "id": "Ruta B · Escenario 2",
            "nombre": "Enclave Exportador Automatizado (Dos Velocidades)",
            "subtitulo": "Carrera cerrada (AI-2027) + respuesta concentrada en zonas francas (#1 IED GII y Heredia 562)",
            "resumen_config": "Modelos: Carrera cerrada (AI-2027) · Base PISA/Inglés: Enclave GAM · Estado: Gobernanza parcial · PyMEs: Rezago local",
            "supuestos_palancas": {
                "modelo_global": "ai2027_race",
                "alfabetizacion_ia": 48,
                "equipamiento_pc": 52,
                "adopcion_pyme_politica": 30,
                "gobernanza_protocolos": 45,
                "id_pib_meta": 0.50,
                "formalizacion_reconversion": 38,
                "ingles_y_base_pisa": 45
            }
        },
        {
            "id": "Ruta C · Escenario 3",
            "nombre": "Ventana Histórica Desaprovechada",
            "subtitulo": "Entorno favorable (AI-2040 o Small AI), pero Costa Rica mantiene inercia educativa y sin agencia IA",
            "resumen_config": "Modelos: Gobernanza / Small AI · Base PISA/Inglés: Desaprovecha bono −28 % · Estado: Sin agencia/datos · PyMEs: Estancamiento crónico",
            "supuestos_palancas": {
                "modelo_global": "ai2040_plan_a",
                "alfabetizacion_ia": 30,
                "equipamiento_pc": 47,
                "adopcion_pyme_politica": 22,
                "gobernanza_protocolos": 28,
                "id_pib_meta": 0.35,
                "formalizacion_reconversion": 24,
                "ingles_y_base_pisa": 28
            }
        },
        {
            "id": "Ruta D · Escenario 4",
            "nombre": "Difusión Pragmática con Small AI Abierta",
            "subtitulo": "Modelos livianos en español + reinversión demográfica (−28 %) en STEM/inglés + extensión PyME",
            "resumen_config": "Modelos: Small AI abierta · Base PISA/Inglés: Reinversión −28 % · Estado: Protocolos y sandbox · PyMEs: Ecosistema digitalizado",
            "supuestos_palancas": {
                "modelo_global": "small_ai_open",
                "alfabetizacion_ia": 72,
                "equipamiento_pc": 68,
                "adopcion_pyme_politica": 70,
                "gobernanza_protocolos": 68,
                "id_pib_meta": 0.75,
                "formalizacion_reconversion": 65,
                "ingles_y_base_pisa": 72
            }
        },
        {
            "id": "Ruta E · Escenario 5",
            "nombre": "Convergencia Institucional y Soberanía Aplicada",
            "subtitulo": "Ventana global (AI-2040: Plan A) + pacto integral PISA/inglés/agencia IA/PyMEs e I+D (>1 % PIB)",
            "resumen_config": "Modelos: Gobernanza global (AI-2040) · Base PISA/Inglés: Pacto nacional · Estado: Agencia/datos/HPC · PyMEs: Salto I+D y formalización",
            "supuestos_palancas": {
                "modelo_global": "ai2040_plan_a",
                "alfabetizacion_ia": 88,
                "equipamiento_pc": 80,
                "adopcion_pyme_politica": 85,
                "gobernanza_protocolos": 88,
                "id_pib_meta": 1.10,
                "formalizacion_reconversion": 80,
                "ingles_y_base_pisa": 88
            }
        }
    ]
}

# ==============================================================================
# WRITE CSV, JSON & SQLITE
# ==============================================================================
ind_csv = os.path.join(AN_DIR, "datos_nacionales_cr_inec_micitt_prosic.csv")
fieldnames = [
    "id", "dimension", "hipotesis_vinculada", "indicador", "valor", "unidad",
    "periodo", "valor_previo", "periodo_previo", "ic95", "ee_ic", "brecha_clave",
    "fuente", "cita_apa7", "tipo_dato", "advertencia"
]
with open(ind_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(CR_INDICATORS)

micmac_csv = os.path.join(AN_DIR, "prospectiva_cr_matriz_estructural_micmac.csv")
with open(micmac_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=[
        "slug", "variable", "etiqueta_corta", "categoria",
        "motricidad_influencia", "dependencia", "cuadrante_micmac", "ancla_empirica"
    ])
    w.writeheader()
    w.writerows(MICMAC_ROWS)

full_json = {
    "meta": SCENARIOS_CR["meta"],
    "hipotesis_central": SCENARIOS_CR["hipotesis_central"],
    "indicadores_cr": CR_INDICATORS,
    "micmac": {
        "mean_motricidad": round(mean_m, 2),
        "mean_dependencia": round(mean_d, 2),
        "variables": MICMAC_ROWS,
        "matriz_influencia_directa": INF_MATRIX
    },
    "glosario": GLOSSARY,
    "referencias_apa7": REFERENCIAS_APA7,
    "escenarios_referencia": SCENARIOS_CR["escenarios_referencia"]
}
json_path = os.path.join(AN_DIR, "prospectiva_cr_escenarios_2030_2040.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(full_json, f, ensure_ascii=False, indent=2)

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute("DROP TABLE IF EXISTS indicadores_nacionales_cr")
cur.execute("""
    CREATE TABLE indicadores_nacionales_cr (
        id TEXT PRIMARY KEY,
        dimension TEXT,
        hipotesis_vinculada TEXT,
        indicador TEXT,
        valor REAL,
        unidad TEXT,
        periodo TEXT,
        valor_previo REAL,
        periodo_previo TEXT,
        ic95 TEXT,
        ee_ic TEXT,
        brecha_clave TEXT,
        fuente TEXT,
        cita_apa7 TEXT,
        tipo_dato TEXT,
        advertencia TEXT
    )
""")
cur.executemany("""
    INSERT INTO indicadores_nacionales_cr VALUES (
        :id, :dimension, :hipotesis_vinculada, :indicador, :valor, :unidad,
        :periodo, :valor_previo, :periodo_previo, :ic95, :ee_ic, :brecha_clave,
        :fuente, :cita_apa7, :tipo_dato, :advertencia
    )
""", CR_INDICATORS)

cur.execute("DROP TABLE IF EXISTS prospectiva_cr_micmac")
cur.execute("""
    CREATE TABLE prospectiva_cr_micmac (
        slug TEXT PRIMARY KEY,
        variable TEXT,
        etiqueta_corta TEXT,
        categoria TEXT,
        motricidad_influencia INTEGER,
        dependencia INTEGER,
        cuadrante_micmac TEXT,
        ancla_empirica TEXT
    )
""")
cur.executemany("""
    INSERT INTO prospectiva_cr_micmac VALUES (
        :slug, :variable, :etiqueta_corta, :categoria,
        :motricidad_influencia, :dependencia, :cuadrante_micmac, :ancla_empirica
    )
""", MICMAC_ROWS)
conn.commit()
conn.close()

print(f"OK: {len(CR_INDICATORS)} indicadores CR/ALC con IC 95% y APA 7 -> {ind_csv}")
print(f"OK: {len(MICMAC_ROWS)} variables MICMAC legibles -> {micmac_csv}")
print(f"OK: {len(GLOSSARY)} términos de glosario + {len(REFERENCIAS_APA7)} referencias APA 7 -> {json_path}")
for row in MICMAC_ROWS:
    print(f"  {row['etiqueta_corta']:32s} M={row['motricidad_influencia']:2d} D={row['dependencia']:2d} -> {row['cuadrante_micmac']}")
