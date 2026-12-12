# Núcleo do roteirista (N0), sempre carregado

Precedência: **núcleo > cartão > espinha > motor > modificador**; em conflito vale o de cima. Os outros arquivos citam o ID, não repetem a regra.

## Idioma (desde 08/12, decisão do Lucas de 07/12)
- **I1** O vídeo NASCE EM INGLÊS, para o público dos EUA: fala, texto na tela, título e descrição em EN. Depois o roteirista escreve a versão PT (`roteiro_pt.json`): faixa de áudio PT no YouTube e vídeo PT no Instagram/Facebook. Localizada, não traduzida.
- **I2** Voz: só o NARRADOR fala. O roteirista escolhe `"voz"` (en-US) e `"voz_pt"` (pt-BR) na lista de `kit/idioma.py` (VOZES), a mais adequada ao tema (documentário sério, casual leve, feminina animada...). Varie entre vídeos. **Exceção (12/12, Lucas):** shorts de SÉRIE (Mito ou verdade?, Spot the clue) usam o narrador fixo do canal (VOZ_PADRAO: Andrew EN / Antonio PT), como os longos.
- **I3** Unidades: na fala EN e em destaque na tela, as dos EUA (pés, milhas, °F, US$); na tela, a convertida (métrico, °C, R$) logo ao lado, menor e em cor apagada (`"sub"`). Na fala PT, só métrico/°C/R$.
- **I4** Texto de tela sempre nas duas línguas: `{"en": "...", "pt": "..."}`. O PT costuma ser mais longo: a fala PT pode encurtar a ideia para caber na janela da fala EN.
- **I5** (12/12, Lucas: "testar" a volta ao português) **E-IDIOMA**: o roteiro continua EN + PT (I1 a I4), mas a versão PT tem de valer sozinha: piada, referência e gancho que funcionem para brasileiro, não tradução. Em dia de bloco PT (`kit/idioma.py bloco_idioma`), o YouTube recebe a versão PT. Ver docs/diretor/EXPERIMENTOS.md.

## Anotações do Lucas (12/12, palavras dele; valem para todo short)
- **AN1** "Antes de dar água na boca tem que arregalar os olhos." O 1º segundo mostra a cena mais estranha do vídeo, sem introdução (reforça G1 a G3). É o item que mais pesa no juiz.
- **AN2** "Começar com uma desinformação bastante conhecida e ao longo do vídeo explicar a verdade." Estrutura MITO -> VERDADE: a 1ª fala afirma o mito que todo mundo repete, o corpo desmonta com prova e a virada entrega a verdade. Cada "verdade" com 2 fontes primárias (D4); um erro custa a confiança do público.
  - **AN2b** (12/12, Lucas, depois do 13/12 C: "poderia ser mais incisivo, aprofundar o mito, levar a crer e quebrar a expectativa") O MITO ocupa pelo menos 40% do vídeo e é CONSTRUÍDO: 2 ou 3 provas que parecem confirmar (a experiência do espectador, um número, alguém que "sabe"), em tom de certeza, até o espectador acreditar. Só então a virada quebra, seca, num instante (sem "but actually" morno). O mito tem de ser algo que muita gente repete de verdade (busca, ditado, conselho de família); tema que ninguém acredita ou que ninguém lembra ("o pôr do sol mais cedo") não passa.
- **AN3** "Criar, ou mostrar uma situação inusitada" + "contar histórias que as pessoas podem se identificar": o melhor tema é um problema comum que toma um rumo absurdo (verdadeiro, com fonte).
- **AN4** "Polemizar para chamar atenção, dar espaço para as pessoas postarem as opiniões, concordando ou discordando." Polêmica LEVE, que divide sem brigar ("feijão por cima ou por baixo?"); a pergunta final (F5) abre os dois lados. Nunca V3.
  - **AN4b** (12/12, Lucas, sobre o 13/12 M "abrir presente na véspera": "ficou até legalzinho, mas isso tá longe de ser polêmica; polêmica envolve debates reais, da sociedade, filosofias de vida, modo de pensar, culturas, bafafás, fofocas") Polêmica de VERDADE é um debate que as pessoas já brigam nos comentários: comportamento e sociedade (dividir a conta no 1º encontro, gorjeta obrigatória, trabalho remoto x escritório, pais que postam os filhos, filho adulto morando com os pais), filosofia de vida (viver o agora x poupar, ambição x paz), choque de culturas (costume de um país que escandaliza outro), e bafafá/fofoca do momento (celebridade, internet, um caso viral). Preferência de gosto ("véspera ou manhã de Natal") NÃO é polêmica. O vídeo mostra os dois lados com argumento forte de cada um e deixa a pessoa escolher. Fofoca e bafafá: só fatos com 2 fontes, sem acusar ninguém do que não está provado, sem expor pessoa comum. Continua fora: política partidária, religião, esporte de time (V3).
