# Brief CORREÇÃO TÉCNICA (Sonnet) — fila/2026-12-01_H, antes dos QAs. <90k tokens. Não mude a fala. Use gen_cenas.py desta pasta + kit2d/moldes/H.py.
Falhas do qa_check/guardrails (relatório do produtor anterior):
1. Pipo cortada na borda em 591 quadros e rosto/corpo coberto pela legenda (>35%): suba a Pipo (pipo_em y bem acima de 1600), afaste da borda, escala adequada; apoie em móvel/chão com sombra.
2. Texto t1 "10 ANOS NO ELEVADOR" fora da zona segura (quadros 903-1020): encurte/mova.
3. Rosto do homem na faixa da legenda (36 amostras): ajuste a câmera.
4. Quadro 0/1: guardrails exige texto de conflito de 3+ palavras até 0,3 s (ex.: "NINGUÉM ABRE A 702" no topo, curto). Mantenha o plot visível sem som.
5. Duração 58,3 s está ok (45–75).
Reforce em m.valida() (H.py) as checagens que falharam (Pipo cortada na borda, texto em zona insegura) se ainda não pegavam, com teste. Depois: gen_cenas -> render (background, ~200 s) -> compose -> reencode 720x1280 (-b:v ~400k) com ganho/alimiter para -14 LUFS, pico <= -1 dBTP -> qa_check APROVADO -> de dentro de fila/: python3 ../kit/guardrails.py 2026-12-01_H (só devem faltar avaliacao_gemini.md e qa_claude.md). Confira você mesmo 6 quadros ao longo do vídeo (portas só no chão/parede, escala, nada no teto). Atualize meta.json (duração) e qa_sheet_pt.jpg. Apague intermediários grandes. Sem git. Devolva 6 linhas.
