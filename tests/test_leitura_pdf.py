"""Regressão da extração de percentuais em PDFs sintéticos, sem dados reais."""
import ast
import logging
import re
import tempfile
import unittest
from pathlib import Path

from fpdf import FPDF
from pypdf import PdfReader


def carregar_extrator():
    source = Path(__file__).resolve().parents[1] / "Grafico-da-Utilizacao-dos-Robos.py"
    module = ast.parse(source.read_text(encoding="utf-8-sig"))
    node = next(n for n in module.body if isinstance(n, ast.FunctionDef)
                and n.name == "extract_percentage_from_pdf")
    scope = {"PdfReader": PdfReader, "re": re, "logging": logging}
    exec(compile(ast.Module(body=[node], type_ignores=[]), str(source), "exec"), scope)
    return scope["extract_percentage_from_pdf"]


class TestExtracaoPdf(unittest.TestCase):
    def test_percentual_com_virgula_decimal(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "demo.pdf"
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(0, 10, "Total de Ordens do Robô: 5 (62,50%)")
            pdf.output(str(path))
            self.assertEqual(carregar_extrator()(str(path)), "62,50%")

    def test_pdf_sem_indicador(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "demo.pdf"
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(0, 10, "Relatorio sintetico")
            pdf.output(str(path))
            self.assertIsNone(carregar_extrator()(str(path)))

    def test_arquivo_invalido_nao_interrompe_extracao(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "demo.pdf"
            path.write_bytes(b"not a pdf")
            self.assertIsNone(carregar_extrator()(str(path)))


if __name__ == "__main__":
    unittest.main()
