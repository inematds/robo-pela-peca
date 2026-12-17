"""Testes do kit/ficha.py. Rodar: python3 -m unittest discover -s tests -v"""
import copy
import io
import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "kit"))
import ficha  # noqa: E402

EXEMPLO = RAIZ / "kit" / "exemplos" / "vision60.json"


def carrega():
    return json.loads(EXEMPLO.read_text(encoding="utf-8"))


class TestFicha(unittest.TestCase):
    def test_exemplo_valido(self):
        self.assertTrue(ficha.validar(carrega()))

    def test_analise_do_exemplo(self):
        a = ficha.analisar(carrega())
        self.assertEqual(len(a["itens"]), 2)
        self.assertEqual(a["promessas"], 0)
        self.assertEqual(a["sem_fonte"], 0)
        cauda = a["itens"][0]
        self.assertEqual(cauda["pct"], 1.8)          # 0,9 kg de 51 kg
        self.assertTrue(cauda["outro_fabricante"])

    def test_braco_nao_age_sozinho(self):
        txt = ficha.relatorio(carrega())
        self.assertIn("não diga que age sozinho", txt)

    def test_virgula_decimal_em_pt_e_ponto_em_en(self):
        self.assertIn("0,9 kg", ficha.relatorio(carrega(), "pt"))
        self.assertIn("0.9 kg", ficha.relatorio(carrega(), "en"))
        self.assertIn("0,9 kg", ficha.relatorio(carrega(), "es"))

    def test_promessa_sem_prova_e_sem_fonte(self):
        f = carrega()
        f["pecas"].append({"nome": "garra mágica", "funcao_nova": "subir parede", "prova": "so_promessa"})
        a = ficha.analisar(f)
        self.assertEqual(a["promessas"], 1)
        self.assertEqual(a["sem_fonte"], 1)
        self.assertEqual(a["funcoes"], 2)            # promessa não conta como função nova
        txt = ficha.relatorio(f)
        self.assertIn("PROMESSA", txt)
        self.assertIn("sem fonte", txt)

    def test_campos_obrigatorios(self):
        for apagar in ("nome", "funcao_nova", "prova"):
            f = carrega()
            del f["pecas"][0][apagar]
            with self.assertRaises(ficha.FichaInvalida):
                ficha.validar(f)
        f = carrega()
        f["pecas"] = []
        with self.assertRaises(ficha.FichaInvalida):
            ficha.validar(f)

    def test_valores_errados(self):
        f = carrega()
        f["pecas"][0]["prova"] = "boato"
        with self.assertRaises(ficha.FichaInvalida):
            ficha.validar(f)
        f = carrega()
        f["pecas"][0]["controle"] = "telepatia"
        with self.assertRaises(ficha.FichaInvalida):
            ficha.validar(f)
        f = carrega()
        f["pecas"][0]["peso_kg"] = -1
        with self.assertRaises(ficha.FichaInvalida):
            ficha.validar(f)

    def test_main_estrito(self):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(ficha.main([str(EXEMPLO), "--estrito"]), 0)
        tmp = RAIZ / "tests" / "_tmp_promessa.json"
        f = carrega()
        f["pecas"].append({"nome": "x", "funcao_nova": "y", "prova": "so_promessa", "fonte": "z"})
        tmp.write_text(json.dumps(f), encoding="utf-8")
        try:
            with redirect_stdout(out), redirect_stderr(err):
                self.assertEqual(ficha.main([str(tmp), "--estrito"]), 1)
                self.assertEqual(ficha.main([str(tmp)]), 0)
        finally:
            tmp.unlink()

    def test_main_ficha_invalida(self):
        tmp = RAIZ / "tests" / "_tmp_invalida.json"
        tmp.write_text('{"robo": "x"}', encoding="utf-8")
        err = io.StringIO()
        try:
            with redirect_stdout(io.StringIO()), redirect_stderr(err):
                self.assertEqual(ficha.main([str(tmp)]), 2)
            self.assertIn("Ficha inválida", err.getvalue())
        finally:
            tmp.unlink()


if __name__ == "__main__":
    unittest.main()
