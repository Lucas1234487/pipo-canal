# Espinha E20 (M e C): kishōtenketsu em 4 tempos

18 a 26 s, até **66 palavras em EN** (estimado a ~2,8 palavras/s, recalibrar no piloto; PT antigo: 62). No máximo 3 beats depois do gancho.

1. **Ki, 0-2 s:** rosto + "you" + contradição; a lacuna fica clara (G1-G4).
2. **Shō, 2-9 s:** "so": a situação aprofunda; a Pipo vive, não explica (D1-D3).
3. **Ten, 9-18 s:** "but": o inesperado que muda o sentido do Ki; a Pipo estoura. Sem virada real, troque o Ten; não estique o Shō.
4. **Ketsu, 18 s ao fim:** a resposta paga a lacuna (F1); nos últimos ~1,5 s, o pedido da Pipo: GESTO dela + pergunta do narrador ou da tela (a Pipo não fala; F3-F5).

**Reconexão (L1, L2):** a última fala fica incompleta e a 1ª fala a completa (fim "...and that's why" + começo "your grandma can't smell her own house"). O pedido vem logo antes da frase-ponte ou como gesto sobre ela; o último quadro repete o quadro 0.

## Story Loop compacto (11/12; OBRIGATÓRIO no C/M desde 12/12, kit/story_loop.py dá FALHA sem ele)
Um loop só, sobre os 4 tempos: Ki = em jogo + grande pergunta (dois lados plausíveis, perto de 50/50); Ten = finta; Ketsu = paga e o novo gancho é a frase-ponte do loop. Se usar, grave `"story_loop": [{...}]` (1 item) no roteiro.json; o juiz cobra o item 15 só quando o campo existe.

## Lote 2 (11/12)
No C/M, o pico de 90 vem no Ten, até 10 s; e vale a regra do frase a frase (cada fala responde a anterior e abre a próxima). Registre `"motor_gancho"` (lista em espinha_60s.md).
