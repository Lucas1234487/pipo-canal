# Regras do ecossistema PipoPop (Lucas, 19/12/2026) (HISTÓRICO desde 22/12)

> **Substituído por `REGRAS.md` (nesta pasta), aprovado pelo Lucas em 22/12.** Este arquivo fica como registro de R01 a R87 e das falas de 18 e 19/12.

Fonte: o texto literal do Lucas em `docs/diretor/pedidos_lucas/2026-12-19_ecossistema.md` ("anota tudo que eu estou falando. Tudo isso que eu estou falando é regra"). A lista R01 a R62 vem da análise `20_regras_e_frentes.md` (pasta `/mnt/project-files/pipopop/ecossistema/`), com as ambiguidades resolvidas pelas respostas dele das 04:03, 04:10 e 09:46. Exemplos do Lucas são piso, não pauta (R58).

Marcas: **[trava]** = conferido por código (arquivo indicado); **[Diretor]** = cumprido por processo e revisão; **[aberto]** = depende de decisão ou de implementação futura.

## 1. Regras

### Identidade, tom e qualidade
- **R01.** Todo vídeo conta uma história, com início, desenvolvimento e desfecho. [Diretor]
- **R02.** Tema de história real (astronomia, ciência, matemática) ou fictícia (mitos, deuses, lendas). [Diretor]
- **R03.** Sem lista de temas proibidos pela linha editorial; o filtro é "dá para contar como história com conteúdo relevante". Resolvido em 04:03: caem as proibições de política, religião e futebol. Posição: canal à direita, anarcocapitalista; futebol de todos, a Pipo torce pelo Manchester City; a Pipo é agnóstica. Em 04:10: não fomentar pauta de esquerda ou woke; tema político só se viralizar e a Pipo tiver de citar. Em 09:46: "Comentários políticos tudo igual" (responder comentário político como os outros). [trava: `kit/guardrails.py` PROIBIDAS vazia] [Diretor: pauta]
- **R04.** Tom sai do infantil: sério e realista, nunca impróprio. Público (04:10): o jovem de 18 que quer aprender e o adulto de uns 35 que se sente com 25. Estética clean, "instagramável". [Diretor]
- **R05.** Mudança drástica na Pipo: resolvido em 04:10, a Pipo mantém o desenho ("Eu acho que ela pode manter o desenho"). [Diretor]
- **R06.** A Pipo é mascote, sempre; nunca narradora (04:10). Ela não fala: gesto e som. [trava: `kit/contrato_roteiro.py` fala da Pipo = FALHA]
- **R07.** O clima de cada vídeo segue o tema. [Diretor]
- **R08.** Identidade visual própria e reconhecível em todos os estilos. Estética escolhida em 19/12 (13:00): as linhas padrão são a B (Laboratório clean) e a C (Diário de bordo), em `previas/estetica/`. A estampa e a arte também seguem o vídeo: quando o tema pede, ganha um estilo próprio dele (ex. do Lucas: Zeus pede algo grandioso, greco-romano, monumental, aquarelado). [Diretor]
- **R09.** Checklist de qualidade: simetria, proporção, alinhamento, progressão das cenas, progressão dos temas. [aberto: rubrica a escrever]
- **R10.** Todo vídeo entrega pelo menos um conhecimento novo e verificável. [trava parcial: fontes em `fatos.md`]
- **R11.** Foco em conteúdo educativo amplo, para acabar com a mistura de assuntos. [Diretor]

### Gancho, título e miniatura
- **R12.** Gancho nos primeiros segundos, pago com conteúdo até o fim. [trava parcial: `kit/gancho.py`]
- **R13.** Título e miniatura feitos junto com o roteiro. [Diretor] Miniatura e estampa não levam escudo de clube nem rosto ou nome de jogador. [trava: `guardrails.checa_marca_clube`, AVISO]
- **R14.** Todo estilo junta potencial viral e conteúdo que ensina. [Diretor]

### Pauta e tendências
- **R15.** Pauta pesquisada no que está em alta, com data registrada. [aberto: guardrail semanal]
- **R16.** Assunto viral como porta para tema educativo (Rodrygo e o raio). [Diretor]

