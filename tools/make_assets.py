#!/usr/bin/env python3
"""Print + demo.gif do ARA 946: cédula que revela a marca sob luz UV."""
import os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def fonte(caminho, tamanho):
    return ImageFont.truetype(caminho, tamanho)


def cena(w, h, uv=False):
    img = Image.new("RGB", (w, h), (23, 16, 43))
    d = ImageDraw.Draw(img)
    d.text((50, 44), "A Cédula sob a Luz UV", font=fonte(SERIF, 38), fill=(233, 226, 255))
    d.text((50, 92), "ARA 946 · Marca d'Água de IA · simulação rotulada",
           font=fonte(SANS, 18), fill=(183, 168, 224))
    x0, y0, x1, y1 = 70, 150, w - 70, h - 150
    fundo = (36, 26, 61) if uv else (220, 232, 216)
    tinta = (233, 226, 255) if uv else (29, 58, 42)
    d.rectangle([x0, y0, x1, y1], fill=fundo, outline=(143, 127, 212) if uv else (63, 125, 92), width=4)
    for r in range(150, 30, -24):  # guilloché concêntrico
        cx, cy = x1 - 190, (y0 + y1) // 2
        d.ellipse([cx - r, cy - r, cx + r, cy + r],
                  outline=(87, 217, 163) if uv else (120, 160, 130), width=2)
    for y in range(y0, y1, 26):  # fio de segurança
        d.rectangle([x0 + 64, y, x0 + 80, y + 13],
                    fill=(87, 217, 163) if uv else (138, 143, 152))
    d.text((x0 + 120, y0 + 34), "SÉRIE ARA946 · Nº 000946", font=fonte(MONO, 17), fill=tinta)
    d.text((x0 + 118, y0 + 66), "946", font=fonte(SERIF, 84), fill=tinta)
    d.text((x0 + 120, y1 - 118), "O porto amanheceu calmo e a galeria", font=fonte(SERIF, 20), fill=tinta)
    d.text((x0 + 120, y1 - 88), "abriu as portas para a mostra ficticia.", font=fonte(SERIF, 20), fill=tinta)
    if uv:
        d.text((x0 + 120, y1 - 52), "✦ MARCA UV: gerado-por-ia:ara946 ✦",
               font=fonte(MONO, 19), fill=(87, 217, 163))
    rotulo = "luz UV acesa — payload detectado ✓" if uv else "luz comum — marca invisível"
    d.rectangle([w // 2 - 320, h - 104, w // 2 + 320, h - 52], fill=(16, 10, 32), outline=(143, 127, 212))
    d.text((w // 2, h - 78), rotulo, font=fonte(MONO, 17),
           fill=(150, 240, 200) if uv else (216, 204, 255), anchor="mm")
    return img


def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    cena(1200, 760, uv=True).save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = [cena(900, 570, uv=False), cena(900, 570, uv=False),
               cena(900, 570, uv=True), cena(900, 570, uv=True),
               cena(900, 570, uv=True), cena(900, 570, uv=False)]
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=700, loop=0)
    print("assets/print.png e assets/demo.gif gerados")


if __name__ == "__main__":
    main()
