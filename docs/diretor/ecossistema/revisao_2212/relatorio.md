# Revisão das decisões, regras e hooks do PipoPop (22/12/2026)

Pedido do Lucas (22/12, 07:09 BRT): "eu quero que seja revisado as minhas decisões, regras e hooks, aperte ais". "Hooks" foi lido nos dois sentidos: as travas do código (kit/guardrails.py e companhia, os ganchos do Órion em orion/plugin/hooks e as rotinas agendadas) e os ganchos dos vídeos (os primeiros segundos). Nada foi aplicado: a proposta está neste branch até o sim dele.

## 1. O que está errado hoje, por gravidade

### 1.1 Rotinas ainda com regra velha (o mais urgente)
Conferido nas rotinas agendadas em 22/12, 07:30 BRT:
| Rotina | Texto atual | Problema |
|---|---|---|
| Pautas do dia, 08:00 | versão de 12/12 | propõe M, C e H com gancho EN, "Myth or true" na segunda, Reel de teste na quarta, E-IDIOMA. Nada disso existe mais |
| Produção, 2ª tentativa, 19:50 | versão de 15/12 | dá o dia por completo só com "os 3 pilares M, C, H" |
| Vigia, 10:17 | versão de 18/12 | "canal em inglês desde 07/12", render duplo, sobe faixa PT, responde comentário em inglês |
| Semanal, domingo 21:47 | versão de 07/12 | canal EUA, 3 longos, gêneros EUA, "gasto com prova nos números". A versão nova (22/12) está em `prompts/semanal.md`, mas não foi colada na rotina |
| Rodada extra 13/12 | ativa | era de uma vez só; vai disparar de novo em 12/12/2027 |
| Produção diária, 13:30 | versão de 21/12 | ok |

### 1.2 A ordem de valor está invertida
`docs/sistema/00_LEIA_PRIMEIRO.md`, `orion/CLAUDE.md`, `README.md` e as skills `pipo-diretor` e `pipo-producao` mandam ler primeiro o `02_GUARDRAILS.md` de 24/11. Ele diz o contrário das regras novas: proíbe política, religião e futebol; manda 3 pilares por dia; aceita só imagem CC0; manda a Pipo estourar em todo vídeo e ser protagonista no 4º vídeo; proíbe qualquer pedido dentro do vídeo. Só os prompts de produção e semanal põem o `regras.md` acima de tudo.

### 1.3 Contradições dentro do `regras.md`
- Faixa EN: a seção Idioma diz "também nos shorts", e o quadro final diz "só nos longos". `kit/idioma.py`, `faixa_en.py` e `DECISOES_LUCAS.md` também dizem "só nos longos". Vale a fala das 12:57: vai nos shorts.
- R06 diz que a Pipo não fala, e na sua fala a cena final é "a Pipo pedindo like". O texto de R06 ("ela não fala: gesto e som") foi decisão do Diretor: você disse só "ela não é narradora". Vira a P3.
- R31 manda UMA chamada; você pediu curtir, seguir e loja. Vira a P4.
- R64 diz que nem todo vídeo vira estampa; R83 com R85 faz toda cena épica virar estampa (pelo menos 2 por vídeo). Vira a P6.
- R08 diz que as linhas B e C são o padrão da estampa; R85 (15:02) trocou para streetwear com bootleg.
- R81 cita R13 (miniatura) onde queria citar R31 (cena final), e fala em "compartilhar", que o código não aceita como chamada.
- R74 pede 3 fontes por ponto; o prompt de produção pede 2 por fato.
- R63 diz que a loja não escolhe pauta, e o aval de 24 e 25/12 escolheu a pauta Aura para cobrir camiseta já feita. Vira a P13.
- Duplicadas: R16 e R68; R15 e R68; R44, R66 e R81; R08, R43 e R65; R48 e R85; R32 e R87; R42, R71 e R78; R39, R45 e R46; R40 e R75; R60, R77 e R79; R67 e R73. Na proposta viraram uma linha cada.
- Faltaram: "3D simples, mas bonito" (04:10); "10 minutos a 10 e meio, melhor" (04:10); detetive imparcial (12/12); as falas de 21 e 22/12 não têm cópia literal em `pedidos_lucas/` (o próprio R79 pede).

