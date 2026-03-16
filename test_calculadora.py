import unittest
from calculadora import sumar

class TestCalculadora(unittest.TestCase):

    def test_suma(self):
        resultado = sumar(2, 3)
        self.assertEqual(resultado, 5)

if __name__ == "__main__":
    unittest.main()