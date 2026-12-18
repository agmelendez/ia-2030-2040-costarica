#!/usr/bin/env python3
"""
Motor Analítico CLI del Corpus de Informes de IA (2025-2027)
Estándar: investigacion-ucr-uned / CIOdD-UCR (solo biblioteca estándar de Python 3).

Ejemplos de uso:
  python3 04_analysis/scripts/analizar_corpus_ia.py resumen
  python3 04_analysis/scripts/analizar_corpus_ia.py buscar "Costa Rica" --limit 10
  python3 04_analysis/scripts/analizar_corpus_ia.py indicadores --cap CAP-05
  python3 04_analysis/scripts/analizar_corpus_ia.py indicadores --geo "Costa Rica"
  python3 04_analysis/scripts/analizar_corpus_ia.py escenarios --doc DOC-11
  python3 04_analysis/scripts/analizar_corpus_ia.py comparar-alc --pais "Costa Rica"
  python3 04_analysis/scripts/analizar_corpus_ia.py cruce T01 T03
"""

import argparse
import sqlite3
import sys
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "corpus_ia.sqlite"


def get_conn():
    if not DB_PATH.exists():
        builder = Path(__file__).resolve().parent / "build_sqlite_db.py"
        if builder.is_file():
            import subprocess
            print(f"[INFO] Base de datos no encontrada; reconstruyendo automáticamente desde CSV/JSONL...")
            res = subprocess.run([sys.executable, str(builder)], check=False)
            if res.returncode != 0 or not DB_PATH.exists():
                sys.exit(f"Error: no se pudo construir {DB_PATH}. Ejecute: python3 04_analysis/scripts/build_sqlite_db.py")
        else:
            sys.exit(f"Error: no se encuentra la base de datos {DB_PATH}. Ejecute: python3 reproducir_todo.py")
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def cmd_resumen(args):
    conn = get_conn()
    cur = conn.cursor()
    docs = cur.execute("SELECT COUNT(*) n, SUM(page_count) p, SUM(total_words) w, AVG(extraction_quality) q FROM documents").fetchone()
    inds = cur.execute("SELECT COUNT(*) n FROM survey_indicators").fetchone()["n"]
    scns = cur.execute("SELECT COUNT(*) n FROM scenarios").fetchone()["n"]
    print(f"=== RESUMEN DEL CORPUS IA 2025-2027 ===")
    print(f"Documentos: {docs['n']} | Páginas: {docs['p']:,} | Palabras: {docs['w']:,} | Calidad media: {docs['q']:.3f}")
    print(f"Indicadores cuantitativos trazables: {inds} | Escenarios comparados: {scns}\n")

    print("Indicadores por Dimensión de Capacidad IA:")
    for r in cur.execute("SELECT ai_capability_dim, COUNT(*) c FROM survey_indicators GROUP BY ai_capability_dim ORDER BY ai_capability_dim"):
        print(f"  {r['ai_capability_dim']}: {r['c']} indicadores")

    print("\nDistribución epistemológica de indicadores:")
    for r in cur.execute("SELECT epistemic_type, COUNT(*) c FROM survey_indicators GROUP BY epistemic_type ORDER BY c DESC"):
        print(f"  {r['epistemic_type']}: {r['c']}")
    conn.close()


def cmd_buscar(args):
    conn = get_conn()
    cur = conn.cursor()
    sql = """
        SELECT p.document_id, d.title, p.page_number,
               snippet(pages_fts, 2, '>>>', '<<<', ' ... ', 28) AS fragmento
        FROM pages_fts p
        JOIN documents d ON d.document_id = p.document_id
        WHERE pages_fts MATCH ?
    """
    params = [args.query]
    if args.doc:
        sql += " AND p.document_id = ?"
        params.append(args.doc)
    sql += " LIMIT ?"
    params.append(args.limit)
    rows = cur.execute(sql, params).fetchall()
    print(f"Resultados FTS5 para '{args.query}' ({len(rows)} mostrados):\n")
    for r in rows:
        print(f"[{r['document_id']} · p.{r['page_number']}] {r['title']}")
        print(f"  {r['fragmento']}\n")
    conn.close()


def cmd_indicadores(args):
    conn = get_conn()
    cur = conn.cursor()
    clauses = ["1=1"]
    params = []
    if args.cap:
        clauses.append("ai_capability_dim = ?")
        params.append(args.cap.upper())
    if args.topic:
        clauses.append("topic_id = ?")
        params.append(args.topic.upper())
    if args.doc:
        clauses.append("document_id = ?")
        params.append(args.doc.upper())
    if args.geo:
        clauses.append("LOWER(geography) LIKE ?")
        params.append(f"%{args.geo.lower()}%")
    if args.tipo:
        clauses.append("epistemic_type = ?")
        params.append(args.tipo)
    sql = f"SELECT * FROM survey_indicators WHERE {' AND '.join(clauses)} ORDER BY indicator_id"
    rows = cur.execute(sql, params).fetchall()
    print(f"Indicadores encontrados: {len(rows)}\n")
    for r in rows:
        print(f"[{r['indicator_id']} | {r['ai_capability_dim']} | {r['topic_id']} | {r['epistemic_type']}]")
        print(f"  {r['indicator_name']}")
        print(f"  Valor: {r['value_text']} ({r['unit']})")
        print(f"  Fuente: {r['document_id']} {r['source_short']} · PDF p.{r['pdf_page_index']} (impr. {r['printed_page_label']}) · {r['table_or_figure']}")
        print(f"  Cobertura: {r['geography']} | Periodo: {r['period']} | n={r['sample_size_n']}")
        print(f"  Nota comparabilidad: {r['comparability_note']}\n")
    conn.close()


