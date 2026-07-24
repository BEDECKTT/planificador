import unittest

from herramientas import validar_nombre


class HerramientasTests(unittest.TestCase):
    def test_agrega_extension_y_normaliza(self):
        self.assertEqual(validar_nombre("Mi proyecto 1"), "Mi_proyecto_1.txt")

    def test_elimina_intento_de_recorrer_directorios(self):
        self.assertEqual(validar_nombre("../../secreto"), "secreto.txt")

    def test_rechaza_nombre_vacio(self):
        with self.assertRaises(ValueError):
            validar_nombre("...")


if __name__ == "__main__":
    unittest.main()