### Calendário e produção dos longos
- **R17.** Acabam os 3 shorts por dia gerados do nada. [Diretor]
- **R18.** 4 longos por semana: quarta, sexta, sábado e domingo. [trava: `guardrails.LONGOS`, `checa_longo_semana`]
- **R19.** Um longo em 3D. Dia: sábado. [trava] Estilos (19/12, 13:00 e 13:01): favoritos do Lucas, em ordem, papercraft isométrico, voxel/cubos e toon com contorno. Não são exclusivos: o 3D tem um repertório amplo de estilos, como o 2D já tem, e cada vídeo usa o mais adequado ao tema. Prévias e scripts em `previas/3d/`. [Diretor]
- **R20.** Um longo em animação no estilo da Pipo, sério e adulto. Dia: sexta. [trava]
- **R21.** Um longo "canal dark" (imagens e vídeos da internet que possam ser usados, narrador sem rosto). Dia: quarta. Bancos de imagem liberados (09:46). [trava: `kit/licencas.py`]
- **A01 resolvida (04:03):** o quarto longo é um **curta cinematográfico**, "uma visão didática e bonita para algum assunto que talvez não seja tão interessante, mas é importante". Dia: domingo. [trava]
- **Duração (09:46):** "no mínimo 8 minutos a todos... de 8 a 10 e meio". 480 a 630 s nos 4 formatos. [trava: `LIMITES_LONGO`, `decupagem.DUR_LONGO`]
- **R22.** O longo é a peça principal; o resto deriva dele. [Diretor]

### Shorts e distribuição
- **R23.** Todo longo sai com shorts extraídos dele. [trava: `kit/cortes.py`]
- **R24.** O corte é um trecho real do longo. [trava: `cortes.registra` lê os trechos da decupagem]
- **R25.** O roteiro do longo já marca os trechos que viram corte. 6 marcados, 5 publicados (1 de reserva). [trava: `cortes.MARCADOS`, `PUBLICADOS`]
- **R26.** Short todos os dias, sem exceção, no mínimo 2 por dia vindos de longos. 09:46: "pode ser 20 por semana". [trava: `cortes.checa_grade` (piso 2 por dia = FALHA, meta 20 = AVISO)]
- **R27 e A02 resolvidas:** alta rotatividade, todos os cortes em até 3 dias (2 no dia do lançamento); fluxo normal, 1 no dia e o resto até +6, no máximo 1 por dia do mesmo longo depois do 1º dia. O prazo vale até o ÚLTIMO corte. [trava: `cortes.datas_alvo`]
- **R28.** Todo longo grava `rotatividade: alta | normal` no meta.json. [trava: `guardrails.checa_rotatividade`]
- O 1º corte só sai depois do longo público. [trava: `guardrails.checa_corte_apos_longo`]
- **R29.** Todo corte leva ao longo (vídeo relacionado no YouTube, fixado nas outras redes). [aberto: aviso no guardrail]
- **R30.** Corte de longo não precisa de loop. [trava: `contrato_roteiro.checa` com `corte_de`]
- **R31.** Corte termina numa cena final padrão da Pipo, com leve variação pelo tema ("Siga para valorizar a ciência"). 3 s, uma chamada por corte, narrador fala e a Pipo gesticula. [trava: `contrato_roteiro.cena_final_falhas`]
- **R32.** A cena final cita a loja ou o e-book do momento quando houver produto ativo (comentar para receber é o meio da chamada "guia"). Sem produto, fica o seguir. [trava parcial]
- No Facebook a cena final não fala "curte/curtir": a Meta rebaixa isca de engajamento, inclusive no áudio. [trava: `fala_fb`]
- **R33.** Nos dias sem longo (segunda, terça, quinta), 1 short extra com conteúdo próprio. [Diretor]
- **R34.** O short extra é em loop. [trava: loop obrigatório fora de corte]
- **A13 resolvida:** o short extra em loop NÃO tem cena final (ela quebraria o loop). [trava: cena_final fora de corte = FALHA]
- **R35.** O short extra também tem atrativo e conhecimento. [Diretor]

### Pipo e conexão
- **R36.** A Pipo segue com histórias paralelas nos longos e nos shorts. [Diretor]
- **R37.** As histórias paralelas costuram as peças. [Diretor]
- **R38.** Os vídeos da semana se respondem (real e mítico: raio e Zeus no 3D). [Diretor]

