import unittest


def avaliar_expressao(expressao: str) -> str:
    if not expressao.strip():
        raise ValueError("Expressão vazia")
    resultado = eval(expressao)
    return str(resultado)


class TestCalculadoraLogica(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(avaliar_expressao("2+3"), "5")

    def test_subtracao(self):
        self.assertEqual(avaliar_expressao("10-4"), "6")

    def test_multiplicacao(self):
        self.assertEqual(avaliar_expressao("6*7"), "42")

    def test_divisao(self):
        self.assertEqual(avaliar_expressao("20/4"), "5.0")

    def test_divisao_por_zero(self):
        with self.assertRaises(ZeroDivisionError):
            avaliar_expressao("5/0")


if __name__ == "__main__":
    unittest.main()