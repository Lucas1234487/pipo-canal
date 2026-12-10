# QA-Claude, 2026-12-10_M (EN e PT, quadros x decupagem)
VEREDITO: CORRIGE

REGRA DURA: nenhuma violação (Pipo não fala nem fica sobre corpo; sem verbo de pedido; legenda não cobre rosto; 30% conferido hoje na página da Chewy).

Correções (1 rodada, EN e PT):
1. T1-T3 e T5 (0-9,9 s e 13,3-20,6 s): Pipo NÃO abraça o tronco; fica solta ao lado, apontando (ABRACA = "apontando", PIPO_W x=435 x tronco x=330). Pôr no tronco com os dois braços; no fim (19,7 s), soltar e inclinar a cabeça para os olhos de modo visível.
2. 0-3,5 s: árvore parece reta (rot=5). Inclinar bem (10-12 graus, balanço até ~14); é o gancho e o "pra quem manda".
3. 13,3-16,4 s: a fala diz "isn't the couch" e não há sofá; o dono aponta para a árvore. Desenhar o sofá e apontar para ele.
4. PT 0,15-3,4 s: "paredão" soa errado em pt-BR. Usar "É a parede de escalada do seu gato." (roteiro_pt, loop, TTS, legenda; conferir se cabe).
5. Menores: rabo solto dos galhos (5,5-6,4 s), encostar na folhagem; meia-lua amarela atrás da orelha do dono na vista de cima (10-13 s).
6. kit/gancho.py FALHA: decupagem.json acaba em 23,5 s e o vídeo tem 20,55 s; ajustar inicio/fim dos trechos ao timing.json (não muda o render).

Gosto (não trava): olhos verdes grandes demais para "detalhe de rever"; Gemini PT 5.8 (abaixo_do_qa).
Nota: 30% tem 1 fonte só em fatos.md (Chewy).
OK: versão PT (texto de tela e legenda), loop volta ao quadro 0, escala do dono coerente, texto no quadro 0.

## Decisão do Diretor (10/12)
Nenhuma regra dura violada. 1 rodada aplicada: árvore inclinada no gancho e no loop, Pipo junto do tronco, PT "parede de escalada", decupagem reancorada em 20,55 s (gancho.py PASSA). Mantidos por gosto: sofá fora de cena na fala (aparece na visão do alto), rabo e detalhe da orelha.
VEREDITO FINAL: APROVA
