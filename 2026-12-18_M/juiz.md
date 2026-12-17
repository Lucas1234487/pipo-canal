# Juiz do roteiro: 2026-12-18_M (auto-crítica do roteirista, rubrica de 8 itens de docs/sistema/roteiro/juiz.md)

Limite honesto: rodado pelo próprio roteirista, no mesmo contexto (não houve juiz em contexto separado). 1 revisão feita (item 6); nenhuma outra.

## 1ª passada
1. **Arregala os olhos no 1º segundo?** SIM. Quadro 0: pai de pijama arrastando a árvore enfeitada para a porta e a avó agarrada no topo, cabo de guerra no ar, rosto da avó de olhos arregalados; entendível no mudo. 1ª fala "Your tree comes down the twenty-sixth. Or the sixth. Pick a side." fala com "you". Ressalva: a frase tem duas datas (G1/G2 pedem não abrir com número/data); a pessoa ("Your tree") vem antes da data e o gancho foi dado pelo aval. `gancho.py` só avisa "abertura sem contradição" (a contradição é entre datas, não "não é X, é Y").
2. **Esse é você?** SIM. pra_quem = "the relative who drags the tree out at 7 a.m. on December 26th" (e quem não deixa tocar antes do dia 6); título "Your tree comes down Dec 26 or Jan 6?" e 1ª fala apontam para ele.
3. **Tem virada?** SIM. Pico em "But in one poll, just sixteen percent did." (~palavra 25, ~9,3 s estimado a 2,8 palavras/s + lead/pausas): o time "sensato" do dia 26 é a minoria; Pipo estoura ali. 2ª virada: o time "preguiçoso" de fevereiro tem a regra mais antiga.
4. **Ninguém desliza no meio?** SIM. so (time 26 varre) -> but (só 16%) -> e os outros? 61% esperam, a vó diz que dá azar -> "Why?" doze dias desde 567 -> but (fevereiro não é preguiça: Inglaterra medieval) -> so (ninguém está errado). Ponto mais fraco: a fala 5 é a mais explicativa; fica porque responde o "por quê" aberto pela fala 4 e abre a pergunta "e fevereiro?".
5. **Paga e fecha em loop, com assinatura?** SIM. Paga a lacuna "26 ou 6?" com os três lados e "nobody's wrong"; loop "So nobody's wrong. Which means, at your house," -> "Your tree comes down the twenty-sixth..."; último trecho volta ao enquadramento do quadro 0 com o gesto da Pipo e pula + pisca + estouro. Não é série: sem cartão F7.
6. **Fato com fonte?** NÃO. "Sixty-one percent wait for January sixth. Earlier is bad luck." exagera a fonte: a enquete Bob Vila não pergunta o motivo, e a frase dá a entender que os 61% esperam por causa do azar. (Os outros fatos: enquete em Bob Vila + WJLA/Sinclair, que reproduz a mesma enquete, não pesquisa independente; 567 em History.com + Christian History Institute; 2 de fevereiro na Inglaterra medieval em Wikipedia + Ancient Origins; superstição em Wikipedia + Countryfile.)
7. **O título cumpre?** SIM. "Your tree comes down Dec 26 or Jan 6?" (37 caracteres), tirado do gancho do aval antes de escrever as falas; o vídeo entrega os dois lados (e o terceiro).
8. **Regra dura limpa?** SIM. Sem verbo de pedido no áudio e na tela (a tela final é só a pergunta "Dec 26, Jan 6 or Feb 2?"); Pipo não fala; sem igreja, Reis Magos, Jesus ou concílio na fala/tela (só "567" e "medieval England"); sem vencedor. Ressalva: "Pick a side" no gancho é o dilema do cartão would-you-rather, não pedido de voto nem de comentário (o cartão veta "pedir voto, comentário ou tell me"); está na 1ª fala, não no final.

## Revisão (1, localizada, só o item 6)
- Fala 4: "Sixty-one percent wait for January sixth. Earlier is bad luck." -> "Sixty-one percent wait for January sixth. Grandma says earlier is bad luck." (a crença vai para a personagem; PT: "A vó jura: antes dá azar.").
- Para manter 66 palavras: fala 2 "sweeps up the needles" -> "sweeps the needles"; fala 3 "just sixteen percent do that" -> "just sixteen percent did".
- fatos.md F2 registra a revisão.

## 2ª passada
1 SIM · 2 SIM · 3 SIM · 4 SIM · 5 SIM · 6 SIM · 7 SIM · 8 SIM. **Aprovado (8/8) após 1 revisão.**
`python3 kit/gancho.py fila/2026-12-18_M` = 0 (PASSA, 0 falha, 3 avisos: abertura sem "não é X, é Y"; sem decupagem.json; sem cenas.json).
