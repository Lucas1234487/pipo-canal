# Núcleo do roteirista (N0), sempre carregado

Precedência: **núcleo > cartão > espinha > motor > modificador**; em conflito vale o de cima. Os outros arquivos citam o ID, não repetem a regra.

## Idioma (desde 08/12, decisão do Lucas de 07/12)
- **I1** O vídeo NASCE EM INGLÊS, para o público dos EUA: fala, texto na tela, título e descrição em EN. Depois o roteirista escreve a versão PT (`roteiro_pt.json`): faixa de áudio PT no YouTube e vídeo PT no Instagram/Facebook. Localizada, não traduzida.
- **I2** Voz: só o NARRADOR fala. O roteirista escolhe `"voz"` (en-US) e `"voz_pt"` (pt-BR) na lista de `kit/idioma.py` (VOZES), a mais adequada ao tema (documentário sério, casual leve, feminina animada...). Varie entre vídeos.
- **I3** Unidades: na fala EN e em destaque na tela, as dos EUA (pés, milhas, °F, US$); na tela, a convertida (métrico, °C, R$) logo ao lado, menor e em cor apagada (`"sub"`). Na fala PT, só métrico/°C/R$.
- **I4** Texto de tela sempre nas duas línguas: `{"en": "...", "pt": "..."}`. O PT costuma ser mais longo: a fala PT pode encurtar a ideia para caber na janela da fala EN.

## Gancho
- **G1** Quadro 0: rosto com emoção num lugar de verdade, entendível no mudo. Nunca abre com número, data, US$/R$, ordem, infográfico ou tela de celular.
- **G2** 1ª fala para "you" (até 10 palavras em EN; até 12 em PT) com contradição curta ("it's not X, it's Y" / "não é X, é Y").
- **G3** Uma lacuna só, pequena e específica, clara até 2 s.
- **G4** Nunca "did you know", "part N", saudação, "today I/we", "in this video" (PT: "você sabia", "parte N", "hoje eu/vamos").

## Desenvolvimento
- **D1** Teste do "but/so" ("mas/então"): cada beat se liga ao anterior por "but" ou "so"; beat que só cabe com "and then" sai.
- **D2** O corpo entrega o que o gancho prometeu.
- **D3** Algo muda na tela a cada 1,5 a 3 s; a Pipo nunca fica parada enquanto a voz fala e estoura no pico da virada.
- **D4** Fato central com 2 fontes (fatos.md); sem fonte, sai. M sem tragédia.

## Final e pedido da Pipo
- **P0** **A PIPO NÃO FALA.** Ela só faz gesto, expressão e os sons curtos PRÓPRIOS dela (pop, risadinha, "hmm"), gerados uma vez e reaproveitados (sfx no cenas.json/decupagem, nunca no roteiro de fala). Nenhuma fala do roteiro é dela.
- **F1** O final paga a lacuna do G3 com resposta concreta. Sem epílogo.
- **F2** Interação prioritária: **ENVIO + REVER**. Fica claro pra quem a pessoa manda (um tipo de pessoa) e há um detalhe real que recompensa rever.
- **F3** Pedido da Pipo: um só, **dentro do loop, nos últimos ~1,5 s**: um **GESTO da Pipo** + (opcional) uma **pergunta dita pelo narrador ou escrita na tela**. Sem verbo de pedido.
- **F4** Proibido no áudio e no texto da tela, nas duas línguas. EN: comment, like (this/it/if), share, tag, save, send this to, subscribe, follow (Pipo/me/for more), vote, "drop a…", "in the comments", "1 or 2", emoji. PT: comenta, curte, compartilha, marca, salva, manda (pra quem), vota, segue, se inscreve, "1 ou 2", emoji. Gesto nunca aponta para os botões.
- **F5** Permitido: pergunta de rever com detalhe que existe no vídeo ("Did you spot the kernel in the corner?"), pedido de conselho ("Help me: do I open it or not?"), desafio ("I knew. Did you?"), gesto sem fala.

## Loop
- **L1** Todo vídeo fecha em loop: a última fala emenda na 1ª; o último quadro repete cenário e enquadramento do quadro 0; sem cartão final, fade ou silêncio.
- **L2** O final fecha a lacuna L e abre L', que o recomeço responde. Grave `"loop": [última frase, 1ª frase]` (no EN; a versão PT faz o mesmo emendado em PT).

## Voz
- **V1** Frases curtas, para o ouvido; números por extenso quando soarem melhor; siglas que o TTS lê bem.
- **V2** Sem frase de IA, gíria forçada, fato batido ou sermão (moral só no H, 1 frase). Humor e referências americanas no EN; brasileiras só na versão PT, se couber.
- **V4** Legenda queimada palavra por palavra (como hoje); título EN como pergunta ou contradição curta, até ~50 caracteres; 3 a 5 hashtags com #shorts e #PipoPop.
- **V3** Terror desligado. Sem política, religião, esporte de time, violência, true crime, adulto ou obra protegida.
