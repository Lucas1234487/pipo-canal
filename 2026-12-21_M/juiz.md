# Juiz do roteiro: 2026-12-21_M "O tio que cata a fruta do panetone tem razão?" (rubrica de 8 itens, docs/sistema/roteiro/juiz.md)

Aplicado pelo próprio roteirista em modo cego (lendo só o roteiro.json, o núcleo, a espinha E20 e o cartão would-you-rather), sobre o roteiro MESTRE EM PORTUGUÊS. Tempos estimados a ~2,75 palavras/s (Antonio +4%), lead 0,15 e pausas de 0,1: ~22,5 s; 62 palavras pelo kit/gancho.py (teto 62).

## 1ª passada
1. Arregala no 1º segundo? **SIM**: quadro 0 = o tio de frente, olhos apertados, com uma PINÇA tirando uma frutinha da fatia, montinho colorido na borda do prato, a prima encarando de faca no ar e um pintinho maior que a Pipo bicando o montinho (estranho e entendível no mudo). 1ª fala: "Você cata a frutinha do panetone? Não é frescura, é briga." (você + contradição, sem número, sem saudação). Tema que a pessoa já viveu na ceia (AN11), contado como choque à mesa e não como gosto (AN4b).
2. Esse é você? **SIM**: pra_quem = o tio que cata as frutinhas e faz montinho; o título ("O tio que cata a fruta do panetone tem razão?") e a fala 2 apontam para ele; pra_quem_manda = o primo/prima do outro lado da mesa.
3. Tem virada? **SIM**: momento forte até 10 s (montanha de frutinhas ~4,3 s; virada ~9,2 s): "Só que, nas compras do Brasil, dá quase empate" desmonta a expectativa de que um lado ganha. A Pipo (arco "O pintinho cresce", ep. 2/3) estoura nessa fala, quando as torres empatam.
4. Ninguém desliza? **SIM**: briga -> o tio (argumento) -> a prima rebate (argumento) -> "só que" o número -> "ninguém ganha" (a troca) -> "sobra a pergunta". Cada fala responde a anterior; cortar a fala 5 deixaria a lacuna sem pagar.
5. Paga e fecha em loop, com assinatura? **SIM**: "tem razão?" é pago com "ninguém ganha: o montinho de um é a sobremesa do outro" (sem vencedor, como pede o aval). Loop "E, na sua ceia, sobra a pergunta:" -> 1ª fala; último quadro = enquadramento do quadro 0; assinatura pula + pisca + estouro. Não é série (sem F7).
6. Fato com fonte? **SIM**: 44% x 42,6% em InfoMoney e GKPB (e 44% x 43% na própria Worldpanel); a fala diz "nas compras" e "quase empate" (volume de compra, não "preferência"; não "empate técnico"). As falas 2 e 3 são opinião atribuída a personagem.
7. O título cumpre? **SIM**: 45 caracteres, escrito antes da fala; a fala responde (os dois lados têm ponto, ninguém ganha).
8. Regra dura limpa? **SIM**: nenhum verbo de pedido na fala nem na tela ("E o seu montinho, é de quê?" é pergunta); a Pipo não fala; nada do proibido do cartão (sem voto, sem "tell me", sem morte/doença/violência); sem marca; sem "receita original"; sem religião (ceia como costume); o pintinho não come chocolate; nenhuma criança em cena; sem frase de IA.

## Revisão
Nenhuma (todos SIM na 1ª passada).

**Resultado: APROVADO.** `python3 kit/gancho.py fila/2026-12-21_M` = 0 (62 palavras, 1ª frase 6 até o '?'; avisos só de decupagem.json e cenas.json). `python3 kit/story_loop.py` = 0.

Riscos para o produtor: (a) gotas de chocolate catadas = GOTA do biscoitos_m num prato_monte (o prato_monte desenha passas: para o tio, trocar a cor das passas por cubinhos coloridos é adereço pequeno opcional); (b) pinça na mão do tio = item de mão (humano2 mao_d/item_d; se não houver pinça, garfo); (c) torres de montinho na virada = o prato_monte com escala/altura animada, sem infográfico; (d) grão de milho que a Pipo tira de si = 1 quadradinho MILHO_GRAO (biblioteca.py) na mão dela; (e) pintinho grande = bicho galinha ~0,32 (C de hoje terminou em 0,28).
