# QA-Claude 2026-12-14_M (EN upload.mp4 + PT upload_pt.mp4), 720x1280, 19,5 s
VEREDITO: APROVA (reconferido após correção: "~" renderiza em EN e PT, T2 e T7, sem glifo quebrado; pílula nova do T1 "TIP YOUR CARRIER $20?" / "$20 PRO CARTEIRO?" legível, em y~0,11, sem cobrir rosto/Pipo/texto, não repete outra pílula).
CORRIGE anterior (glifo "▯" no sub): VERIFICADO. Sub ainda pequeno (~16 px), sugestão que não trava.
CORRIGE (rodada 1, RESOLVIDO)
1. Glifo quebrado (quadrado vazio "▯") no sub da pílula, EN e PT: o "≈" não existe na fonte da tela. EN T2 ~4,6-5,6 s: "USUAL: $20 ▯ R$ 115"; T7 ~14,6-17,7 s: "▯ R$ 115 · R$ 290". PT: "TÍPICO: US$ 20 ▯ R$ 115" (T2) e idem no T7.
   Correção exata: trocar "≈" por "~" (ou "=") nos textos_tela.sub (roteiro.json e roteiro_pt.json) e re-renderizar EN e PT. Se der, subir o sub de ~16 px para ~24 px (hoje quase ilegível), sem estourar a borda.

APROVA (conferido, sem rodada)
(a) Carimbo NO CASH (T4, 9-10,6 s): cai sobre a nota/mão do carteiro; a borda esquerda toca o ombro da pipoca, mas rosto e corpo da Pipo ficam visíveis. É o gag desenhado (Pipo estoura), não defeito. O alerta do qa_check não trava.
(b) meta: convite a se inscrever só em descricao (EN), descricao_pt_yt e comentario_fixado_pt_yt. descricao_pt e comentario_fixado_pt sem convite. OK.
(c) Fatos: USPS proíbe dinheiro, Venmo/Zelle e vale de bandeira (Visa); vale de loja/café até US$ 20 e teto US$ 50/ano, com 2 fontes USPS + Wide Open Country. "A quarter" = 27%, "norm" = mediana, sem "fired". Fala x tela batem. Sem logo USPS real.
(d) Sem barras/molduras laterais: tela cheia. Só sobras de 1-4 quadros do slide no corte (3,1 s e 4,0 s), transição, não moldura.
Legenda y 0,76 (<0,80), 60 px, não cobre rosto nem texto. Fala clara (Gemini + pronuncia ok), título cumprido, gancho A2 PASSA, sem verbo de pedido.

Sugestões (não travam): PT T2 diz "cento e quinze" sem moeda (dizer "cento e quinze reais"); "o Pix deles" é analogia solta ao Venmo; kit/gancho avisa burstiness baixa e abertura sem contradição.
