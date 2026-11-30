# Correção ep017 (1 rodada só) — achados do QA-Claude em /home/claude/2026-11-29_C/qa_claude.md
Aplique só no cenas.json/mixagem (falas não mudam), re-render, compose, qa_check APROVADO, novo upload.mp4 e meta.json (duracao):
1. 17,05 s: estouro audível no celular: +8 dB em pop2+p_4 na janela 17,0-17,3 s (ou duck da voz ali).
2. Quadro 0-1 s: Pipo espiga já visível desde 0 s; plaquinha "MAR"; fumacinha no pé; título do topo sem encostar no sol.
3. 2,5-4,1 s: mantenha os dois termômetros (vermelho na areia, azul no mar) e as plaquinhas, sem trocar de cor sobre o poste.
4. ~12,3 s: prancheta já entra com "CALOR ESPECÍFICO" (sem vazio); texto do topo nunca minúsculo.
5. 18,9-20,7 s: Pipo abaixo/fora das raias da corrida.
6. ~28,2 s: chinelo não cobre o texto do topo; sem texto duplicado.
7. 29-32 s: o amigo e a Pipo dão 2-3 saltos de verdade.
Extraia de novo os quadros 0,5 s, 3 s, 12,5 s, 17,1 s, 20 s, 28,2 s, 30 s e olhe. Apague frames/ no fim. Acrescente "Correção:" curta no bilhete. Sem commit.
Retorno: até 6 linhas (o que mudou, qa_check, tamanho, duração).
