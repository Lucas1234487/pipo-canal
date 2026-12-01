# Brief CORREÇÃO (Sonnet) — fila/2026-12-01_C. 1 rodada, mínimo de tokens (<80k). Não mude fala nem roteiro. Use o gen_cenas.py desta pasta + kit2d/moldes/C.py (não reescreva).
Achados do QA (detalhes em qa_claude.md, só leia os trechos citados; quadros: extraia só os segundos citados):
1. 26–30 s: neto "sentado no braço" da poltrona fica atrás da vó, perna dentro do armário, sem sombra -> reposicione (em pé no tapete ao lado, com sombra).
2. 22–24 s: neto pequeno translúcido com bolo flutuando sobre a cabeça -> bolo na mão dele ou na mesa.
3. Roupas do armário parecem pílulas/balões -> desenhe como cabides com camisa/casaco reconhecíveis.
4. Bolinhas de naftalina (4 círculos) e livro "se desmanchando" sem sombra/apoio -> bolinhas numa prateleira/saquinho, livro apoiado/caindo com sombra (ou "flutua": motivo no cenas.json); relógio e quadros de parede com sombra leve de parede.
5. Pipo na quina do braço da poltrona sem sombra de contato; objeto rosa com vapor no tapete é ilegível e não liga com a fala -> sombra na Pipo; remova ou redesenhe o objeto rosa.
6. Texto "SÓ ELA NÃO SENTE" cobre o relógio no quadro 0 (mova o texto/relógio); gato cortado na borda aos 26 s; fita de cheiro cobre o rosto da vó aos 28 s.
7. Som: master em -15,2 LUFS; leve ao alvo -14 (+1 dB) sem estourar (pico <= -1 dBTP).
Depois: re-render, compose, qa_check, upload.mp4 novo, atualize meta.json (duração) e qa_sheet_pt.jpg; em qa_claude.md acrescente a seção "RECONFERÊNCIA" listando cada achado 1-7 como corrigido/não, com o segundo conferido. Se algum validador do molde pegou o problema, ajuste m.valida() para pegar (achado repetido vira checagem). Sem git push. Devolva só 6 linhas.
