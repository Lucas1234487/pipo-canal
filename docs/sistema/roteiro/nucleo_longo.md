# Núcleo do longo (NL), carregado junto com nucleo.md

Base: `docs/sistema/longos/README.md` (decisões do Lucas, 07/12), `docs/diretor/pesquisa_longos_ingles/01_opus_arquitetura_longo.md` §3 e `moderador_r1.md` P4. Só o que MUDA em relação ao núcleo dos shorts; o resto vale como está.

Precedência: **nucleo_longo > nucleo > cartão de longo > espinha_longo > motor**. Em conflito vale o de cima.
- **Vale do núcleo dos shorts:** I1, I3, I4, G4, D1, D2, D4, P0, F4, V1 a V3.
- **Adaptados aqui:** I2 (→ LN1), G1 a G3 (→ LA1 a LA3), D3 (→ LN2), F1 (→ LF1), F3 e F5 (→ LF2), V4 (→ LT1).
- **Suspensos no longo:** L1 e L2 (sem loop) e F2 (o envio pesa pouco no longo; a interação vem dos re-ganchos).

## Formato e idioma
- **LX1** (12/12, Lucas: 6 a 9 min enquanto o canal não monetiza) Original (terça, 1 por semana): horizontal 16:9, **6 a 9 min** (kit/decupagem.py DUR_LONGO). Nunca esticado: conteúdo que não sustenta 6 min vira short, não longo. Quando o canal entrar no YPP, volta a 8 min ou mais (mid-roll). Compilado de domingo suspenso.
- **LX2** Palavras (estimado, a calibrar com o 1º longo): ritmo de documentário de ~140 a 160 palavras/min, ou seja ~850 a 950 palavras para 6 min e ~1.250 a 1.400 para 9 min. Medir no 1º longo: palavras / duração da fala no `timing.json`.
- **LX3** Nasce em inglês (I1). Depois do juiz, o roteirista escreve `roteiro_pt.json` (1 fala PT por fala EN, localizada; métrico/°C/R$) para a faixa PT do YouTube e a versão PT do Instagram/Facebook. A fala PT cabe na janela da EN, com ~15% de folga (moderador_r1, P6).

## Abertura
- **LA1** **Cold open: a promessa entregue ou encaminhada até 0:10**, com a cena mais forte do vídeo. Sem vinheta, logo, saudação ou "in this video" (G4). Se o longo nasceu de um short, os primeiros 10 s pagam (ou retomam com resposta à vista) a pergunta do short ligado.
- **LA2** Quadro 0 (G1 adaptado): o objeto, lugar ou situação do tema, grande e entendível no mudo, com emoção visível (de um personagem ou da Pipo reagindo pequena). Casa com a miniatura (objeto do tema em destaque, Pipo pequena reagindo) e com o título (pergunta ou contradição curta, até ~50 caracteres). Desencontro entre miniatura/título e os 10 primeiros segundos é a causa nº 1 de queda no início (pesquisa 01, §1.2).
- **LA3** **Mapa, até ~0:45:** uma frase diz o caminho ("Here's what happens, hour by hour…") e abre o **loop grande**: a pergunta que só o payoff fecha. O loop grande vai no contrato e no `capitulos.json`.

## Capítulos e re-ganchos
- **LC1** **4 a 6 capítulos** de ~1:20 a 2:00. Cada capítulo nasce de uma pergunta "que se manda a um amigo" e traz pelo menos **1 fato novo** (não é releitura de short).
- **LC2** Dentro do capítulo: mini-gancho → corpo ligado por "but/so" (D1) → mini-recompensa → **re-gancho** que abre o próximo.
- **LC3** **Re-gancho a cada 60 a 90 s:** nenhum trecho passa de 90 s sem lacuna nova, e a nova abre ANTES de a anterior fechar. Quebra visual (troca de lugar, mídia pronta, escala, mapa) ajuda, mas não substitui a lacuna.
- **LC4** Recapitulação de 1 frase a cada 2 capítulos (quem entrou agora, ou deixou rodando na TV, se reencontra).
- **LC5** Penúltimo capítulo = **virada ou escala**: o maior número, a reviravolta, o nível mais fundo.
- **LC6** O cartão diz se os capítulos ficam **ligados** (timestamps de capítulo na descrição; serve a explicativo, lista e busca) ou **desligados** (sem timestamps na descrição; história, contagem e revelação, em que pular quebra o setup). A estrutura interna em capítulos existe nos dois casos.
- **LC7** A estrutura VARIA entre longos (ordem, tipo de virada, abertura) e nunca repete a mesma situação com o mesmo desfecho: a política de jul/2026 desmonetiza o que "parece feito com template".

