# ARA 946 — Marca d'Água de IA

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo ARA 946">

**Conteúdo gerado, marcado de forma invisível — até a lâmpada UV acender.**

Uma marca d'água de brinquedo, **local e privada**: bits de um payload (`gerado-por-ia:ara946`) embutidos em caracteres invisíveis de um texto fictício e no bit menos significativo de uma imagem procedural. A demo detecta a marca de volta — e mostra, com honestidade, como limpeza de caracteres e ruído apagam o brinquedo. Simulação rotulada: **não detecta conteúdo de IA real**.

![print da cédula sob UV](assets/print.png)

## O que faz

- **Quadro com magia e soma de verificação** (`A946` + tamanho + payload + checksum): detecção só aceita quadro íntegro.
- **Texto**: bits viram U+200B/U+200C após a primeira palavra — o texto visível não muda um caractere.
- **Imagem procedural**: os mesmos bits vão para os LSBs dos pixels, sem arquivo externo.
- **Robustez simulada e determinística**: texto marcado, texto limpo, imagem LSB, ruído de 2% (seed fixa) e corte de 25% — com acordo de bits por cenário.
- **Interface-objeto**: papel-moeda com guilloché e fio de segurança que só brilha sob a luz UV; botão de limpeza apaga a marca na hora.
- **Gráfico determinístico** da robustez, gerado pelo próprio código.

![grafico](assets/grafico.svg)

## Demo (saída real, determinística e offline)

```console
$ ./bin/ara946 demo
ARA 946 — Marca d'Água de IA
SIMULAÇÃO ROTULADA — texto e imagem fictícios, marca de brinquedo

Texto fictício: O porto amanheceu calmo e a galeria abriu as portas para a mostra ficticia.
Payload embutido: gerado-por-ia:ara946 (208 caracteres invisíveis)
Detecção no texto marcado: ✓ gerado-por-ia:ara946
Após limpar invisíveis: ✗ magia A946 não encontrada

Robustez simulada (determinística):
  texto marcado            acordo de bits 1.00  detecta — payload lido de volta
  texto sem invisiveis     acordo de bits 0.00  não detecta — limpeza de caracteres apaga a marca de brinquedo
  imagem LSB               acordo de bits 1.00  detecta — payload lido dos LSBs
  imagem com ruido 2%      acordo de bits 0.98  não detecta — ruído embaralha bits; sem correção de erro, o quadro falha
  imagem cortada 25%       acordo de bits 1.00  detecta — marca no início sobrevive ao corte do fim (neste brinquedo)
```

## Como rodar

Requer Python 3.12+. Só biblioteca padrão, zero dependências.

```console
./bin/ara946 demo                          # demo determinística
./bin/ara946 analisar exemplo/marca.json   # embute e detecta no seu JSON
./bin/ara946 grafico assets/grafico.svg    # regenera o gráfico (byte a byte)
./bin/ara946 serve                         # cédula sob UV em http://127.0.0.1:9460
make check                                 # testes + gráfico + demo + exemplo
```

Formato do JSON: `{"texto": "...", "payload": "gerado-por-ia:..."}`. Veja `exemplo/marca.json`.

## API local (só 127.0.0.1:9460)

| Rota | O que devolve |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara946","porta":9460}` |
| `GET /api/demo` | análise da demo com robustez simulada |
| `POST /api/analisar` | `{"texto": "...", "payload": "..."}` → detecção antes/depois da limpeza |

## Testes

```console
python3 -m unittest discover -s tests -v   # 9 testes: ida e volta em texto e
                                           # pixels, corrupção, robustez,
                                           # determinismo e servidor
```

## Privacidade e limites honestos

- Roda só na sua máquina (`127.0.0.1`), sem rede externa, sem CDN, sem telemetria.
- **Simulação rotulada**: texto e imagem da demo são fictícios; a marca é um modelo didático.
- Marcas reais de IA usam estatística do processo de geração e correção de erro. Esta some com uma limpeza de caracteres invisíveis ou 2% de ruído — a demo mostra isso de propósito. Não use para decidir se algo foi gerado por IA.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