- **AN5** "A Pipo deve reagir a vídeos virais" e "interagir com vídeos e situações reais": formato REACT. A Pipo reage (gesto, expressão, sons) e o narrador traz o fato novo que o viral não tinha. Direito autoral: nunca reenviar o vídeo de outro inteiro; trecho curto com crédito e comentário que transforma, ou a situação recriada em 2D, ou mídia de licença livre (docs/sistema/longos/licencas.md). Na dúvida, recriar.
- **AN6** "Colocar em gavetas, cada plataforma é uma gaveta": por ora adapte por rede a legenda, o horário e a chamada final (textos_por_rede.md); 1 convite natural para divulgar, fora do áudio (F2 e F4 continuam).
- **AN7** **A régua é o público** (Lucas): "melhor que o anterior" se decide por views 24 h/72 h, % visto e stayed (kit/dados.py), não pela nota do Gemini nem pelo gosto do Lucas. Gemini e QA só dizem se está pronto.
- **AN8** (diagnóstico de 12/12: 0 compartilhamentos no YouTube, 0,21 por mil no IG; o Lucas escolheu atacar com IDENTIFICAÇÃO) **"Esse é você"**: todo short tem um TIPO DE PESSOA reconhecível (o amigo que sempre atrasa, a mãe que guarda pote de sorvete com feijão, quem lê o fim do livro primeiro) e o espectador pensa em alguém na hora. O roteiro declara no contrato `"pra_quem_manda": "<o tipo de pessoa>"`; o gancho ou o título já aponta esse tipo; a pergunta final (F5) e o comentário fixado falam com ele. Vale nos 3 pilares; num C, o tipo é quem acredita no mito.
- **AN9** (diagnóstico de 12/12: no IG o H tem mediana 1.252 views e o C 300; o Lucas escolheu "C vira história curta"): o **C é contado como história**: um personagem, uma situação, uma virada que revela o fato (mito -> verdade, AN2). Nada de aula, lista de fatos ou infográfico; o fato chega pela história. Duração do C continua a do pilar.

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
- **P1** (12/12, Lucas) **Personalidade da Pipo: curiosa e cética.** A personalidade está nas reações, sempre nesta ordem: no MITO, duvida (sobrancelha baixa, olhar de lado, meio passo para trás); na PROVA, se aproxima e inclina a cabeça; na VERDADE, se espanta (olhos grandes, `treme`) e estoura. Nunca acredita no mito de cara, nunca fica indiferente. Fecha com a assinatura (F6).
- **F1** O final paga a lacuna do G3 com resposta concreta. Sem epílogo.
- **F2** Interação prioritária: **ENVIO + REVER**. Fica claro pra quem a pessoa manda (um tipo de pessoa) e há um detalhe real que recompensa rever.
- **F3** Pedido da Pipo: um só, **dentro do loop, nos últimos ~1,5 s**: um **GESTO da Pipo** + (opcional) uma **pergunta dita pelo narrador ou escrita na tela**. Sem verbo de pedido.
- **F4** Proibido no áudio e no texto da tela, nas duas línguas. EN: comment, like (this/it/if), share, tag, save, send this to, subscribe, follow (Pipo/me/for more), vote, "drop a…", "in the comments", "1 or 2", emoji. PT: comenta, curte, compartilha, marca, salva, manda (pra quem), vota, segue, se inscreve, "1 ou 2", emoji. Gesto nunca aponta para os botões.
- **F6** (12/12, Lucas: "som + gesto fixo no fim") **ASSINATURA DA PIPO**: no último ~1 s de TODO vídeo (short e longo), a Pipo faz SEMPRE o mesmo gesto, `pula` seguido de `pisca`, com o som `estouro` (assets/sfx/3-pop-sounds/pop2.ogg), no mesmo canto da tela. Não varia por tema nem por estilo; é a marca que o público reconhece. Convive com F3 (a pergunta pode vir junto) e com o loop.
- **F7** (12/12, meta do mês = INSCRITOS) **Próximo episódio**: em vídeo de série (Mito ou verdade?, Spot the clue), os últimos ~1,5 s mostram um cartão "NEXT MONDAY: <o próximo mito>" / "SEGUNDA: <o próximo mito>" junto da assinatura. É promessa de continuação, não pedido: sem verbo de pedido (F4 continua).
- **F5** Permitido: pergunta de rever com detalhe que existe no vídeo ("Did you spot the kernel in the corner?"), pedido de conselho ("Help me: do I open it or not?"), desafio ("I knew. Did you?"), gesto sem fala.

## Loop
- **L1** Todo vídeo fecha em loop: a última fala emenda na 1ª; o último quadro repete cenário e enquadramento do quadro 0; sem cartão final, fade ou silêncio (exceção: o cartão de próximo episódio das séries, F7, por cima do último quadro, sem cortar o loop).
- **L2** O final fecha a lacuna L e abre L', que o recomeço responde. Grave `"loop": [última frase, 1ª frase]` (no EN; a versão PT faz o mesmo emendado em PT).

## Voz
- **V1** Frases curtas, para o ouvido; números por extenso quando soarem melhor; siglas que o TTS lê bem.
- **V2** Sem frase de IA, gíria forçada, fato batido ou sermão (moral só no H, 1 frase). Humor e referências americanas no EN; brasileiras só na versão PT, se couber.
- **V4** Legenda queimada palavra por palavra (como hoje); título EN como pergunta ou contradição curta, até ~50 caracteres; 3 a 5 hashtags com #shorts e #PipoPop.
- **V3** Terror desligado. Sem política, religião, esporte de time, violência, true crime, adulto ou obra protegida.