### 1.4 Docs que os agentes ainda leem e contradizem as regras (~25)
- Tema proibido: `02_GUARDRAILS.md:18`, `BRIEFING_DIRETOR.md:60`, `FUNCOES.md:21`, `nucleo.md:18,58`, `G2_roteiro.md:148`, `juiz.md:71`, `juiz_longo.md:33`, `arco_pipo.md:25`, a skill `pipo-diretor` e a skill `pipo-publicacao`, que manda não responder comentário de tema proibido.
- 3 pilares por dia e grade C/M/H: `02_GUARDRAILS.md:6`, `03_CICLO.md`, `docs/arquivo/sistema/BRIEFING_v3.md:33`, `06_CRESCIMENTO.md:30`, as skills.
- Canal em inglês e narrador fixo EN: `nucleo.md` I1 a I5, `roteiro/README.md`, `decupagem.md`, `textos_por_rede.md`, `nucleo_longo.md` LX3 e LT1, espinhas, índices de cartões, specs G1, G2, G3 e G5, o cabeçalho do `ESTADO.md` (gerado por `kit/estado.py`).
- Imagem só CC0: `02_GUARDRAILS.md:22`, `docs/arquivo/sistema/BRIEFING_v3.md:37`, `nucleo_longo.md` LM1 e LM2, `juiz_longo.md:27`, `QA_claude.md:12`.
- Corte "ganha loop e gesto final" e "abertura própria": `longos/cortes.md:16,31`, `juiz_longo.md:46`, dois cartões de longo. O prompt de produção manda ler o `cortes.md`.
- Longo antigo (1 por semana, 6 a 9 min, tipos L-LISTA/L-ENSAIO): `nucleo_longo.md`, `espinha_longo.md`. Não existe espinha para dark, animação séria, 3D nem curta.
- Terror: desligado em `nucleo.md`, `nucleo_longo.md` LT2, `roteiro/README.md` e 3 cartões; permitido em `08_HISTORIAS_E_VISUAL.md` e `09_BANCO_DE_PAUTAS.md`; R66 fala em "Pipo no estilo terror". Vira a P2.
- Publicação: o prompt de produção (21/12) manda YouTube e IG/FB pelo Buffer; as suas decisões de 15 e 18/12 (`PAUTAS.md`, `05_CONTINUIDADE.md`, `ESTADO.md`) mandam YouTube pela API local e IG pela API da Meta, com o Buffer de reserva. Vira a P12.
- Gasto: `semanal.md:23`, `BRIEFING_DIRETOR.md:26` e `docs/arquivo/decisoes_pendentes.md` ainda falam em "pago com prova nos números".

### 1.5 Ganchos dos vídeos (primeiros segundos)
As regras de gancho se contradizem entre si: o quadro 0 pede rosto com emoção (`nucleo.md` G1), objeto grande com a Pipo reagindo (`nucleo_longo.md` LA2) ou a cena mais estranha (AN1); o pico ou a virada cai entre 9 e 18 s numa espinha e até 10 s em outra; "nunca abre com número" versus motores de gancho com "número chocante"; no longo, a promessa até 0:10 versus cold open até 0:20. O `kit/gancho.py` só reconhece os pilares C, M e H e os longos LH, LC e LK; cortes e extras caem em regra de pilar que não existe mais. E nenhum doc de gancho conta com o "tum, pim" no 1º segundo nem diz como mostrar um viral (fofoca, meme) sem imagem de pessoa real.

### 1.6 Travas do código que não batem com a regra
| Onde | Problema | Correção proposta |
|---|---|---|
| `kit/gancho.py:88` | longo de 850 a 1.450 palavras (era 6 a 9 min). Um longo de 10 min reprova | 1.250 a 1.800 |
| `kit/gancho.py:107` | regex só conhece LH, LC e LK; LD, LA, L3 e LF viram "LH" | reconhecer os 4 sufixos novos |
| `kit/gancho.py:186` | short sem "você" = FALHA por pilar C/M | regra por tipo: longo, corte, extra |
| `kit/gancho.py:216` | checagem de texto com cara de IA só roda em inglês | rodar em português |
| `kit/guardrails.py:1056` | foto de Pexels, Pixabay ou Unsplash num short = FALHA | aceitar os bancos liberados, como no longo |
| `kit/guardrails.py:1009` | faixa EN no short é FALHA; a regra diz AVISO | manter FALHA e corrigir a regra (o corte já gera a faixa) |
| `kit/guardrails.py:754`, `guardrail.py:56` | E-IDIOMA ainda ativo | remover |
| `kit/guardrail.py:66` | prazo do corte normal = 7 dias | 6, como `cortes.py` |
| `kit/cortes.py:142` | `checa_grade` (piso de 2 por dia) não roda em portão nenhum | rodar no portão do dia e na produção |
| `kit/decupagem.py:699` | longo sem `cortes_candidatos` passa | exigir 6 e pelo menos 1 quiz (R86) |
| `kit/decupagem.py:351` | exige "pula + pisca + som estouro" no fim de todo short | depende da P1 |
| `kit/pauta.py:4,63` | pauta pensada para os EUA | exigir viral, data e ponte (R68), em português |
| `kit/contrato_roteiro.py:168` | "compartilhar" não é chamada aceita | depende da P4 |

