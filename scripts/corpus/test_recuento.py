"""Pruebas de recuento.py. Ejecutar con: python3 -m unittest scripts/corpus/test_recuento.py"""

import csv
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import recuento  # noqa: E402


def fila(pliego, momento, severidad="alta", notas="", quien="licitador", cita="«texto»"):
    return [pliego, "PCAP", "cl. 1", cita, "exige", "falla", momento, quien, severidad, notas]


class CuentaTest(unittest.TestCase):

    def setUp(self):
        self.filas = [
            fila("1", "admision", notas="tramo propuesta→formalización"),
            fila("1", "admision", notas="tramo: propuesta-formalización"),
            fila("1", "ejecucion", severidad="media", notas="tramo propuesta→formalización"),
            fila("9", "admision", notas="una de las cinco causas de la lista de la cl.14"),
            fila("9", "admision", notas="una de las cinco causas de la lista de la cl. 14"),
            fila("9", "admision", notas="una de las cinco causas de la lista de la cl.14"),
            fila("10", "valoracion", severidad="baja"),
        ]
        self.dicts = [dict(zip(recuento.COLUMNAS, f)) for f in self.filas]

    def test_totales(self):
        por_pliego, total = recuento.cuenta(self.dicts)
        self.assertEqual(total["filas"], 7)
        self.assertEqual(total["momento"]["admision"], 5)
        self.assertEqual(total["momento"]["ejecucion"], 1)
        self.assertEqual(total["momento"]["valoracion"], 1)
        self.assertEqual(total["severidad"]["alta"], 5)
        self.assertEqual(por_pliego["1"]["filas"], 3)

    def test_tramo_solo_cuenta_admision_y_tolera_variantes(self):
        # La fila de ejecución con la etiqueta no cuenta: el tramo es de admisión.
        por_pliego, total = recuento.cuenta(self.dicts)
        self.assertEqual(por_pliego["1"]["tramo"], 2)
        self.assertEqual(total["tramo"], 2)

    def test_cautela_de_listas(self):
        # Tres filas de la misma lista del pliego 9 cuentan como una.
        _, total = recuento.cuenta(self.dicts)
        self.assertEqual(total["admision_sin_listas"], 3)
        self.assertEqual(total["filas_sin_listas"], 5)


class ValidaTest(unittest.TestCase):

    def test_detecta_valores_fuera_de_vocabulario(self):
        filas = [fila("1", "adjudicacion"), fila("1", "admision", severidad="muy alta"),
                 fila("1", "admision", quien="mesa"), fila("1", "admision", cita=" ")]
        problemas = recuento.valida(recuento.COLUMNAS, filas)
        self.assertEqual(len(problemas), 4)

    def test_detecta_columnas_de_menos(self):
        problemas = recuento.valida(recuento.COLUMNAS, [fila("1", "admision")[:9]])
        self.assertEqual(len(problemas), 1)

    def test_csv_correcto_no_da_problemas(self):
        self.assertEqual(recuento.valida(recuento.COLUMNAS, [fila("1", "admision")]), [])


class CoherenciaTest(unittest.TestCase):

    def test_compara_con_pliegos_a_leer(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False,
                                         encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["orden", "riesgos_anotados"])
            w.writerow(["1", "3"])
            w.writerow(["9", "2"])
            ruta = f.name
        try:
            por_pliego = {"1": {"filas": 3}, "9": {"filas": 3}}
            problemas = recuento.coherencia_con_lista(por_pliego, ruta)
            self.assertEqual(len(problemas), 1)
            self.assertIn("pliego 9", problemas[0])
        finally:
            os.remove(ruta)


if __name__ == "__main__":
    unittest.main()
