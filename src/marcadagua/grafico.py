from .core import robustez


def grafico_svg() -> str:
    cenarios = robustez()
    W, H, base, topo = 920, 440, 350, 90
    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        f'<rect width="{W}" height="{H}" fill="#241a3d"/>',
        '<text x="40" y="46" font-family="Georgia,serif" font-size="24" fill="#e9e2ff">ARA 946 — robustez da marca de brinquedo</text>',
        '<text x="40" y="70" font-family="monospace" font-size="13" fill="#b7a8e0">simulação rotulada · acordo de bits por cenário (1,00 = todos os bits)</text>',
        f'<line x1="60" y1="{base}" x2="880" y2="{base}" stroke="#8f7fd4" stroke-width="2"/>',
    ]
    for i, c in enumerate(cenarios):
        x = 90 + i * 160
        h = c["acordo_bits"] * (base - topo)
        cor = "#57d9a3" if c["detectada"] else "#e05d5d"
        p += [
            f'<rect x="{x}" y="{base - h:.1f}" width="84" height="{max(h, 3):.1f}" fill="{cor}"/>',
            f'<text x="{x + 42}" y="{base - max(h, 3) - 10:.1f}" text-anchor="middle" font-family="monospace" font-size="15" fill="#e9e2ff">{c["acordo_bits"]:.2f}</text>',
            f'<text x="{x + 42}" y="{base + 24}" text-anchor="middle" font-family="Georgia,serif" font-size="13" fill="#e9e2ff">{c["cenario"]}</text>',
            f'<text x="{x + 42}" y="{base + 44}" text-anchor="middle" font-family="monospace" font-size="12" fill="{cor}">{"detecta" if c["detectada"] else "não detecta"}</text>',
        ]
    p += ['<text x="40" y="424" font-family="monospace" font-size="12" fill="#b7a8e0">verde = quadro lido · vermelho = quadro perdido (limpeza/ruído vencem o brinquedo)</text>',
          "</svg>", ""]
    return "\n".join(p)