def cmd_escenarios(args):
    conn = get_conn()
    cur = conn.cursor()
    sql = "SELECT * FROM scenarios"
    params = []
    if args.doc:
        sql += " WHERE document_id = ?"
        params.append(args.doc.upper())
    sql += " ORDER BY scenario_id"
    rows = cur.execute(sql, params).fetchall()
    for r in rows:
        print(f"[{r['scenario_id']}] {r['scenario_name']} ({r['document_id']} {r['source_short']}, {r['page_ref']})")
        print(f"  Tipo: {r['scenario_type']} | Horizonte: {r['horizon']} | Estado/Prob: {r['probability_or_status']}")
        print(f"  Señal/Resultado: {r['key_quant_or_signal']}")
        print(f"  Tópicos cruzados: {r['intertwined_topics']}\n")
    conn.close()


def cmd_comparar_alc(args):
    conn = get_conn()
    cur = conn.cursor()
    print("=== COMPARATIVA ALC: ADOPCIÓN EMPRESARIAL (CEPAL DOC-10) Y ESCENARIOS PIB 10 AÑOS (BID DOC-07) ===\n")
    sql = """
        SELECT c.pais, c.promedio_nacional_pct, c.pequenas_pct, c.medianas_pct, c.grandes_pct,
               c.tic_pct, b.pib_10a_baja_adopcion_pct, b.pib_10a_alta_adopcion_pct
        FROM cepal_latam_adoption c
        LEFT JOIN bid_gdp_scenarios b ON LOWER(c.pais) = LOWER(b.pais)
    """
    params = []
    if args.pais:
        sql += " WHERE LOWER(c.pais) LIKE ?"
        params.append(f"%{args.pais.lower()}%")
    sql += " ORDER BY c.promedio_nacional_pct DESC"
    rows = cur.execute(sql, params).fetchall()
    print(f"{'País':35s} | {'Nac%':>5s} | {'Peq%':>5s} | {'Med%':>5s} | {'Gra%':>5s} | {'TIC%':>5s} | {'PIB_B%':>6s} | {'PIB_A%':>6s}")
    print("-" * 92)
    for r in rows:
        pb = f"{r['pib_10a_baja_adopcion_pct']:.1f}" if r["pib_10a_baja_adopcion_pct"] is not None else "  n/d"
        pa = f"{r['pib_10a_alta_adopcion_pct']:.1f}" if r["pib_10a_alta_adopcion_pct"] is not None else "  n/d"
        print(f"{r['pais'][:35]:35s} | {r['promedio_nacional_pct']:5.1f} | {r['pequenas_pct']:5.1f} | {r['medianas_pct']:5.1f} | {r['grandes_pct']:5.1f} | {r['tic_pct']:5.1f} | {pb:>6s} | {pa:>6s}")
    conn.close()


def cmd_cruce(args):
    conn = get_conn()
    cur = conn.cursor()
    t1, t2 = args.tema1.upper(), args.tema2.upper()
    rows = cur.execute("""
        SELECT a.document_id, d.title, a.score AS s1, b.score AS s2
        FROM theme_scores a
        JOIN theme_scores b ON a.document_id = b.document_id
        JOIN documents d ON d.document_id = a.document_id
        WHERE a.topic_id = ? AND b.topic_id = ? AND a.score >= 2 AND b.score >= 2
        ORDER BY (a.score + b.score) DESC, a.document_id
    """, (t1, t2)).fetchall()
    print(f"Documentos con tratamiento sustantivo (≥2) en {t1} Y {t2}: {len(rows)}\n")
    for r in rows:
        print(f"  {r['document_id']} ({t1}={r['s1']}, {t2}={r['s2']}) — {r['title']}")
    conn.close()


def main():
    p = argparse.ArgumentParser(description="Motor de consulta y análisis del Corpus IA 2025-2027")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("resumen", help="Resumen general del corpus y dataset").set_defaults(func=cmd_resumen)

    pb = sub.add_parser("buscar", help="Búsqueda de texto completo (FTS5) con cita exacta de página")
    pb.add_argument("query", help="Término o frase FTS5 (ej. 'Costa Rica' o 'agentic AND productivity')")
    pb.add_argument("--doc", help="Filtrar por document_id (ej. DOC-14)")
    pb.add_argument("--limit", type=int, default=8)
    pb.set_defaults(func=cmd_buscar)

    pi = sub.add_parser("indicadores", help="Filtrar indicadores cuantitativos extraídos")
    pi.add_argument("--cap", help="Dimensión IA (CAP-01 a CAP-07)")
    pi.add_argument("--topic", help="Tópico (T01 a T14)")
    pi.add_argument("--doc", help="Documento (DOC-01 a DOC-22)")
    pi.add_argument("--geo", help="Texto en geografía (ej. 'Costa Rica', 'América Latina', 'Estados Unidos')")
    pi.add_argument("--tipo", help="Tipo epistemológico (observado_encuesta, observado_telemetria, estimado_econometrico, simulado_prospectivo, etc.)")
    pi.set_defaults(func=cmd_indicadores)

    pe = sub.add_parser("escenarios", help="Listar escenarios prospectivos comparados")
    pe.add_argument("--doc", help="Filtrar por documento")
    pe.set_defaults(func=cmd_escenarios)

    pa = sub.add_parser("comparar-alc", help="Cruzar adopción empresarial CEPAL con escenarios PIB BID por país")
    pa.add_argument("--pais", help="Filtrar país (ej. 'Costa Rica')")
    pa.set_defaults(func=cmd_comparar_alc)

    pc = sub.add_parser("cruce", help="Ver qué documentos cruzan dos tópicos (puntaje ≥ 2)")
    pc.add_argument("tema1", help="Ej. T01")
    pc.add_argument("tema2", help="Ej. T03")
    pc.set_defaults(func=cmd_cruce)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