### Ecossistema e loja
- **R39.** O PipoPop vira ecossistema, com a Pipo como personagem. [aberto: contas e loja; o Lucas pediu passo a passo para abrir as contas, 09:46]
- **R40.** A engenharia reversa do Higgsfield entra na produção, só com ferramentas grátis (04:03 e 04:13). [aberto]
- **R41.** Cada produto é sobre o tema que acabou de sair em vídeo. [Diretor]
- **R42.** O material didático é prático e ligado ao tema. E-book (04:10): amostra grátis (o começo) por comentário, versão completa paga. [aberto]
- **R43.** A estampa traduz o tema na estética. [Diretor]
- **R44.** A Pipo não é obrigatória na arte da camisa; quando aparece, é detalhe minúsculo num canto, em segundo plano completo (19/12, chamada). Só uma ou outra camiseta, numa linha própria da Pipo, é focada nela. [decidido]
- **R45.** Loja da marca Pipo. **R46.** A loja é vitrine dos canais. [aberto]
- **R47.** O e-book serve de base do roteiro: o **documento-mãe** (`mae.md`) vira etapa da produção do longo (`docs/sistema/longos/README.md`). [Diretor]
- **R48.** A arte da estampa TEM de aparecer no vídeo em algum momento: a estampa sai de um frame bonito do próprio vídeo, para reaproveitar frame (19/12, chamada). O portão confere `meta.cena_estampa_s` em todo longo com `meta.estampa`. [decidido]
- **R49.** Toda peça aponta para outra do mesmo fio. [aberto: guardrail semanal]

### Séries e públicos
- **R50.** Séries temáticas fixas podem existir (o exemplo da quinta não é para seguir). [Diretor]
- **R51.** Cada semana de série lança uma estampa que fica à venda para sempre. [aberto]
- **R52.** Conteúdo de crescimento, não só viral do dia. [Diretor]
- **R53.** Três públicos: curioso, aprendiz e o que chega pelos Shorts/Reels. Leitura adotada (A15): a grade da semana cobre os três. [Diretor]

### Melhoria contínua
- **R54.** `guardrail.py` semanal que diz se o canal está melhorando. [aberto: `kit/guardrail.py`, feito por outra frente]
- **R55.** Melhorar não é só views ou vendas. **R56.** Toda semana, pelo menos uma mudança registrada. **R57.** Regra permanente. [aberto: `kit/guardrail.py` e `kit/mudanca.py`]

### Processo
- **R58.** Exemplos são piso. **R59.** Briefing antes de implementar (entregue em 19/12). **R60.** Dúvidas antes de começar. **R61.** Vários agentes com visões que se confrontam. **R62.** Transcrição completa do vídeo de referência. [Diretor]

### Fora do texto original, decidido em 19/12
- **Idioma (09:46):** "o vídeo feito em português e a gente tem áudio em inglês, faixa de áudio em inglês". Desde 20/12 todo vídeo nasce em português em todas as redes; o inglês é faixa de áudio no YouTube, nos longos e também nos shorts (12:57: "Vai para os shorts também, com certeza."). [trava: `kit/idioma.py` VOLTA_PT, `guardrails.checa_idioma_pt`, `checa_faixa_en_longo` (FALHA), `checa_faixa_en_short` (AVISO até o corte gerar a faixa sozinho)]
- **Gasto (04:03):** "tudo de graça", sem exceção (ferramentas, loja, e-book, 3D, voz). Kokoro só se for grátis (09:46). [Diretor]
- **Comentários (04:11):** responder ao público sem pedir o sim dele. [Diretor]
- **Ritmo de produção (04:10):** cada dia produz os vídeos de hoje e de amanhã; no dia seguinte revisa. [Diretor]

### Loja, estampas e a Pipo (chamada de 19/12, por volta das 12:46)
- **R63.** O foco é o canal. Loja, camisetas e e-book são marketing, o que vem depois; nenhuma pauta é escolhida para servir a loja.
- **R64.** Nem todo vídeo vira estampa: só quando o título serve de frase de camiseta ("alguém vestiria essa frase?"), com o título e, se couber, a arroba do canal pequena no canto.
- **R65.** A estampa é estilosa e bonita por si: a pessoa compra porque gosta de mitologia grega, de astronomia, ou porque achou bonita. O tema manda no estilo (Zeus: imponente, cores marcantes, raios bem desenhados).
- **R66.** A Pipo é como o Stan Lee da Marvel: aparece em tudo e liga os universos, mas nunca é a protagonista. Pode ganhar variações no estilo de cada tema (Pipo no estilo Zeus, no estilo terror), sempre pequena.
- **R67.** O tema da semana é pesquisado e proposto pelo Diretor, não pelo Lucas; ele só ajuda em dúvida severa de tema ou roteiro.
- **R68.** A pauta não fica presa a mitologia e astronomia. O ponto de partida é o que viralizou recentemente (fofoca, meme, acontecimento): o viral é o gancho, e por trás o vídeo fala do que queremos ensinar (mitologia, ciência, história, qualquer conhecimento). Toda pauta registra o viral, a data da pesquisa e a ponte até o tema educativo.