### 1.7 Ganchos do Órion (orion/plugin/hooks)
Funcionam: Haiku negado, teto de agentes, `git add` amplo, push forçado, chave com formato de token, `buffer.py agendar` sem pasta, apagar pasta `_M/_H/_C`, Chrome do trabalho. Furos testados:
- `rm -rf fila/AAAA-MM-DD_LD` (e `_LA`, `_L3`, `_LF`, cortes, a fila inteira) passa: o guarda só conhece `_M/_H/_C`.
- `python kit\buffer.py agendar` com barra do Windows passa sem `--pasta`.
- Agendar pelo Metricool (createScheduledPost) pula o portão `guardrails.py`.
- E-mail, telefone e CPF passam (o orion-vida já barra isso no G-SEGREDO).
- Nenhum gancho barra commit com Co-Authored-By, "Generated with Claude Code" ou autor diferente de você.
- `janela: 1000000` no `config.json`: se a sessão tiver janela de 200 mil tokens, os avisos de 60% e 70% nunca disparam.

Testes hoje: 317 verdes no `kit/testes`, 15 de 15 no Órion. `python3 kit/guardrails.py --help` quebra (IndexError).

## 2. O que a proposta faz
1. Um arquivo só, `REGRAS_proposta.md` (80 linhas, contra 87 regras e ~25 docs), que vira `docs/diretor/ecossistema/REGRAS.md` e fica no topo da ordem de valor.
2. `00_LEIA_PRIMEIRO.md`, `orion/CLAUDE.md`, `README.md` e as 3 skills passam a apontar para ele. `02_GUARDRAILS.md`, `BRIEFING_v3.md`, `FUNCOES.md`, `decisoes_pendentes.md`, `09_BANCO_DE_PAUTAS.md`, `prompts/rodada_validacao_1212.md` e os "Pedidos do Lucas" velhos de `PAUTAS.md` vão para `docs/arquivo/` com aviso de substituídos. `nucleo.md`, `nucleo_longo.md`, `juiz*.md`, `cortes.md`, `textos_por_rede.md` e as specs perdem as linhas velhas da seção 1.4.
3. Um só documento de gancho (`roteiro/gancho.md`), por tipo de peça (longo, corte, extra), com o "tum, pim" e o viral como abertura.
4. As travas da seção 1.6, cada uma com teste.
5. Ganchos do Órion: ampliar o guarda de apagar para todo sufixo da fila; normalizar a barra do Windows; matcher para o agendamento do Metricool; G-SEGREDO igual ao do orion-vida; gancho de commit que barra autoria errada e menção a Claude; conferir a janela do modelo.
6. As 4 rotinas da seção 1.1 com o texto novo, a rodada extra de 13/12 desligada e uma checagem semanal: "o texto da rotina é igual ao de `prompts/`".

## 3. Perguntas que só você responde (recomendação primeiro)
- P0. Rotinas velhas: a) atualizo hoje as 4 rotinas com o texto novo e desligo a rodada extra de 13/12; b) só pauso a de pautas das 08:00 e a 2ª tentativa; c) deixo como está.
- P1. Estouro antigo da Pipo no fim do short (pula + pisca + som "estouro"): a) aposentar, fica só o "tum, pim"; b) manter os dois.
- P2. Terror: a) liberado como mistério ou lenda com arrepio leve, sem susto pesado nem estética VHS; b) continua desligado; c) liberado total.
- P3. Quem fala na cena final do corte: a) o narrador fala e a Pipo gesticula; b) texto na tela, sem voz; c) a Pipo ganha voz só ali.
- P4. Chamadas na cena final: a) seguir mais o produto do momento; b) uma chamada só; c) curtir, seguir e loja.
- P5. Quando citar o produto: a) sempre que houver produto ou amostra grátis ativa; b) só quando estiver à venda; c) sempre a loja.
- P6. Estampas por vídeo: a) toda cena épica é candidata e sai 1 estampa por longo; b) toda cena épica vira estampa; c) só quando o título vira frase.
- P7. Linha política: a) não fomentar esquerda nem direita, político só se viralizar (o que você disse às 04:10); b) canal assumidamente à direita na pauta.
- P8. Viral de pessoa real (fofoca): a) conta o fato, sem foto nem voz da pessoa, com o nosso desenho ou imagem de licença livre; b) libera imagem de notícia com crédito.
- P9. Duração do longo: a) mirar 10 a 10,5 min quando o tema sustentar, mínimo 8; b) 8 a 10,5 livre.
- P10. Fontes: a) 3 por ponto na pauta, 2 por fato no roteiro; b) 3 em tudo.
- P11. Pipo "charmosa" (até 1 vídeo por semana, de 12/12): a) aposentar, porque a Pipo agora é pequena e de fundo; b) manter.
- P12. Publicação: a) YouTube pela API do Órion local e IG pela API da Meta, Buffer de reserva (suas decisões de 15 e 18/12); b) tudo pelo Buffer, como está no prompt de 21/12.
- P13. Pauta escolhida para vender produto (Aura em 24 e 25/12): a) deixar como exceção única e, daqui em diante, produto só depois do vídeo; b) trocar a pauta de 24 e 25/12 agora.
