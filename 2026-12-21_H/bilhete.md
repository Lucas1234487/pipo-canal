# Bilhete do produtor: 2026-12-21_H (Spot the clue ep. 2, parte 1)
Desvios da decupagem (trecho Tn: pedido X, feito Y):
- T1/T3/T10-T12: pedido vovó "de joelhos"; feito vovó em pé de mãos na cabeça (sem pose ajoelhada no motor).
- T6-T8: pedido saco/pano/caixa "na mão" e Pipo/pintinho "só cabeça atrás"; feito objeto ao lado do corpo e pintinho inteiro ao lado da Pipo (mesma posição nos 3 álibis). Lugares: rua sem "padaria" e cozinha sem pia (cenários da biblioteca); Davi atrás do balcão. Os 3 álibis têm 5,96 s e a mesma câmera (pausas das falas A e B alongadas no roteiro.json para igualar à fala C).
- T9: pedido pan x 0,22 -> 0,80 zoom 1,3; feito pan x 0,36 -> 0,64 zoom 1,4, curva linear, deriva 0 (a câmera não sai do mundo de 1080 px). Objetos presente/cadeira com pano/saco com escala 0,85 e os 3 passam no mesmo pan; cupom "20:14" desenhado no saco (~30 px na tela, sem destaque, sem som, música constante). Saco só aparece no T9 (nunca no T2).
- T1: presente e pano não aparecem (só no T2 e no T9 como pedido); netos com escala 0,72 (decupagem 0,6) para não virarem só cabeça atrás da mesa; legendas movidas (T1 .22, T2 .28, T5 .30, T6-8 .27, T9 .26, T10 .30, T11 .22, T12 .175) por causa dos rostos; "RESPOSTA AMANHÃ" em y .285.
- T11/T12: asa do pintinho = objeto asa_leque (cúpula de penas) baixo o bastante para a Pipo (pipoca de chapéu e lupa) aparecer por cima; estouro da assinatura = pula + pisca + flash + treme + chuva de pipoca no último segundo (chuva atrás dos personagens para não cobrir o rosto).
- Sons: tilintar, "hmm", pano, gole e penas são pops/whooshes da biblioteca; sem tique de relógio.
- Pipo na tela com escala 0,34 (>=0,28). Pintinho 0,85.
- Faixa EN: kit/faixa_en.py falhou 3x (edge-tts ConnectionClosedBeforeAudio, close code 1006); roteiro_en.json pronto, rodar em outra sessão.
- Áudio: limiter extra (alimiter 0,63) depois do compose: pico -3,9 dBFS no final_pt, -3,4 no upload.
- Novo no kit: kit2d/pista_h.py (+ teste kit2d/testes/pista_h/) registrado em render2d.py.