### Revisão de tudo o que o Lucas disse em 18 e 19/12 (feita às 12:50 de 19/12)
O Lucas: "Tudo que eu falei ontem, se você não estava anotado, é regra... Se você não entendeu alguma coisa, você me pergunta e confirma." Pontos que faltavam e entraram agora:
- **R69.** O canal continua se chamando PipoPop (04:10).
- **R70.** Referência de estética das estampas e da marca: "as camisetas do Relâmpago Marquinhos e da Shelly Rodas... umas letras bonitas", "uma coisa que você veria um produto na Shopee e os jovens estariam comprando" (04:10). Pega-se só o clima (letreiro bonito, jovem, clean); nada de personagem, número, fonte ou nome de Carros, que é da Disney/Pixar.
- **R71.** O guia/e-book é divulgado nos vídeos junto com a camiseta, na loja (um "guia educacional da Pipo") e onde as pessoas vendem e-book, como a Amazon (04:10).
- **R72.** Otimizar o máximo possível, sem perder o timing dos virais (04:10).
- **R73.** O Diretor é o dono da execução ("Você é o dono do bagulho. Eu só sou o idealista, idealizador", 04:11): segue sem esperar e só chama o Lucas, por notificação no celular, em dúvida muito severa de tema ou ajuste de roteiro (04:10).
- **R74.** Pesquisa feita da melhor maneira possível, com pelo menos 3 fontes diferentes por ponto; o que não der para analisar ou confirmar é dito, nunca omitido (04:11).
- **R75.** Reproduzir o Higgsfield com tudo o que for grátis: modelos e serviços grátis, mídia pronta com licença, e um padrão em código em que só se troca o modelo ("se alguém fez, a gente consegue fazer também", 04:13).
- **R76.** No curta cinematográfico, o Diretor pensa o como e busca referências de como fazer (04:03).
- **R77.** Antes de começar algo grande, fazer todas as perguntas de uma vez, em lista ("Faça mais perguntas. Você fez muito pouca pergunta", 04:03). Durante o trabalho, vale R73.
- **R78.** A amostra grátis do guia fica numa pasta pública do Google Drive (09:46: "pode ser qualquer um dos dois, que for mais fácil").
- **R79.** Tudo o que o Lucas fala, no chat ou em chamada, é regra e entra neste arquivo no mesmo dia, com o texto literal em `docs/diretor/pedidos_lucas/`. O que não ficar claro é confirmado com ele antes de virar código.

Dúvidas levadas a ele em 19/12 e respondidas na chamada: dropshipping só quando houver venda (R82); faixa de áudio em inglês também nos shorts.

### Assinatura sonora da Pipo (chamada de 19/12, 12:51)
- **R80.** A Pipo tem uma assinatura sonora, como o plim plim da Globo ou o tudum da Netflix: curta, fofa, fácil de lembrar e de reproduzir com a boca ou o corpo, para as pessoas imitarem. Toca no primeiro segundo de TODO short (os cortes dos longos e os extras), por cima do vídeo já rolando, e quando a Pipo aparece no fundo do vídeo. Nos longos pode entrar também. Os shorts continuam saindo dos longos. Opções em `/mnt/project-files/pipopop/previas/som/` (pasta do projeto). Em 19/12 (12:55) o Lucas escolheu a base 1 (pi-pô) e pediu um "tum, pim": grave de entrada um pouco mais longo, sem exagerar, e um agudo curto, como quem acabou de entrar num lugar. Ele pediu várias variações (12:56): 24 em `previas/som/tum-pim/`, agrupadas pelo que muda (A tamanho do grave, B timbre do grave, C timbre do pim, D altura do pim, E intervalo, F combinações). Escolhido em 19/12, 14:32: Q110_inv100_x1.5 (grave de madeira mais longo, pim de gota subindo e invertida 100 ms depois). Asset oficial `assets/som/pipo_tum_pim.wav`, gerado por `kit/som_pipo.py`; o `kit/compose.py` e o `kit/faixa_en.py` põem o som sozinhos no segundo 0 de todo vídeo 9:16 e em cada `pipo_fundo_s` do events.json (longo: só com `som_pipo_longo` ou `pipo_fundo_s`). [trava: `guardrails.checa_som_pipo`, AVISO]

