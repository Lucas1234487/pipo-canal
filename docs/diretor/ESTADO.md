# ESTADO do PipoPop (gerado por kit/estado.py em 12/12 18:04; não editar)

## Agora
- produzir: - · agendar: ['2026-12-13_C'] · trava ativa: True · comentários pendentes: 37

## Pauta (07/12: banco brasileiro aposentado; o canal nasce em inglês para os EUA)
- O Diretor escolhe o GÊNERO (docs/sistema/roteiro/cartoes/INDICE.md); o pesquisador de tendências (G1) acha o TEMA em alta nos EUA dentro dele.
- O roteiro.json traz o bloco "pauta" {tema, tendencia {fonte, sinal}, atencao (5 notas, >= 7)}; `kit/gancho.py` cobra (FALHA no H e C, AVISO no M).

## Fila, últimos 7 dias (evite repetir tema)
| pasta | tema | aposta | Gemini | QA-Claude | agendado |
|---|---|---|---|---|---|
| 2026-12-05_C | o gato de Schrödinger nunca existiu: era um experimento ment | ousado | 7.8 | APROVA | sim |
| 2026-12-05_H | Duas pulseiras e um nome que some (pedido do Lucas, inspiraç | ousado | 6.2 | APROVA | sim |
| 2026-12-05_M | GTA VI: curiosidades confirmadas (data, vendas do 1º dia seg | seguro | 5.4 | APROVA | sim |
| 2026-12-06_C | Marie Curie: os cadernos dela ainda são radioativos, mais de | seguro | 7.9 | APROVA | sim |
| 2026-12-06_M | 12.12 de 12/12/2026 e as promoções de Natal; o carrinho chei | seguro | 7.0 | APROVA | sim |
| 2026-12-07_C | Reindeer eyes are gold in summer and turn deep blue in winte | - | 6.4 | APROVA | sim |
| 2026-12-07_H | The Voynich Manuscript: 600 years unreadable, and a 2026 stu | - | 8.4 | APROVA | sim |
| 2026-12-07_M | The Christmas pickle: the 'old German tradition' that almost | - | 7.4 | APROVA | sim |
| 2026-12-08_C | You can't tickle yourself: the cerebellum cancels the touch  | - | 6.6 | CORRIGE | sim |
| 2026-12-08_H | Could you survive the 1911 race to the South Pole? Your own  | - | - | APROVA | sim |
| 2026-12-08_M | Christmas in the heat (Brazil, 104F/40C) vs snowy Christmas  | - | - | APROVA | sim |
| 2026-12-09_C | Voyager 1 just crossed one light-day from Earth (Nov 18, 202 | - | 7.2 | APROVA | sim |
| 2026-12-09_H | The Great Emu War (Western Australia, Nov 2 - Dec 10, 1932): | - | - | APROVA | sim |
| 2026-12-09_M | Brazil's Christmas 'Pix table' scam: send 10, get 100 back.  | - | - | APROVA | sim |
| 2026-12-10_C | Confetti illusion (Novick & Kitaoka, extension of Munker 197 | - | 8.8 | APROVA | sim |
| 2026-12-10_H | Agatha Christie's 11-day disappearance (Dec 3-14, 1926): car | - | 8.2 | APROVA | sim |
| 2026-12-10_M | Cats vs. the Christmas tree: almost one in three cat owners  | - | 5.8 | APROVA | sim |
| 2026-12-11_C | Why fresh cranberries bounce: four air pockets inside; soft  | - | 3.6 | APROVA | sim |
| 2026-12-11_H | Could you survive 15 months stranded on 'Ata? Six Tongan sch | - | 8.0 | APROVA | sim |
| 2026-12-11_M | Those red 'petals'? They're not petals. | - | 5.4 | APROVA | sim |
| 2026-12-12_C | The Geminids, which peak Sunday night Dec 13 into Monday Dec | - | 6.0 | APROVA | sim |
| 2026-12-12_M | Brazil's amigo secreto (Secret Santa): names are drawn in se | - | 5.2 | APROVA | sim |
| 2026-12-13_C | The earliest sunset of the year comes ~2 weeks BEFORE the wi | - | 6.4 | APROVA | NÃO |
| 2026-12-13_H | Everyone blames the nervous one. Wrong? | - | 6.4 | CORRIGE | sim |
| 2026-12-14_C | Who took the pie? The snow knows | - | 6.0 | CORRIGE | sim |

## Pedidos do Lucas (prioridade)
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

## Decisões abertas do Lucas
- nenhuma

## Último handover (2026-12-12.md)

## Sob demanda (não leia na posse)
Lições vivas do Diretor: docs/diretor/cadernos/Diretor.md · escada de melhoria: docs/diretor/ESCADA_DE_MELHORIA.md · pautas usadas: docs/sistema/PAUTAS.md (Usadas) · decisões fechadas: docs/diretor/DECISOES_LUCAS.md · regras de roteiro: docs/sistema/roteiro/ · experimentos: docs/diretor/EXPERIMENTOS.md · placar: docs/diretor/PLACAR.md · cadernos dos papéis: docs/diretor/cadernos/
