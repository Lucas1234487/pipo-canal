# Correção ep018 (1 rodada só) — achados do QA-Claude em /home/claude/2026-11-29_M/qa_claude.md
Só cenas.json/mixagem (falas não mudam; NÃO mexa em aud/*.wav; NÃO mexa no meta.json além de "duracao" — o Diretor já trocou o título). Re-render, compose, qa_check APROVADO, novo upload.mp4 com pico <= -1 dBFS.
1. Contador do 37%: chega a 37% até 12,0 s (antes de "trinta e sete").
2. Contador de anos: termina em "+300 ANOS" até 22,3 s.
3. Chips "20 = 37%", "100 = 37%", "100 PESSOAS" (17,5-18,8 s): ampliar ~1,6x, legíveis no celular.
4. Pop do estouro (15,57 s): +3 dB (mantendo pico <= -1 dBFS).
5. Pipo sem encostar na barra (12,3 s), na plaquinha "CADA UM TIRA UM PAPEL" (10,5-11,5 s), no sticker "ERRADO!" (15,8 s) e nos botões finais (33,3 s): afaste.
Extraia de novo quadros 11,0 / 12,0 / 15,8 / 17,5 / 18,8 / 22,3 / 33,3 s numa folha qa_quadros/folha_corr.jpg e olhe. Apague frames/ no fim. "Correção:" curta no bilhete. Sem commit.
Retorno: até 6 linhas (o que mudou, qa_check, tamanho, duração, pico).