- **R81.** A Pipo não tem bordão nem frase pronta (19/12, chamada: "personagens não funcionam com frase pronta"). Nos shorts ela fica quietinha, como já faz hoje. Alguns vídeos fecham em loop e outros terminam pedindo para seguir e compartilhar, com texto que varia conforme o tema (R13). [Diretor]
- **R82.** Por enquanto a loja é só estampa sob demanda, sem estoque e sem custo. O dropshipping entra quando começar a ter venda (19/12, 12:57). [Diretor; gatilho: primeira venda registrada]
- **R83.** Todo vídeo tem cenas grandiosas, bonitas mesmo, com efeitos especiais no nível mais alto que der sem gastar nada, em qualquer estilo (19/12, 13:01). Ficam posicionadas para segurar a pessoa: pelo menos uma no começo e uma no meio. Essas cenas são candidatas naturais a corte para short. O longo marca os segundos em `meta.cenas_grandiosas_s`. [trava: `guardrails.checa_cenas_grandiosas`, AVISO]
- **R84.** Narração (19/12, 13:03): o roteiro é escrito para a voz. Nome estrangeiro que a voz em português lê errado ("Empire State" saiu "Imperi State") ganha grafia falada em `kit/pronuncia.py`, ou a fala ganha o campo "fala" no roteiro; a legenda mantém a grafia certa. Todas as vozes saem um pouco mais rápidas (`tts.VELOCIDADE_EXTRA`, +8 pontos). O Lucas prefere as vozes do edge: elas são o padrão, o Kokoro fica de reserva e pode ser escolhido por vídeo ("tts": "kokoro"); misturar vozes entre vídeos pode. [trava: `kit/tts.py`, `kit/pronuncia.py`]
- **R85.** Toda cena épica (grandiosa, R83) de vídeo produzido também vira estampa, e as estampas seguem o estilo streetwear com um pouco de bootleg (19/12, 15:02: "as cenas épicas dos vídeos, quando produzidos, devem também ser estampa. E as estampas não estão modernas"; "Algo bem próximo do Streetwear e um poucodo Bootleg"). Guia e pesquisa em `docs/diretor/ecossistema/estampas_estilo.md`. As linhas B e C (R08) ficam para miniatura, cartela e capa. [Diretor]
- **R86.** Quiz ABC e detetive dentro dos shorts e dos cortes (Lucas, 22/12, por voz: "dentro dos shorts, terem os quizzes e os negócios de detetive, igual a gente ia fazer nos vídeos individuais. Então, quando vai explicar um conceito, tem esse negócio de quiz ABC também, para virar shorts"). Como entra: (1) todo longo marca no mae.md, entre os 6 cortes candidatos, pelo menos 1 momento-quiz: o narrador faz a pergunta do conceito, três cartões A, B e C ficam 2 s na tela (mesmo desenho dos cartões do spot-the-clue, decupagem.md) e a resposta vem com a explicação; o corte desse trecho termina na revelação. (2) Detetive: quando o tema tem pista visual (caso, objeto, foto antiga), o corte pergunta "qual pista entrega?" e mostra a pista no quadro antes da revelação; a pista nunca é a aparência de uma pessoa (regra do spot-the-clue). (3) Short extra: pelo menos 1 por semana em formato quiz ou detetive, em loop (a pergunta do começo volta no fim). Pergunta de quiz não é verbo de pedido (F5 do nucleo.md): vale no Facebook. Começa na produção de 22/12 em diante. [Diretor]
- **R87.** Venda dos produtos (camisetas da Uma Penca e e-book da Amazon), pesquisa de 22/12: (1) Shorts não têm link clicável na descrição nem nos comentários (YouTube, desde 2023); o caminho é o "vídeo relacionado" do short levando ao longo, e o longo leva os links na descrição e no comentário fixado (link clicável em longo exige os "recursos avançados" do canal ativos), mais os links do perfil do canal (até 14). (2) No Instagram e no Facebook: "comenta PALAVRA" com resposta automática no Direct (a da AURA já está ligada) e link na bio. (3) A cena final dos cortes cita o produto do momento (R32) quando ele estiver aprovado e à venda. (4) Produtos fixados no vídeo (YouTube Shopping) exigem o canal no Programa de Parcerias (YPP), para loja própria ou afiliados; no Brasil, o programa de afiliados pede 5.000 inscritos e só aceita Mercado Livre e Shopee. Reavaliar quando o canal entrar no YPP. [Diretor]

