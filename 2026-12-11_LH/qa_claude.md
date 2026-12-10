VEREDITO: CORRIGE

QA-Claude do longo LH 11/12 (upload.mp4 e upload_pt.mp4: 1920x1080, 480,27 s, -15,1/-14,5 LUFS). 5 folhas de contato mais 1 de conferência.

REGRA DURA: nenhuma violação encontrada. Sem causa afirmada (fala 78 é hipótese com "may be/careful guess"), sem suicídio, Pipo não fala nem fica sobre corpo, sem verbo de pedido na narração/tela ("Remember/Keep/Picture" não são pedido de engajamento), sem obra protegida. Falas batem com fatos.md (fontes não reabertas). Sem preto, congelamento ou silêncio > 1,2 s.

CORREÇÕES (1 rodada, valem para EN e PT)
1. C1T6-C1T9, ~83-100 s: quem dirige é um busto de homem de boné azul, não a Agatha. Em kit2d/popup_1926.py (carro_1926, "motorista"), usar o chapéu cloche vinho e o rosto/vestido dela.
2. C1T12, 114,7-125 s: a fala cita casaco, mala e carteira, mas só o casaco aparece (a partir de ~119 s fica só o policial). Desenhar mala e carteira de motorista no carro até o fim da fala.
3. Legenda sobre o jornal, que é o foco (cobre parte do desenho): 0-1 s, C2T12 229,8-231,5 s, C3T4 258-265 s. Descer a legenda nesses trechos (y ~0,93) ou subir o jornal.
4. Descrição EN: "Related short: ..." está sem link. Pôr o URL ou tirar a linha. "Subscribe" na descrição pode ficar (o YouTube permite).
5. Miniatura descrita no meta.json não está na pasta. Gerar ou confirmar onde está antes de agendar.

GOSTO (não trava)
- Quadro 0: o livro pop-up ainda não abriu (sem castelo nem texto); em 0,5 s já está completo.
- Folhinhas "1926 / 26" (43,9 s) e "1928 / 28" (442,7 s) parecem dia do mês.
- C4T4 330-341 s: "jantar" sem mesa e sem blocos de anotação; todos em pé.
- C3T9 ~297 s: placa POLICE flutua no morro. C2T6 ~187 s: pés da fileira da frente cortados.
- Fala 4 promete "qual explicação sobrevive"; o fim responde "nenhuma sozinha" (payoff fraco).
- Tela final com texto só nos últimos 4,4 s; se usar elemento de tela final (mín. 5 s), ele começa em ~475 s.
- qa_report: alerta txt0 fora da zona segura (~476,3 s, 2 quadros de entrada), irrelevante.

## Decisão do Diretor (10/12): Rodada de correção aplicada
Motorista redesenhada como mulher de 1920; mala e carteira de motorista na cena do carro; "Related short" sem link e o pedido "Subscribe" saíram da descrição. Mantidos por gosto: legenda sobre a borda do jornal em 3 trechos, pop-up do quadro 0, folhinhas e placa.
VEREDITO FINAL: APROVA
