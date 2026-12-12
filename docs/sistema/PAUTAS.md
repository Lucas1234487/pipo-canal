# Pautas: fila e usadas

Desde 03/12 (pedido do Lucas, 02/12): H e C saem do banco de temas fortes (docs/sistema/09_BANCO_DE_PAUTAS.md, dados/banco_pautas.jsonl); esta fila serve ao M (atualidade) e ao C-COTIDIANO. O G1 reabastece a fila todo domingo. O Diretor marca a pauta como usada no dia em que o vídeo entra na fila de publicação. Não repetir tema dos últimos 20 vídeos.

## Pedidos do Lucas (prioridade sobre a fila)
- 12/12 (Lucas, diagnóstico dos gargalos; 4 decisões): (1) **Chrome numa janela fixa diária**: faixas PT, comentários, fixados e Studio ficam para uma tarefa local nessa janela (horário a definir); a produção nunca espera o Chrome. (2) **Só 2 experimentos por vez**: E-IDIOMA + grade CEDO; E-APRES, E-FUNIL e E-MUSICA pausados desde 13/12 (EXPERIMENTOS.md). (3) **QA só técnico** (specs/QA_claude.md): CORRIGE só por regra dura ou defeito objetivo; gosto e nota do Gemini não geram rodada. (4) **Biblioteca fixa de lugares** (docs/sistema/BIBLIOTECA.md, decupagem.md): lugar novo no máximo 1 por semana, com motivo.
- 12/12 (Lucas, diagnóstico, 6ª leva): **longo de 6 a 9 min** (kit/decupagem.py DUR_LONGO; sobe para 8+ quando monetizar) · **1 narrador fixo do canal** nos longos e nos shorts de série: en-US-AndrewMultilingualNeural / pt-BR-AntonioNeural (VOZ_PADRAO de kit/idioma.py) · **Pipo curiosa e cética**: duvida do mito (sobrancelha baixa, olhar de lado), se aproxima na prova, espanta e estoura na verdade · **React, por prioridade**: 1) comentários do público, 2) notícia/caso real com mídia de licença livre, 3) trecho curto de viral (no máximo 5 s, crédito na tela e na descrição, comentário nosso ocupa a maior parte, sem música; claim de Content ID = trocar por recriação), 4) por último, viral recriado em 2D. Outras fontes a testar: perguntas que chegam por DM, fotos e documentos históricos de domínio público, dados e gráficos oficiais. PENDENTE: levar narrador fixo e personalidade para nucleo.md/nucleo_longo.md e testar o longo de 6 a 9 min no test_longo.py.
- 12/12 (Lucas, diagnóstico, 5ª leva): **META DOS PRÓXIMOS 30 DIAS = INSCRITOS** (53 em 12/12 -> 500 em ~12/01; conversão de 1,1 para 3+ inscritos por mil views). Motivo: em 01/02/2027 a entrada no YPP passa a 1.000 inscritos + 8.000 h de longo ou 20 mi de views de shorts em 90 dias; inscrito é o gargalo de todo caminho. Alavancas: séries com "próximo episódio" (nucleo F7), convite a se inscrever no fixado e na descrição (textos_por_rede.md), short aponta para o longo ("Related video") e playlists por série (janela 4d), descrição do canal reescrita com a agenda das séries (feito em 12/12 pela API). **Assinatura da Pipo** em todo vídeo: `pula` + `pisca` com o som `estouro` no último segundo (nucleo F6). **Ritual de domingo: conversa ao vivo** com o Lucas (ele chama; o Órion roda orion-pipo:semanal e traz inscritos/mil views, views 72 h, stayed, por pilar e série, e 1 mudança proposta).
- 12/12 (Lucas, diagnóstico, 4ª leva): (a) **Facebook investigado** pela API da Meta: o piso é ~200 a 350 plays por reel; só os 3 reels de 03/12 foram a ~6.600 a 7.000 (os 3 do mesmo dia, de conteúdos diferentes: foi um empurrão do Facebook naquele dia, não o vídeo). FB fica como cópia do IG; a janela republica reel com 0 plays (11/12 H 'Ata ficou com 0). (b) **Reel de teste no IG 1 por semana, toda QUARTA, no M**: o roteirista escreve um gancho B (1ª fala e quadro 0 diferentes, resto igual) e o produtor gera também `upload_pt_b.mp4`; a janela das 12h publica o B como Reel de teste (docs/diretor/prompts/janela_chrome.md 4b). (c) **Comentários: responder todos, com pergunta de volta** (janela, passo 4).
- 12/12 (Lucas, diagnóstico, 3ª leva): **série semanal fixa "Myth or true?" / "Mito ou verdade?" toda SEGUNDA no C (07:33)**, a partir de 21/12 (o C de 14/12 já é a parte 2 do Spot the clue). Mesmo formato toda semana para o público aprender a esperar: quadro 0 com o selo da série (carimbo "MYTH?" / "MITO?" no canto, sempre no mesmo lugar e cor) sobre a cena mais estranha; 1ª fala afirma o mito como se fosse verdade; virada em história curta (AN2, AN9); o carimbo vira "TRUE" ou "MYTH" na revelação. Título com o nome da série e o número do episódio na descrição (nunca "part N" na fala, G4). Ep. 1 = o C de 21/12. Spot the clue fica como 2ª série candidata.
- 12/12 (Lucas, diagnóstico, 2ª leva): (5) **janela do Chrome das 12h às 13h** (docs/diretor/prompts/janela_chrome.md). (6) **Compartilhamento por identificação, "esse é você"** (nucleo.md AN8: `"pra_quem"` no contrato). (7) **C vira história curta** (AN9). (8) **3 shorts por dia + 1 longo por semana** (terça 11:00, alternando L-LISTA e L-ENSAIO; guardrails.LONGOS) enquanto o fluxo novo é validado.
- 12/12 (Lucas, anotações dele, regras AN1 a AN7 em docs/sistema/roteiro/nucleo.md): **mito -> verdade, situação inusitada com identificação, polêmica leve, React da Pipo a virais e situações reais, "arregalar os olhos" no 1º segundo; a régua é o público.** Na próxima produção: pelo menos 1 dos 3 no formato MITO -> VERDADE (AN2) e, na semana, 1 React (AN5) e 1 polêmica leve no M (AN4).
- 12/12 (Lucas): **E-IDIOMA de 14/12 a 29/12** (testar a volta ao português; `python3 kit/idioma.py bloco_idioma AAAA-MM-DD`): em dia de bloco PT, o YouTube recebe `upload_pt.mp4` COM a cama (com o E-MUSICA pausado, é o mesmo arquivo do IG/FB) e `titulo_pt`/`descricao_pt`/`comentario_fixado_pt`. A produção segue EN + PT como hoje.
- 12/12 (Lucas: "com certeza devemos postar em horários mais cedo", aprovou 7h30/12h/18h): **grade CEDO desde 13/12** em kit/guardrails.py (seg-sex C 07h33, M 12h07, H 18h03; sáb-dom C 08h37, M 12h13, H 18h06), todas as redes.
- 12/12 (Lucas): **YouTube que falhar no Buffer vai pela API direta no mesmo dia** (yt_token.json no PC; videos.insert privado + publishAt). O Buffer aceita só 2 por 24 h no YouTube: o 3º do dia vai pela API.
- 12/12 (Lucas: "precisamos urgentemente de um jeito de arrumar patrocinador"): **mídia kit** (página com números reais do canal, público, formatos e preço de entrada) e lista de marcas pequenas que combinam com a Pipo. Proposta na conversa de 12/12; espera o OK dele.
- 11/12 (Lucas: "tô com um limite pra gastar até sábado"): **ADIANTAR**. Até sábado 13/12, se o dia que a rodada ia produzir já estiver completo (C, M e H na fila), produza o PRIMEIRO dia seguinte que tiver pilar faltando (12/12 -> 13/12 -> 14/12), com as regras de hoje (lote 2 e E-MUSICA: `kit/batida.py` antes do render; IG/FB "espera Chrome"). Um dia por rodada.
- 11/12 (lote 2 dos reels, para o banco do C/H; checar 2 fontes): **"Newton stuck a needle behind his own eye"** (absurd-true-history; caderno "Of Colours", Cambridge MS Add. 3975, e carta a Locke de 1691; virada: as cores acontecem no cérebro, o magenta nem está no arco-íris; o reel de @marcondes.ai fez 192 mil curtidas) · **paradoxo de Zenão** ("you never reach the wall", 26 mil) · **enigma das garrafas** no cartão logic-puzzle (versão nossa: a garrafa estragada, 245 mil curtidas no original).
- 11/12 (Lucas): **experimento E-APRES a partir de 12/12** (docs/diretor/EXPERIMENTOS.md): nos C/M explicativos, dia PAR = Pipo apresentadora fixa (`"pipo_apresentadora": true` na decupagem, decupagem.md "Padrões de tela"), dia ÍMPAR = como hoje; meta.json `"experimento": "E-APRES"` e `"braco"`. E-FUNIL liberado pelo Lucas em 11/12: rodízio por dia a partir de 13/12 (kit/funil.py).
- 11/12 (Lucas, aprovado na conversa dos reels): **série "Spot the clue" (cartão spot-the-clue, H + C)**. Na próxima produção sem pedido mais urgente: parte 1 no H (3 suspeitos A/B/C, caso leve e doméstico, pista física no cenário, "Who's lying?") e parte 2 no C do MESMO dia, que fica na fila e é publicada no dia seguinte, no slot do C. Ep. 1 sugerido: "The missing pie" (Thanksgiving/Natal americano). Guarda dura: pista nunca é a aparência; culpado sorteado.
- 11/12 (Lucas): **"The Pipo in 18 styles"** (M ou C, uma vez): o mesmo estouro da Pipo passando pelos 18 estilos, com a lista crescendo na tela e corte seco a cada estilo (docs/sistema/estilos_polimento.md). Gancho de exemplo: "You've seen her pop once. Never like this." Encaixar num dia sem tema forte de atualidade.

## Pedidos atendidos (arquivo; fora do ESTADO)
- 06/12 (Lucas, via Órion) para 07/12: H 07/12: A Loira do Banheiro no banheiro da firma (pauta h-lenda-loira do banco; gancho 'Na escola você ria dela. Na firma, ela respondeu.'; virada: ela só aparece pra quem deixa a torneira pingando e só quer que alguém feche). OK do Lucas em 06/12 ao vivo. ATUALIZADO 06/12 (Lucas): TERROR DESLIGADO até o canal ter estética e voz próprias; contar como MISTÉRIO/LENDA LEVE, sem susto pesado, sem estética VHS/analog horror e sem neon synthwave (o H do Papai Noel em neon_cinema foi apagado, nota 2); estilo de mistério já usado com sucesso (ex.: o do Mary Celeste). Final sem verbo de pedido (comenta/compartilha/marca/manda pra quem): só pergunta ligada ao conteúdo ou convite a rever um detalhe real; meta de interação = envio e rever. Antes do render completo, o produtor renderiza 1 quadro de teste e o QA-Claude confere estilo, proporções e camadas; personagem humano com folha de poses. Pipo nunca sobre o corpo de ninguém.
  - H 05/12: história inspirada em Your Name (Kimi no Na wa), paráfrase com personagens e lugares próprios, sem nomes nem visual do filme. Primeira fala exata: "Qual o seu nome?", logo seguida de "Ele não lembrava o nome dela". No lugar da fita, um par de pulseiras, uma para cada um. Capricho na animação das pulseiras (brilho, cor, o momento em que as duas se encontram). O final não tem conclusão e emenda de volta na pergunta "Qual o seu nome?" do começo, fechando o loop, como no Midas.
- 04/12 (Lucas): os horários intermediários de 03/12 (16h, 18h) valeram só naquele dia, porque a produção não tinha rodado. Agendar sempre nos slots padrão de guardrails.SLOTS. 05/12 (Lucas): a grade padrão voltou a ser a ORIGINAL de 26/11: seg-qui 12h07, 18h33, 21h17; sex 11h37, 17h04, 20h43; sáb 10h41, 15h52, 19h06; dom 11h13, 15h38, 19h09.
- 04/12 (Lucas), PAUTAS DE SÁBADO 05/12, prioridade sobre o banco e a pesquisa G1 (produzir exatamente estas 3, estilo misto, slots padrão 17h52 C, 19h06 M, 20h37 H):
  - C 05/12: o gato de Schrödinger (o experimento mental de 1935, o que ele quer mostrar e o que é mito). Fatos checados em 2 fontes.
  - M 05/12: GTA VI, curiosidades. Só fatos confirmados pela Rockstar ou em 2 fontes confiáveis; boato marcado como boato; nada de data ou preço sem fonte. Sem imagem ou personagem do jogo desenhado igual (só referência e texto).
- 30/11: publicar o ep019 (H parte 3 da série olhos pra frente, hoje na reserva) num slot de 30/11 ou num slot extra, marcado abaixo_do_qa; corrigir antes o que o QA pediu em CORRIGE. Fecha a série.
- Série H em 3 partes, dias seguidos (parte 1 = ep013, 26/11; parte 2 = ep015, 28/11 19h06 (o H de 27/11 não saiu); parte 3 = próximo H, 29/11): "E se os animais tivessem olhos pra frente?" (cotidiano, dinossauros, evolução até a sociedade). Brief completo em docs/diretor/series/olhos_pra_frente.md.

## Fila (da pesquisa inicial; ver docs/diretor/RESGATE_PESQUISA.md)
| # | Tipo | Pauta | Para quem manda |
|---|---|---|---|
| 1 | A | Por que o ar-condicionado do escritório é frio demais pra metade da sala | grupo da firma |
| 2 | B | Reduflação: o pacote encolheu e o preço não (vira série mensal) | mãe, grupo da família |
| 3 | B | Como funciona o golpe do "oi mãe, troquei de número" | grupo da família |
| 4 | A | Por que dá branco na prova e volta tudo quando você sai da sala | grupo da sala |
| 5 | A | Grupo de amigos: quem é quem na hora de dividir a conta | o amigo do Pix que nunca chega |
| 6 | B | E se você enxergasse o Wi-Fi (onde pôr o roteador) | colega de república |
| 7 | A | O mesmo quarto em 2006, 2016 e 2026 | grupo dos amigos de infância |
| 8 | A | Por que 15h é a hora mais inútil do dia | colega que dormiu na call |
| 9 | A | Por que você pensa na resposta perfeita só depois da discussão | amigo que vive isso |
| 10 | B | O botão de fechar a porta do elevador funciona? (checar no Brasil) | grupo da firma |
| 11 | B | O que o rotativo do cartão faz com R$ 100 em um ano | pai, mãe |
| 12 | A | Tipos de pessoa no grupo do trabalho | grupo da firma |
| 13 | B | Por que a fila do lado sempre anda mais rápido | quem estiver no mercado |
| 14 | A | Por que você acorda 1 minuto antes do despertador | amigo |
| 15 | A | O mesmo escritório em 2006, 2016 e 2026 | grupo da firma |
| 16 | A | Série "Sobreviva a...": 7 dias sem celular (o comentário decide a parte 2) | grupo dos amigos |
| 17 | A | Pipo: a espiguinha que tinha medo de estourar (parte 1, o comentário decide) | quem tem medo de tudo |
| 18 | A | Pipo: o piruá que ninguém quer | o amigo que é o piruá do grupo |
| 19 | B | Por que o panetone dura tanto sem estragar (dezembro) | grupo da família |
| 20 | B | Por que no Brasil o Natal é no verão (dezembro) | primo que mora fora |

## Usadas
| Data | Vídeo | Pauta |
|---|---|---|
| 2026-11-21 | dinossauros (parte 1) | Asteroide extinguiu os dinossauros. Mas nem todos |
| 2026-11-21 | Black Friday (2 versões) | Metade do dobro |
| 2026-11-21 | ep002 | A vontade de abrir o presente antes do Natal |
| 2026-11-24 | ep004 | O ossinho da sorte do Natal é de dinossauro |
| 2026-11-24 | ep006 (em produção, teste do 2D) | Quanto tempo de vida você passou rolando o feed esse ano |
| descartada | ep005 | "Fica parado que o T. rex não te vê" (fato batido; o Lucas achou tosco) |
| 2026-11-26 | ep012 M | Véspera da Black Friday: tira print do preço hoje |
| 2026-11-26 | ep013 H | Série olhos pra frente, parte 1 (pedido do Lucas) |
| 2026-11-27 | ep014 C | Por que o panetone demora pra mofar (fila #19) |
| 2026-11-28 | ep015 H | Série olhos pra frente, parte 2: dinossauros (pedido do Lucas) |
