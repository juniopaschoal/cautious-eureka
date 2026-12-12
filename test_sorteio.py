import subprocess
import sys
import unittest
from pathlib import Path


def executar(*argumentos):
    return subprocess.run(
        [sys.executable, str(Path(__file__).with_name("sorteio.py")), *argumentos],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True,
    )


class TestSorteio(unittest.TestCase):
    def test_um_nome_por_padrao(self):
        resultado = executar("Ana", "Bruno")
        self.assertEqual(resultado.returncode, 0)
        self.assertIn(resultado.stdout.strip(), ["1. Ana", "1. Bruno"])

    def test_sorteio_sem_repeticao(self):
        resultado = executar("-n", "2", " Ana ", "Maria Clara", "ANA")
        self.assertEqual(resultado.returncode, 0)
        nomes = [linha.split(". ", 1)[1] for linha in resultado.stdout.splitlines()]
        self.assertCountEqual(nomes, ["Ana", "Maria Clara"])

    def test_lista_ausente(self):
        self.assertEqual(executar().returncode, 2)

    def test_nome_em_branco(self):
        self.assertEqual(executar(" ").returncode, 2)

    def test_quantidade_zero(self):
        self.assertEqual(executar("-n", "0", "Ana").returncode, 2)

    def test_mais_sorteados_que_nomes_distintos(self):
        self.assertEqual(executar("-n", "2", "Ana", "ana").returncode, 2)


if __name__ == "__main__":
    unittest.main()
