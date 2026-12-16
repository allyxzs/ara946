"""Marca d'água de brinquedo, rotulada: bits embutidos em texto e em pixels.

Texto: caracteres invisíveis U+200B (bit 0) e U+200C (bit 1) após a primeira
palavra. Pixels: bit menos significativo (LSB) de cada pixel procedural.
Formato do quadro: magia "A946" + 1 byte de tamanho + payload + 1 byte de
soma de verificação. É um modelo didático — marcas reais de IA usam
estatística de geração e são muito mais robustas; esta some se os caracteres
invisíveis forem removidos, e a demo mostra isso de propósito.
"""
from __future__ import annotations

import random

MAGIA = b"A946"
ZERO = "\u200b"  # bit 0
UM = "\u200c"    # bit 1
ROTULO = "simulação rotulada — marca d'água de brinquedo, não detecta conteúdo de IA real"


def _quadro(payload: str) -> bytes:
    dados = payload.encode("utf-8")
    if not dados or len(dados) > 255:
        raise ValueError("payload deve ter de 1 a 255 bytes em UTF-8")
    soma = sum(MAGIA + bytes([len(dados)]) + dados) % 256
    return MAGIA + bytes([len(dados)]) + dados + bytes([soma])


def _bits(dados: bytes) -> list[int]:
    return [(b >> (7 - i)) & 1 for b in dados for i in range(8)]


def _bytes_de_bits(bits: list[int]) -> bytes:
    saida = bytearray()
    for i in range(0, len(bits) - 7, 8):
        byte = 0
        for bit in bits[i:i + 8]:
            byte = (byte << 1) | bit
        saida.append(byte)
    return bytes(saida)


def _ler_quadro(bits: list[int]) -> dict:
    bruto = _bytes_de_bits(bits)
    if len(bruto) < 6 or bruto[:4] != MAGIA:
        return {"detectada": False, "payload": None, "motivo": "magia A946 não encontrada"}
    tamanho = bruto[4]
    if len(bruto) < 6 + tamanho:
        return {"detectada": False, "payload": None, "motivo": "quadro truncado"}
    dados = bruto[5:5 + tamanho]
    soma = sum(bruto[:5 + tamanho]) % 256
    if soma != bruto[5 + tamanho]:
        return {"detectada": False, "payload": None, "motivo": "soma de verificação não confere"}
    return {"detectada": True, "payload": dados.decode("utf-8"), "motivo": "quadro íntegro"}


# --- texto -------------------------------------------------------------
def embutir_texto(texto: str, payload: str) -> str:
    if not texto.strip():
        raise ValueError("texto vazio")
    invisivel = "".join(UM if bit else ZERO for bit in _bits(_quadro(payload)))
    partes = texto.split(" ", 1)
    return partes[0] + invisivel + (" " + partes[1] if len(partes) > 1 else "")


def detectar_texto(texto: str) -> dict:
    bits = [1 if c == UM else 0 for c in texto if c in (ZERO, UM)]
    resultado = _ler_quadro(bits)
    resultado.update({"bits_invisiveis": len(bits), "rotulo": ROTULO})
    return resultado


def remover_invisiveis(texto: str) -> str:
    return "".join(c for c in texto if c not in (ZERO, UM))


# --- imagem procedural (lista de pixels 0..255) -------------------------
def imagem_procedural(largura: int = 64, altura: int = 64) -> list[int]:
    """Degradê + círculo, determinístico, sem arquivo externo."""
    pixels = []
    for y in range(altura):
        for x in range(largura):
            valor = (x * 3 + y * 2) % 256
            if (x - 32) ** 2 + (y - 28) ** 2 < 15 ** 2:
                valor = (valor + 90) % 256
            pixels.append(valor)
    return pixels


def embutir_pixels(pixels: list[int], payload: str) -> list[int]:
    bits = _bits(_quadro(payload))
    if len(bits) > len(pixels):
        raise ValueError(f"imagem pequena: precisa de {len(bits)} pixels, tem {len(pixels)}")
    saida = list(pixels)
    for i, bit in enumerate(bits):
        saida[i] = (saida[i] & ~1) | bit
    return saida


def detectar_pixels(pixels: list[int]) -> dict:
    resultado = _ler_quadro([p & 1 for p in pixels])
    resultado.update({"pixels_lidos": len(pixels), "rotulo": ROTULO})
    return resultado


# --- robustez simulada ---------------------------------------------------
def robustez(payload: str = "gerado-por-ia:ara946", seed: int = 946) -> list[dict]:
    """Cenários determinísticos: original, ruído, corte e remoção."""
    texto = "O porto amanheceu calmo e a galeria abriu as portas para a mostra ficticia."
    marcado = embutir_texto(texto, payload)
    pixels = embutir_pixels(imagem_procedural(), payload)
    rng = random.Random(seed)
    ruidosos = [p ^ 1 if rng.random() < 0.02 else p for p in pixels]
    bits_originais = [p & 1 for p in pixels]
    bits_ruido = [p & 1 for p in ruidosos]
    n = len(_bits(_quadro(payload)))
    acordo = sum(a == b for a, b in zip(bits_originais[:n], bits_ruido[:n])) / n
    cortados = pixels[: int(len(pixels) * 0.75)]
    return [
        {"cenario": "texto marcado", "detectada": detectar_texto(marcado)["detectada"],
         "acordo_bits": 1.0, "nota": "payload lido de volta"},
        {"cenario": "texto sem invisiveis", "detectada": detectar_texto(remover_invisiveis(marcado))["detectada"],
         "acordo_bits": 0.0, "nota": "limpeza de caracteres apaga a marca de brinquedo"},
        {"cenario": "imagem LSB", "detectada": detectar_pixels(pixels)["detectada"],
         "acordo_bits": 1.0, "nota": "payload lido dos LSBs"},
        {"cenario": "imagem com ruido 2%", "detectada": detectar_pixels(ruidosos)["detectada"],
         "acordo_bits": round(acordo, 4), "nota": "ruído embaralha bits; sem correção de erro, o quadro falha"},
        {"cenario": "imagem cortada 25%", "detectada": detectar_pixels(cortados)["detectada"],
         "acordo_bits": 1.0, "nota": "marca no início sobrevive ao corte do fim (neste brinquedo)"},
    ]


def analisar(texto: str, payload: str) -> dict:
    marcado = embutir_texto(texto, payload)
    return {
        "rotulo": ROTULO,
        "payload": payload,
        "texto_original": texto,
        "caracteres_invisiveis": sum(1 for c in marcado if c in (ZERO, UM)),
        "deteccao_no_marcado": detectar_texto(marcado),
        "deteccao_apos_limpeza": detectar_texto(remover_invisiveis(marcado)),
        "robustez": robustez(payload),
    }


def resultado_demo() -> dict:
    texto = "O porto amanheceu calmo e a galeria abriu as portas para a mostra ficticia."
    r = analisar(texto, "gerado-por-ia:ara946")
    r.update({"agente": "ara946", "data_referencia": "2026-12-16",
              "rotulo_demo": "SIMULAÇÃO ROTULADA — texto e imagem fictícios, marca de brinquedo"})
    return r
