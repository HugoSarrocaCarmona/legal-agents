"""Añade a `corpus/anotaciones-pliegos.csv` las filas de un pliego exportadas del anotador.

El anotador (artifact con base de datos, colección `anotaciones`) se exporta con
ArtifactData `query` + `out_dir`, que deja un JSON por documento. Este script los
lee, los ordena y los añade al final del CSV con las 10 columnas del corpus.

Uso:
    python3 scripts/corpus/anexa_anotaciones.py DIR_EXPORT --pliego 8
    python3 scripts/corpus/anexa_anotaciones.py DIR_EXPORT --pliego 8 --orden id3,id1,id2

Sin `--orden`, las filas van por `creado` (el orden en que se anotaron). Se niega
a añadir si el CSV ya tiene filas de ese pliego: cerrar dos veces duplicaría.
"""

import argparse
import csv
import glob
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recuento import COLUMNAS  # noqa: E402


def limpia(valor):
    """Una celda por línea: los saltos de línea del anotador se vuelven espacios."""
    return re.sub(r"\s*\n\s*", " ", "" if valor is None else str(valor)).strip()


def lee_export(directorio):
    docs = {}
    for ruta in glob.glob(os.path.join(directorio, "**", "*.json"), recursive=True):
        with open(ruta, encoding="utf-8") as f:
            d = json.load(f)
        docs[os.path.splitext(os.path.basename(ruta))[0]] = d.get("data", d)
    return docs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("export", help="directorio del out_dir de ArtifactData")
    ap.add_argument("--pliego", required=True)
    ap.add_argument("--orden", help="ids separados por comas; por defecto, por `creado`")
    ap.add_argument("--csv", default="corpus/anotaciones-pliegos.csv")
    args = ap.parse_args(argv)

    docs = {k: d for k, d in lee_export(args.export).items() if str(d.get("pliego")) == args.pliego}
    if not docs:
        print(f"No hay documentos del pliego {args.pliego} en {args.export}")
        return 1
    if args.orden:
        orden = args.orden.split(",")
        faltan = set(docs) - set(orden)
        if faltan or set(orden) - set(docs):
            print(f"--orden no coincide con el export. Sobran o faltan: {faltan ^ (set(orden) - set(docs))}")
            return 1
    else:
        orden = sorted(docs, key=lambda k: str(docs[k].get("creado", "")))

    with open(args.csv, encoding="utf-8", newline="") as f:
        previo = f.read()
    if any(r and r[0] == args.pliego for r in csv.reader(io.StringIO(previo))):
        print(f"El CSV ya tiene filas del pliego {args.pliego}: no se añade nada.")
        return 1

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    for k in orden:
        w.writerow([limpia(docs[k].get(c)) for c in COLUMNAS])
    with open(args.csv, "w", encoding="utf-8", newline="") as f:
        f.write(previo if previo.endswith("\n") else previo + "\n")
        f.write(buf.getvalue())
    print(f"Añadidas {len(orden)} filas del pliego {args.pliego} a {args.csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