## Final
- **LF1** **Payoff:** fecha o loop grande do mapa com resposta concreta e 1 frase de sentido (moral só se for H, e em 1 frase). Nada de epílogo depois do payoff além da tela final.
- **LF2** **Tela final, últimos ~15 a 20 s:** o narrador lança a pergunta do PRÓXIMO longo (conteúdo, não engajamento: "Next: what happens if you never sleep?"), e a Pipo faz o gesto final na direção do elemento de vídeo da tela final (leva, empurra ou espia o quadro). Apontar para o próximo vídeo é permitido e esperado; F4 continua valendo inteiro (nenhum verbo de pedido de engajamento, nem gesto para botões). O "Subscribe" mora só na descrição. Pergunta final sem verbo de pedido (F5) é opcional.
- **LF3** **Sem loop** (L1/L2 suspensos): o longo termina; não emenda no começo.

## Pipo (trama secundária, decisão do Lucas)
- **LP1** A Pipo é **trama secundária, sem destaque**: está no ambiente, interage com ele e tem um mini-arco próprio e MUDO ao longo do vídeo (começa algo no cold open, complica no meio, resolve no payoff ou na tela final). Nunca tapa o assunto nem rouba o quadro do fato.
- **LP2** **Não fala** (P0): gesto, expressão e os sons próprios (pop, risadinha, "hmm"). Aparece no cold open, em cerca de 1 momento por capítulo e no fecho (frequência a calibrar com o 1º longo). Estoura (pop) só nas viradas grandes, não a cada capítulo.
- **LP3** Pequena na tela (régua da decupagem, Pipo 0,18 a 0,35) e nunca no corpo de ninguém (regra dura 4 de `decupagem.md`).

## Narrador
- **LN1** (12/12, Lucas: "1 narrador fixo do canal") Só o narrador fala, e é SEMPRE o mesmo em todo longo: `en-US-AndrewMultilingualNeural` (EN) e `pt-BR-AntonioNeural` (PT), o VOZ_PADRAO de `kit/idioma.py`. O público associa a voz ao canal; não variar por tema. Personagem com voz própria só se o cartão pedir, e nunca a Pipo.
- **LN2** Ritmo de TV (D3 adaptado): calmo e regular, sem pico de volume, unidades que se fecham (o longo funciona "rodando ao fundo"). A tela muda a cada ~3 a 8 s (não 1,5 a 3 s como no short); panorâmica e zoom lento valem como mudança.

## Mídia pronta (decisão do Lucas, item 18)
- **LM1** Além da animação do kit e das vozes de IA, pode entrar **mídia pronta de domínio público, CC0 ou CC BY** (com crédito na descrição), sem limite de proporção: usar a mais interessante e, se economizar processamento, melhor. CC BY-SA, NC, ND, "royalty free" sem licença clara e "achei no Google" ficam FORA.
- **LM2** Toda mídia pronta vai em `WORK/licencas.json`, item por item: `{id, arquivo, fonte_url, autor, licenca (PD|CC0|CC-BY-x.x), licenca_url, onde_usa (capítulo/trecho), credito}`. O crédito de todo CC BY vai na descrição. Formato provisório até o pipeline de licenças (item 4 do A FAZER do README dos longos).
- **LM3** Licença conferida NA PÁGINA DO ITEM, não do acervo (NASA, NOAA, Library of Congress, Smithsonian Open Access, Wikimedia Commons e afins têm itens de terceiros com outra licença). Sem logo ou marca, sem pessoa viva identificável, sem trecho de obra protegida (filme, série, jogo, música).
- **LM4** Fato central de cada capítulo com 2 fontes (D4), registradas em `fatos.md`; a mídia ilustra, não é fonte.

## Texto de tela, título e segurança
- **LT1** Legenda queimada palavra por palavra como nos shorts (a calibrar com o 1º longo se cansa em 10 min); título EN como pergunta ou contradição curta, até ~50 caracteres; hashtags com #PipoPop (sem #shorts no original).
- **LT2** V3 vale inteiro. Nos gêneros de borda sombria (mistério, iceberg, oceano, desastres, sobrevivência, lugares proibidos, medicina bizarra) o **terror fica desligado**: sem susto, sangue, corpo, vítima em foco ou crime recente.
- **LT3** Não é "made for kids": tom de documentário para adultos curiosos, sem cara de desenho infantil (fala infantil, cantiga, lição para criança).

## Bloco "contrato_longo" no roteiro.json (obrigatório)
```json
"contrato_longo": {
  "genero": "what-if-long",
  "tipo": "oC",
  "capitulos_ligados": true,
  "short_origem": null,
  "promessa_0_10": "the Earth stops spinning and everything not bolted down keeps going",
  "loop_grande": "Could anyone survive the first day?",
  "pipo_trama": "Pipo tries to keep a bowl of popcorn from sliding off the table, chapter after chapter",
  "narrador": "en-US-ChristopherNeural",
  "proximo_longo": "What happens to your body if you never sleep?"
}
```
`genero` é um slug de `cartoes_longo/INDICE.md`; `tipo` = oC (terça), oH (sexta) ou comp (domingo); `short_origem` = id do short ligado (ganha o "Related video") ou null.
