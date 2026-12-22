"""Recuento de las anotaciones de pliegos.

Lee `corpus/anotaciones-pliegos.csv` y saca las cifras que alimentan el bloque
«Avance» de `progress/ESTADO.md`: filas, `momento`, tramo propuesta→formalización,
severidad y la cautela de las listas. Además comprueba que el CSV está bien
formado y que `corpus/pliegos-a-leer.csv` declara el mismo número de filas.

Contar a mano acumulaba errores: el primer recuento con código encontró que el
tramo del pliego 1 tenía 4 filas según ESTADO.md y solo 2 marcadas en el CSV.

Uso:
    python3 scripts/corpus/recuento.py
    python3 scripts/corpus/recuento.py --anotaciones otra.csv --pliegos otra-lista.csv

Sale con código 1 si encuentra algún problema de formato o de coherencia.
"""

import argparse
import csv
import re
import sys
from collections import Counter

COLUMNAS = ["pliego", "documento", "clausula", "cita", "que_exige", "como_se_falla",
            "momento", "quien_controla", "severidad_intuitiva", "notas"]
MOMENTOS = ("admision", "valoracion", "ejecucion")
QUIEN = ("licitador", "organo", "tercero")
SEVERIDADES = ("alta", "media", "baja")

# La etiqueta que se pone en `notas` a las filas de admisión que caen entre la
# propuesta de adjudicación y la formalización. Se busca sin tildes ni flecha
# para tolerar «tramo propuesta-formalización» o «tramo: propuesta→…».
TRAMO = re.compile(r"tramo\W+propuesta", re.IGNORECASE)

# Filas que salen de una sola lista del pliego («una de las cinco causas de la
# lista de la cl.14»). Para la cautela de recuento, cada lista cuenta como una.
LISTA = re.compile(r"causas de la lista de la (cl\.?\s*[\d.]+)", re.IGNORECASE)


def lee_anotaciones(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        lector = csv.reader(f)
        cabecera = next(lector)
        filas = list(lector)
    return cabecera, filas


def valida(cabecera, filas):
    """Devuelve la lista de problemas de formato; vacía si el CSV es correcto."""
    problemas = []
    if cabecera != COLUMNAS:
        problemas.append(f"cabecera distinta de la esperada: {cabecera}")
        return problemas
    for n, fila in enumerate(filas, start=2):
        if len(fila) != len(COLUMNAS):
            problemas.append(f"línea {n}: {len(fila)} columnas en vez de {len(COLUMNAS)}")
            continue
        d = dict(zip(COLUMNAS, fila))
        if d["momento"] not in MOMENTOS:
            problemas.append(f"línea {n}: momento «{d['momento']}» no válido")
        if d["quien_controla"] not in QUIEN:
            problemas.append(f"línea {n}: quien_controla «{d['quien_controla']}» no válido")
        if d["severidad_intuitiva"] not in SEVERIDADES:
            problemas.append(f"línea {n}: severidad «{d['severidad_intuitiva']}» no válida")
        if not d["cita"].strip():
            problemas.append(f"línea {n}: cita vacía")
    return problemas


def cuenta(filas):
    """Cifras por pliego y totales. `filas` son dicts con las COLUMNAS."""
    por_pliego = {}
    for d in filas:
        p = por_pliego.setdefault(d["pliego"], {
            "filas": 0, "momento": Counter(), "severidad": Counter(), "tramo": 0})
        p["filas"] += 1
        p["momento"][d["momento"]] += 1
        p["severidad"][d["severidad_intuitiva"]] += 1
        if d["momento"] == "admision" and TRAMO.search(d["notas"]):
            p["tramo"] += 1

    total = {
        "filas": len(filas),
        "momento": Counter(d["momento"] for d in filas),
        "severidad": Counter(d["severidad_intuitiva"] for d in filas),
        "tramo": sum(p["tramo"] for p in por_pliego.values()),
    }

    # Cautela: las filas de admisión que salen de una misma lista cuentan como una.
    listas = Counter()
    for d in filas:
        m = LISTA.search(d["notas"])
        if d["momento"] == "admision" and m:
            listas[(d["pliego"], re.sub(r"\s+", "", m.group(1).lower()))] += 1
    sobrantes = sum(n - 1 for n in listas.values())
    total["admision_sin_listas"] = total["momento"]["admision"] - sobrantes
    total["filas_sin_listas"] = total["filas"] - sobrantes
    return por_pliego, total


def coherencia_con_lista(por_pliego, ruta_pliegos):
    """Compara las filas del CSV con `riesgos_anotados` de pliegos-a-leer.csv."""
    problemas = []
    with open(ruta_pliegos, encoding="utf-8", newline="") as f:
        declarados = {r["orden"]: r["riesgos_anotados"] for r in csv.DictReader(f)}
    for pliego, cifras in por_pliego.items():
        decl = declarados.get(pliego, "")
        if decl.strip() != str(cifras["filas"]):
            problemas.append(f"pliego {pliego}: el CSV tiene {cifras['filas']} filas y "
                             f"pliegos-a-leer.csv declara «{decl}»")
    return problemas


def orden_pliego(p):
    return int(p) if p.isdigit() else 999


def informe(por_pliego, total):
    lineas = ["Pliego  filas  admisión  valoración  ejecución  tramo  alta  media  baja"]
    for p in sorted(por_pliego, key=orden_pliego):
        c = por_pliego[p]
        lineas.append(f"{p:>6}  {c['filas']:>5}  {c['momento']['admision']:>8}  "
                      f"{c['momento']['valoracion']:>10}  {c['momento']['ejecucion']:>9}  "
                      f"{c['tramo']:>5}  {c['severidad']['alta']:>4}  "
                      f"{c['severidad']['media']:>5}  {c['severidad']['baja']:>4}")
    m, s = total["momento"], total["severidad"]
    lineas += [
        "",
        f"Pliegos anotados: {len(por_pliego)} de 10 · filas: {total['filas']}",
        f"momento: {m['admision']} de admisión, {m['ejecucion']} de ejecución, "
        f"{m['valoracion']} de valoración",
        f"tramo propuesta→formalización: {total['tramo']} de {m['admision']} de admisión",
        f"tramo por pliego: " + ", ".join(
            f"{por_pliego[p]['tramo']} del {p}" for p in sorted(por_pliego, key=orden_pliego)),
        f"cautela de listas: la admisión baja a {total['admision_sin_listas']} "
        f"de {total['filas_sin_listas']}",
        f"severidad: {s['alta']} de {total['filas']} son alta "
        f"({s['media']} media, {s['baja']} baja)",
    ]
    return "\n".join(lineas)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--anotaciones", default="corpus/anotaciones-pliegos.csv")
    ap.add_argument("--pliegos", default="corpus/pliegos-a-leer.csv")
    args = ap.parse_args(argv)

    cabecera, filas = lee_anotaciones(args.anotaciones)
    problemas = valida(cabecera, filas)
    if problemas:
        print("Problemas de formato:\n  " + "\n  ".join(problemas))
        return 1

    dicts = [dict(zip(COLUMNAS, f)) for f in filas]
    por_pliego, total = cuenta(dicts)
    print(informe(por_pliego, total))

    incoherencias = coherencia_con_lista(por_pliego, args.pliegos)
    if incoherencias:
        print("\nIncoherencias con la lista de pliegos:\n  " + "\n  ".join(incoherencias))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
