import argparse
import json
import sys

from . import __version__
from .core import analisar, resultado_demo
from .grafico import grafico_svg
from .server import PORTA_PADRAO, servir


def _imprimir(r: dict) -> None:
    print("ARA 946 — Marca d'Água de IA")
    print(r.get("rotulo_demo", r["rotulo"]))
    print(f"\nTexto fictício: {r['texto_original']}")
    print(f"Payload embutido: {r['payload']} ({r['caracteres_invisiveis']} caracteres invisíveis)")
    d = r["deteccao_no_marcado"]
    print(f"Detecção no texto marcado: {'✓ ' + d['payload'] if d['detectada'] else '✗ ' + d['motivo']}")
    limpo = r["deteccao_apos_limpeza"]
    print(f"Após limpar invisíveis: {'✓' if limpo['detectada'] else '✗ ' + limpo['motivo']}")
    print("\nRobustez simulada (determinística):")
    for c in r["robustez"]:
        print(f"  {c['cenario']:<24} acordo de bits {c['acordo_bits']:.2f}  "
              f"{'detecta' if c['detectada'] else 'não detecta'} — {c['nota']}")
    print("\nLimite honesto: é um brinquedo didático; não detecta conteúdo de IA real.")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="ara946", description="Marca d'água de IA de brinquedo, local e rotulada.")
    parser.add_argument("--version", action="version", version=f"ara946 {__version__}")
    sub = parser.add_subparsers(dest="comando")
    sub.add_parser("demo", help="demo determinística offline")
    p_analisar = sub.add_parser("analisar", help="embute e detecta a marca num JSON {texto, payload}")
    p_analisar.add_argument("arquivo")
    p_grafico = sub.add_parser("grafico", help="SVG da robustez simulada")
    p_grafico.add_argument("arquivo", nargs="?")
    p_serve = sub.add_parser("serve", help="cédula sob UV em 127.0.0.1:9460")
    p_serve.add_argument("--porta", type=int, default=PORTA_PADRAO)
    args = parser.parse_args(argv)
    try:
        if args.comando == "demo":
            _imprimir(resultado_demo())
        elif args.comando == "analisar":
            with open(args.arquivo, encoding="utf-8") as f:
                dados = json.load(f)
            _imprimir(analisar(dados["texto"], dados.get("payload", "gerado-por-ia:ara946")))
        elif args.comando == "grafico":
            svg = grafico_svg()
            if args.arquivo:
                with open(args.arquivo, "w", encoding="utf-8") as f:
                    f.write(svg)
            else:
                sys.stdout.write(svg)
        elif args.comando == "serve":
            servir(args.porta)
        else:
            parser.print_help()
    except (ValueError, KeyError, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0
