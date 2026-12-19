# Juiz do roteiro: 2026-12-20_C "Peru dá sono por causa do triptofano" (rubrica de 8 itens, docs/sistema/roteiro/juiz.md)

Aplicado pelo próprio roteirista (sem agente separado), sobre o roteiro.json MESTRE EM PORTUGUÊS (desde 20/12 o vídeo nasce em PT; a faixa EN é roteiro_en.json). Tempos estimados a ~2,75 palavras/s (Antonio +4%), lead 0,15 e as pausas do roteiro: ~23,7 s.

## 1ª passada
1. Arregala no 1º segundo? **NÃO** no quadro 0: "a tia ao lado aponta o peru com cara de 'óbvio'" — o único rosto acordado não tinha emoção forte (G1 pede rosto com emoção; o tio está dormindo). Fala e tema passam: "Seu tio não apagou na mesa à toa. Foi o peru." (8 palavras na 1ª frase, "seu" + "não", o mito que todo mundo repete na ceia, AN11).
2. Esse é você? **SIM**: pra_quem_manda = o tio que dorme no sofá depois da ceia e culpa o peru; o título ("Seu tio apagou na ceia? Não foi o peru.") e a 1ª fala apontam para ele.
3. Tem virada? **SIM**: 1ª prova até 10 s ("O peru tem triptofano.", ~8 s); mito construído com 3 provas até "Caso encerrado." (~13,5 s, ~57%) e quebra seca "Só que frango tem quase o mesmo tanto."; o fato chega pela história do tio (AN9); a Pipo estoura num bocejo na mesma fala, com o prato dela vazio (arco 3/3, `arco_pipo` gravado).
4. Ninguém desliza? **SIM**: cada fala liga com "então/mas" (experiência -> porque triptofano -> e vira melatonina -> caso encerrado -> só que frango -> parmesão -> então de onde vem o sono -> ano que vem); o último quinto (prato cheio + fecho do arco) paga a lacuna e faria falta.
5. Paga e fecha em loop, com assinatura? **SIM**: paga "de onde vem o sono" (prato cheio: comida demais, carboidrato, vinho); loop "Ano que vem, alguém vai jurar:" -> "Seu tio não apagou na mesa à toa. Foi o peru."; último quadro = enquadramento do quadro 0; fecho do arco (caixa, pintinho, "EU QUERO UM AMIGO") ANTES da assinatura pula + pisca + estouro. Não é série (sem cartão F7, sem carimbo "Mito ou verdade?").
6. Fato com fonte? **SIM**: fatos.md F1-F5, cada um com 2+ fontes (Harvard Health, NPR, Live Science, McGill). "Frango tem quase o mesmo tanto" (HV, NPR, MG, LS); "parmesão, até mais" (MG; cheddar em LS e MG, usado no EN); "comida demais, carboidrato, vinho" (HV, NPR, LS, MG). A fala não diz "o peru não tem triptofano". Sem conselho de saúde.
7. O título cumpre? **SIM**: 39 caracteres, escrito antes da fala; a fala entrega que não foi o peru e diz o que foi.
8. Regra dura limpa? **SIM**: sem verbo de pedido na fala e na tela; a Pipo não fala; pintinho sem sofrimento (caixa com furinhos, aberta com cuidado); sem veto do cartão myth-busting; sem tema proibido; nenhuma frase de IA.

## Revisão (a única permitida)
Item 1: o quadro 0 passa a ter a tia de frente, "olhos arregalados e sobrancelhas lá em cima, aponta o peru (rosto com emoção, G1)". Nenhuma fala mudou.

## 2ª passada
1. **SIM** (rosto com emoção desde 0 s, tio roncando de boca aberta + peru fumegando + Pipo carimbada com prato gigante: a cena estranha está no quadro 0). Itens 2 a 8 sem mudança: **SIM**.

**Resultado: APROVADO.** `python3 kit/gancho.py fila/2026-12-20_C` = 0 (avisos: sem decupagem.json e sem cenas.json, das próximas passadas).

Riscos que ficam para a decupagem: o fecho do arco (caixa -> pintinho -> carta -> aninha -> assinatura) cabe em ~5 s (falas 8 e 9); a caixa entra já na fala 7, atrás da Pipo dormindo, para dar tempo. Pintinho = bicho galinha em escala ~0,06 (não existe pintinho no kit2d); caixa = caixa_papelao (sala_vo) + selo (correio_h); carimbo da testa igual ao do H.
