"""Pruebas de coherencia para el análisis del IPC de Lima. Solo biblioteca estándar."""
import csv
import unittest
from decimal import Decimal
from analisis import BASE, calcular, centimos, leer


class PruebasIPC(unittest.TestCase):
    def setUp(self):
        self.datos = leer()
        self.filas = list(calcular(self.datos))

    def test_ano_base(self):
        periodo, indice, _, costo, poder, tasa = self.filas[0]
        self.assertEqual((periodo, indice), ("2021-12", Decimal("100")))
        self.assertEqual(costo, Decimal("1000"))
        self.assertEqual(costo, poder)
        self.assertIsNone(tasa)

    def test_poder_de_compra_final(self):
        _, _, _, costo, poder, _ = self.filas[-1]
        self.assertEqual(centimos(costo), "1158.90")
        self.assertEqual(centimos(poder), "862.89")
        self.assertEqual(centimos((1 - poder / Decimal("1000")) * 100), "13.71")

    def test_tasa_oficial_y_aproximacion_2024(self):
        periodo, _, oficial, _, _, aproximada = self.filas[3]
        self.assertEqual(periodo, "2024-12")
        self.assertEqual(centimos(oficial), "1.97")
        self.assertEqual(centimos(aproximada), "1.96")

    def test_detecta_tasa_inconsistente(self):
        fecha, indice, _ = self.datos[-1]
        self.datos[-1] = (fecha, indice, Decimal("4"))
        with self.assertRaises(ValueError):
            list(calcular(self.datos))

    def test_tabla_exportada(self):
        with (BASE / "resultados.csv").open(encoding="utf-8", newline="") as f:
            tabla = list(csv.reader(f))[1:]
        self.assertEqual(len(tabla), len(self.filas))
        for linea, fila in zip(tabla, self.filas):
            self.assertEqual(linea, [fila[0], *["" if v is None else centimos(v) for v in fila[1:]]])


if __name__ == "__main__":
    unittest.main()
