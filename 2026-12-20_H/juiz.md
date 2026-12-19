# Juiz do roteiro: 2026-12-20_H "A menina que foi pelo correio" (rubrica de 8 itens, docs/sistema/roteiro/juiz.md)

Aplicado pelo próprio roteirista (sem agente separado), sobre o roteiro.json MESTRE EM PORTUGUÊS (desde 20/12 o vídeo nasce em PT, Lucas 19/12; a faixa EN é roteiro_en.json). A 1ª versão (mestre EN) usou a única revisão permitida (fala 4, exagero sem fonte); a versão PT só reescreveu idioma e tempos, sem novo NÃO.

## Passada no mestre PT
1. Arregala no 1º segundo? **SIM**: quadro 0 = balconista de 1914 de olhos arregalados com a folha de selos e a menina de costas com selos no casaco. A 1ª frase ("Os pais mandaram ela pra casa da vó pelo correio.", 10 palavras) é o gancho do aval; "você" + mito vêm na fala 2 ("Você já viu esse post. Não pode ser verdade."), contradição "não" na abertura. Tema que a pessoa já repete (posts virais checados).
2. Esse é você? **SIM**: pra_quem_manda = a mãe ou o pai que ameaça "vou te despachar pra casa da vó"; o título ("Vou te despachar pra vó!" Em 1914, despacharam.) e a última fala apontam para ele.
3. Tem virada? **SIM**: até 10 s, "que agência de correio pesa criança?"; mito ("é lenda de internet") construído com 3 provas até 24,9 s (40% de ~62 s, tempo estimado) e quebra seca em "Só que alguém fez."; o carimbo DEVOLVER AO REMETENTE cai na Pipo e ela estoura na mesma fala (arco 2/3).
4. Ninguém desliza? **SIM**: cada fala abre a seguinte; o último quinto (a proibição que não pegou) é o 2º loop e faria falta.
5. Paga e fecha em loop, com assinatura? **SIM**: paga como e por quanto (53 centavos x trem); loop "Então, quando sua mãe ameaçar te despachar pra vó, lembra:" -> "Os pais mandaram ela pra casa da vó pelo correio."; pula + pisca + estouro no último segundo (decupagem T17). Não é série.
6. Fato com fonte? **SIM**: cada fato com 2+ fontes em fatos.md (data, Grangeville, 53 centavos no casaco, 73 mi/117 km, parente do correio, limite de 50 lb/~23 kg, proibição pelo Postmaster General, Flórida -> Virgínia por 15 centavos cerca de um ano depois); idade, peso exato e 720 mi fora da fala. "Um parente do correio" = "a relative who worked on Railway Mail trains" (PolitiFact, History, Mystic).
7. O título cumpre? **SIM**: 49 caracteres; a fala entrega que em 1914 mandaram mesmo.
8. Regra dura limpa? **SIM**: sem verbo de pedido na fala e na tela (o "manda" só existe no corpo, "mandaram ela", não é pedido); a Pipo não fala; a menina nunca em saco, caixa ou balança; sem veto do cartão; R84 cumprido (fala 9 com campo "fala": Grêinjvil, Aidarrou, Mêi).

**Resultado: APROVADO.** `python3 kit/gancho.py fila/2026-12-20_H` = 0 (só aviso de cenas.json, do produtor); `python3 -I kit/decupagem.py fila/2026-12-20_H` = 0.