## 2. Quadro: decidido e aberto

| Assunto | Situação | Decisão ou pendência |
|---|---|---|
| Política, religião, futebol | decidido (04:03) | liberados; escudo e jogador fora de estampa e miniatura (aviso) |
| Linha política | decidido (04:03, 04:10) | à direita, anarcocapitalista; sem fomentar pauta de esquerda/woke; político só se viralizar |
| 4º longo | decidido (04:03) | curta cinematográfico, domingo |
| Dia de cada longo | decidido pelo Diretor (19/12) | quarta dark, sexta animação séria, sábado 3D, domingo curta, 11:00 |
| Duração dos longos | decidido (09:46) | 8 a 10,5 min (480 a 630 s), todos os formatos |
| Início da grade de 4 longos | decidido pelo Diretor | a partir de quarta 23/12 (o Lucas: "o quanto antes") |
| Cortes por semana | decidido (09:46) | 20 por semana; 6 marcados e 5 publicados por longo; piso de 2 por dia |
| Prazo dos cortes (A02) | decidido pelo Diretor | alta: até +3 (2 no dia); normal: até +6, 1 por dia |
| Cena final do corte (A05, A13) | decidido pelo Diretor | 3 s colada só no corte; 1 chamada; sem curtir falado no Facebook; short extra sem cena final |
| Idioma | decidido (09:46) | tudo em português; faixa de áudio EN só nos longos; E-IDIOMA encerrado |
| Bancos de imagem | decidido (09:46) | Pexels, Pixabay, Unsplash, Coverr e Mixkit liberados, com URL, data e licença guardadas |
| Pipo | decidido (04:10) | mascote, nunca narradora, mantém o desenho |
| Público | decidido (04:10) | 18 anos que quer aprender e ~35 que se sente com 25 |
| Gasto | decidido (04:03) | tudo grátis, sem exceção |
| Estilo do 3D | decidido (19/12, 13:00) | favoritos: papercraft isométrico, voxel, toon com contorno; repertório amplo, o tema escolhe (R19) |
| Estética (paleta, letras) | decidido (19/12, 13:00) | linhas B e C; estilo do tema quando pedir (R08) |
| Cenas grandiosas | decidido (19/12, 13:01) | no começo e no meio, efeitos sem custo (R83); cada uma vira estampa (R85) |
| Estilo das estampas | decidido (19/12, 15:02) | streetwear com um pouco de bootleg (R85, estampas_estilo.md) |
| Voz da narração | decidido (19/12, 13:03) | edge primeiro, Kokoro de reserva, misturar pode, +8 pontos de velocidade, pronúncia ajustada (R84) |
| Contas e loja | aberto | passo a passo entregue em 19/12 (pipopop/contas na pasta do projeto); contas são abertas por ele |
| Amostra do guia | decidido (09:46) | pasta pública do Drive (R78) |
| Dropshipping | decidido (19/12, 12:57) | estampa sob demanda agora; dropshipping quando houver venda (R82) |
| Faixa EN nos shorts | decidido (19/12, 12:57) | sim, também nos shorts; AVISO no portão até o corte gerar sozinho |
| Assinatura sonora | decidido (19/12, 14:32) | Q110_inv100_x1.5, automático em todo short (R80) |
| Bordão da Pipo | decidido (19/12) | sem bordão; quietinha nos shorts (R81) |
| E-book | decidido em linhas gerais (04:10) | amostra grátis por comentário, completo pago; plataforma aberta |
| Guardrail semanal | aberto | `kit/guardrail.py` (outra frente) |
| Higgsfield grátis | aberto | reproduzir com ferramentas grátis (04:13) |
