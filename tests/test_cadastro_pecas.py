"""Regressão isolada da leitura CSV, sem executar a programação de ordens."""
import ast
import io
import unittest
from pathlib import Path

import pandas as pd


def carregar_funcao():
    arquivo = Path(__file__).resolve().parents[1] / "Relatorio-das-Ordens-dos-Robos.py"
    arvore = ast.parse(arquivo.read_text(encoding="utf-8-sig"))
    funcao = next(n for n in arvore.body if isinstance(n, ast.FunctionDef) and n.name == "carregar_pecas_robo")
    modulo = ast.Module(body=[funcao], type_ignores=[])
    escopo = {"pd": pd}
    exec(compile(modulo, str(arquivo), "exec"), escopo)
    return escopo["carregar_pecas_robo"]


class TestCadastroPecas(unittest.TestCase):
    def test_preserva_zeros_e_distingue_codigos(self):
        dados = io.StringIO("id;tempo\n00123;5\n123;6\n")
        self.assertEqual(carregar_funcao()(dados), [{"id": "00123", "tempo": 5}, {"id": "123", "tempo": 6}])

    def test_codigo_alfanumerico(self):
        dados = io.StringIO("id;tempo\nA001;7\n")
        self.assertEqual(carregar_funcao()(dados), [{"id": "A001", "tempo": 7}])


if __name__ == "__main__":
    unittest.main()
