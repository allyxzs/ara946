import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from marcadagua.core import (  # noqa: E402
    analisar, detectar_pixels, detectar_texto, embutir_pixels, embutir_texto,
    imagem_procedural, remover_invisiveis, resultado_demo, robustez,
)
from marcadagua.grafico import grafico_svg  # noqa: E402
from marcadagua.server import criar_servidor  # noqa: E402

TEXTO = "O porto amanheceu calmo e a galeria abriu as portas."


class TestTexto(unittest.TestCase):
    def test_ida_e_volta(self):
        marcado = embutir_texto(TEXTO, "gerado-por-ia:ara946")
        self.assertEqual(remover_invisiveis(marcado), TEXTO)  # invisível de verdade
        d = detectar_texto(marcado)
        self.assertTrue(d["detectada"])
        self.assertEqual(d["payload"], "gerado-por-ia:ara946")

    def test_texto_sem_marca_e_limpeza(self):
        self.assertFalse(detectar_texto(TEXTO)["detectada"])
        marcado = embutir_texto(TEXTO, "x")
        self.assertFalse(detectar_texto(remover_invisiveis(marcado))["detectada"])

    def test_payload_vazio_e_texto_vazio(self):
        with self.assertRaises(ValueError):
            embutir_texto(TEXTO, "")
        with self.assertRaises(ValueError):
            embutir_texto("  ", "x")

    def test_quadro_corrompido_falha_na_soma(self):
        marcado = list(embutir_texto(TEXTO, "gerado-por-ia:ara946"))
        idx = [i for i, c in enumerate(marcado) if c in ("\u200b", "\u200c")]
        ultimo = idx[-1]
        marcado[ultimo] = "\u200c" if marcado[ultimo] == "\u200b" else "\u200b"
        self.assertFalse(detectar_texto("".join(marcado))["detectada"])


class TestPixels(unittest.TestCase):
    def test_lsb_ida_e_volta_e_imagem_pequena(self):
        pixels = embutir_pixels(imagem_procedural(), "gerado-por-ia:ara946")
        d = detectar_pixels(pixels)
        self.assertTrue(d["detectada"])
        self.assertEqual(d["payload"], "gerado-por-ia:ara946")
        with self.assertRaises(ValueError):
            embutir_pixels([0, 1, 2], "payload grande demais para isto")

    def test_robustez_deterministica_e_honesta(self):
        r1, r2 = robustez(), robustez()
        self.assertEqual(r1, r2)
        por_nome = {c["cenario"]: c for c in r1}
        self.assertTrue(por_nome["texto marcado"]["detectada"])
        self.assertFalse(por_nome["texto sem invisiveis"]["detectada"])
        self.assertTrue(por_nome["imagem LSB"]["detectada"])
        self.assertFalse(por_nome["imagem com ruido 2%"]["detectada"])
        self.assertLess(por_nome["imagem com ruido 2%"]["acordo_bits"], 1.0)

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(resultado_demo(), resultado_demo())
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("robustez", grafico_svg())
        r = analisar(TEXTO, "gerado-por-ia:ara946")
        self.assertTrue(r["deteccao_no_marcado"]["detectada"])
        self.assertFalse(r["deteccao_apos_limpeza"]["detectada"])


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, rota):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{rota}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health_demo_pagina(self):
        _, corpo = self._get("/api/health")
        health = json.loads(corpo)
        self.assertEqual((health["ok"], health["agente"], health["porta"]), (True, "ara946", 9460))
        _, corpo = self._get("/api/demo")
        self.assertTrue(json.loads(corpo)["deteccao_no_marcado"]["detectada"])
        _, html = self._get("/")
        self.assertIn("Cédula sob a Luz UV", html)
        self.assertIn("SIMULAÇÃO ROTULADA", html)

    def test_post_analisar(self):
        pedido = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar",
            data=json.dumps({"texto": TEXTO, "payload": "gerado-por-ia:ara946"}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(pedido) as r:
            dados = json.loads(r.read())
        self.assertTrue(dados["deteccao_no_marcado"]["detectada"])


if __name__ == "__main__":
    unittest.main()
