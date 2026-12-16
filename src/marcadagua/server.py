import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import analisar, resultado_demo
from .web import PAGINA_HTML

PORTA_PADRAO = 9460


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *args):  # silêncio no terminal
        pass

    def _json(self, status, valor):
        corpo = json.dumps(valor, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        rota = self.path.split("?")[0]
        if rota == "/":
            corpo = PAGINA_HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif rota == "/api/health":
            self._json(200, {"ok": True, "agente": "ara946", "nome": "Marca d'Água de IA", "porta": PORTA_PADRAO})
        elif rota == "/api/demo":
            self._json(200, resultado_demo())
        elif rota == "/api/analisar":
            self._json(405, {"erro": "método não permitido"})
        else:
            self._json(404, {"erro": "rota desconhecida"})

    def do_POST(self):
        rota = self.path.split("?")[0]
        if rota != "/api/analisar":
            self._json(404 if rota not in ("/", "/api/health", "/api/demo") else 405,
                       {"erro": "rota desconhecida" if rota not in ("/", "/api/health", "/api/demo") else "método não permitido"})
            return
        try:
            tamanho = int(self.headers.get("Content-Length", "0"))
            if tamanho > 256 * 1024:
                raise ValueError("corpo grande demais (máx. 256 KB)")
            dados = json.loads(self.rfile.read(tamanho) or b"{}")
            texto, payload = dados.get("texto"), dados.get("payload", "gerado-por-ia:ara946")
            if not isinstance(texto, str) or not texto.strip():
                raise ValueError("campo 'texto' obrigatório")
            self._json(200, analisar(texto, payload))
        except Exception as e:  # noqa: BLE001 - devolve o erro ao cliente local
            self._json(400, {"erro": str(e)})


def criar_servidor(porta: int = PORTA_PADRAO) -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir(porta: int = PORTA_PADRAO) -> None:
    servidor = criar_servidor(porta)
    print(f"ARA 946 — cédula sob UV em http://127.0.0.1:{porta} (só nesta máquina)")
    servidor.serve_forever()
