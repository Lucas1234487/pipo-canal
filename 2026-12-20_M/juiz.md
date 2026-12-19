# Juiz do roteiro: 2026-12-20_M "Papai Noel: magia ou mentira?" (rubrica de 8 itens, docs/sistema/roteiro/juiz.md)

Aplicado pelo próprio roteirista (sem agente separado), sobre o roteiro.json MESTRE EM PORTUGUÊS (a faixa EN é roteiro_en.json). Tempos estimados a ~2,75 palavras/s (Antonio +4%), lead 0,15 e as pausas do roteiro: ~23,4 s, 62 palavras.

## 1ª passada
1. Arregala no 1º segundo? **NÃO** na fala: "Dizer que o Papai Noel existe: é magia ou é mentira?" é impessoal; a 1ª fala não fala com "você" (G2). Quadro 0 e tema passam: pai flagrado de barba postiça com o presente na mão, olhos arregalados, mãe de braços cruzados (estranho e entendível no mudo); é a briga que o casal já teve em dezembro (AN11).
2. Esse é você? **SIM**: pra_quem_manda = o marido ou a esposa do outro lado da briga; o título ("O casal briga: Papai Noel é magia ou mentira?") e a fala 2 ("Na sua casa, isso divide o casal.") apontam para ele.
3. Tem virada? **SIM**: momento forte até 10 s (cena grandiosa da sala partida ao meio, ~4,3 s; 1º argumento ~7 s); virada ~14 s (60%): "E quem já descobriu? A maioria seguiu confiando nos pais." derruba o lado que parecia ganhar, e a fala 6 devolve um ponto ao outro lado (sem vencedor). A Pipo estoura na fala 5, quando o prato está vazio e surgem as duas trilhas de farelo (`arco_pipo` epílogo gravado).
4. Ninguém desliza? **SIM**: divide o casal -> "mentira, diz um" -> "magia, diz o outro" -> "e quem já descobriu?" -> "mas quanto mais capricharam..." -> "todo dezembro, a dúvida volta:". Cada fala responde a anterior; o último quinto (fala 6) é o ponto que impede a vitória da "magia" e faria falta.
5. Paga e fecha em loop, com assinatura? **SIM**: a lacuna ("magia ou mentira?") é paga com o que aconteceu com quem descobriu: a confiança costuma ficar, a tristeza cresce com o tamanho da história (os dois lados têm base, como pede o aval). Loop "Todo dezembro, a dúvida volta:" -> 1ª fala; último quadro = enquadramento do quadro 0; assinatura pula + pisca + estouro no último segundo. Não é série (sem F7).
6. Fato com fonte? **SIM**: fatos.md F2-F5 com 2+ fontes cada (EurekAlert/Exeter, CBS, UT Dallas, Psychology Today, McGill OSS, Thompson Rivers, Live Science). O ensaio de 2016 não é chamado de estudo e nem é citado na fala; sem números na fala; "a maioria" e "mais tristeza" sem porcentagem.
7. O título cumpre? **SIM**: 45 caracteres, escrito antes da fala; a fala entrega o casal e os dois lados, com dado.
8. Regra dura limpa? **SIM**: sem verbo de pedido na fala e na tela (a tela final é pergunta de rever, "Farelo na barba do pai… ou na lareira?"); a Pipo não fala; nada do proibido do cartão would-you-rather (sem voto, "tell me", morte, doença, violência); sem religião (tradição cultural); nenhuma criança em cena; sem frase de IA.

## Revisão (a única permitida)
Item 1: a 1ª fala passa a "Você jura que o Papai Noel existe: é magia ou mentira?" (11 palavras, "você" + "mentira"; o "jura" já põe o espectador no lugar do pai do quadro 0). O loop e o EN ("You swear Santa is real: magic, or a lie?") acompanham. Nenhuma outra fala mudou.

## 2ª passada
1. **SIM**. Itens 2 a 8 sem mudança: **SIM**.

**Resultado: APROVADO.** `python3 kit/gancho.py fila/2026-12-20_M` = 0 (62 palavras, 1ª frase 11; avisos só de decupagem.json e cenas.json, das próximas passadas).

Riscos para a decupagem: (a) trilhas de farelo e barba postiça não existem prontas no kit2d (barba = humano `barba: true` + cor clara; farelo = pontinhos, adereço pequeno novo); (b) a lofi `sala` não tem porta desenhada: a 2ª trilha sai pela borda do quadro (o arco falava em "porta"; trocado por isso, registrar na linha do arco); (c) pintinho = bicho galinha em escala ~0,06, como no C; (d) prato de biscoitos = prato_monte com `n` descendo 6 -> 0; (e) estouro = chuva de pipoca + flash (ela já é pipoca), "câmera lenta" = congela + treme.
