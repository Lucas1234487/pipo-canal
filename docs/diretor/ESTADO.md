# ESTADO do PipoPop (gerado por kit/estado.py em 05/12 19:27; não editar)

## Agora
- produzir: - · agendar: - · trava ativa: False · comentários pendentes: 18

## Pauta (duas trilhas; regras em docs/sistema/09_BANCO_DE_PAUTAS.md)
- M = atualidade: G1 pesquisa o assunto do momento todo dia (cite as marcas e nomes que o público conhece).
- H e C saem do banco (dados/banco_pautas.jsonl), pela rotação abaixo; pode trocar por outra do banco ou nova, se passar no filtro de atenção (>= 7/10). `kit/gancho.py` cobra o bloco "pauta" no roteiro.json; `kit/pauta.py usar <id> <data>` ao pôr na fila.
- 2026-12-05 H: [H-MUNDO] h-mundo-ultima-frase: Um mundo em que você ouve a última frase que cada pessoa vai te dizer na vida. Gancho: "Ele ouviu a última frase que a mãe ia dizer pra ele. Era uma bronca." Virada: Ele passa anos evitando a bronca; quando ela vem, é 'você esqueceu o casaco', aos noventa anos.
- 2026-12-05 C: [C-TELA] c-tela-raptor: O velociraptor de 'Jurassic Park' era do tamanho de um peru e tinha penas. Gancho: "O bicho que te assustou no filme tinha o tamanho de um peru." Virada: O monstro do filme foi feito com base em outro dinossauro maior, e o raptor de verdade tinha penas.
- 2026-12-06 H: [H-LENDA] h-lenda-loira: A Loira do Banheiro, contada como se fosse no banheiro da firma. Gancho: "Na escola você ria dela. Na firma, ela respondeu." Virada: Ela não aparece pra quem chama; aparece pra quem sempre deixa a torneira pingando, e só quer que alguém feche.
- 2026-12-06 C: [C-ESE] c-ese-girar: E se a Terra parasse de girar por 1 segundo. Gancho: "Se a Terra parasse um segundo, você não para. Você sai voando." Virada: No equador você anda a uns 1.670 km/h sem sentir; a parada joga tudo para o leste.

## Fila, últimos 7 dias (evite repetir tema)
| pasta | tema | aposta | Gemini | QA-Claude | agendado |
|---|---|---|---|---|---|
| 2026-11-28_C | de onde vem a poeira de casa | seguro | 8.6 | APROVA | sim |
| 2026-11-28_H | olhos pra frente parte 2: dinossauros | evolucao | 8.4 | APROVA | sim |
| 2026-11-29_C | por que a areia queima e o mar não | seguro | 9.2 | APROVA | sim |
| 2026-11-29_M | amigo secreto: alguém sempre tira o próprio nome (matemática | ousado | 8.8 | APROVA | sim |
| 2026-11-30_C | por que o pernilongo zune no ouvido (cantada afinada) | seguro | 8.2 | APROVA | sim |
| 2026-11-30_H | olhos pra frente parte 3: primatas e regra invertida | seguro | 6.3 | APROVA | sim |
| 2026-11-30_M | promessa de ano novo funciona (46% x 4%) | ousado | 8.0 | APROVA | sim |
| 2026-12-01_C | por que a vó é a única que não sente o cheiro da casa dela ( | seguro | 8.5 | CORRIGE | sim |
| 2026-12-01_H | Sopa de pedra no prédio (lenda, ATU 1548): porta 702 que nun | seguro | 5.8 | APROVA | sim |
| 2026-12-01_M | golpe da voz clonada: 3 segundos de áudio bastam (McAfee) e  | ousado | 8.6 | CORRIGE | sim |
| 2026-12-02_C | efeito festa de coquetel (próprio nome no canal ignorado) +  | ousado | 7.4 | APROVA | sim |
| 2026-12-02_H | cachorro acusado pelo prédio inteiro que estava salvando o b | seguro | 6.8 | APROVA | sim |
| 2026-12-02_M | retrospectiva musical do ano (semana de lançamento das retro | seguro | - | APROVA | sim |
| 2026-12-03_C | e se o oxigênio sumisse por 5 segundos: o ouvido reclama (ta | ousado | 6.2 | APROVA | sim |
| 2026-12-03_H | Rei Midas e o toque de ouro, em 2 capítulos, sem conclusão,  | ousado | 8.4 | APROVA | sim |
| 2026-12-03_M | uva-passa no arroz da ceia: recado de fartura (Roma antiga:  | seguro | - | APROVA | sim |
| 2026-12-04_C | por que o gato não faz barulho: o mito nórdico da fita Gleip | ousado | 8.5 | APROVA | sim |
| 2026-12-04_H | Mary Celeste (achado em 4/12/1872): o mistério real e a part | seguro | 9.0 | APROVA | sim |
| 2026-12-04_M | pisca-pisca que dá nó sozinho: experimento do barbante na ca | seguro | 8.8 | APROVA | sim |
| 2026-12-05_C | o gato de Schrödinger nunca existiu: era um experimento ment | ousado | 7.8 | APROVA | sim |
| 2026-12-05_H | Duas pulseiras e um nome que some (pedido do Lucas, inspiraç | ousado | 6.2 | APROVA | sim |
| 2026-12-05_M | GTA VI: curiosidades confirmadas (data, vendas do 1º dia seg | seguro | 5.4 | APROVA | sim |

## Pedidos do Lucas (prioridade)
- 04/12 (Lucas), PAUTAS DE SÁBADO 05/12, prioridade sobre o banco e a pesquisa G1 (produzir exatamente estas 3, estilo misto, slots padrão 17h52 C, 19h06 M, 20h37 H):
  - C 05/12: o gato de Schrödinger (o experimento mental de 1935, o que ele quer mostrar e o que é mito). Fatos checados em 2 fontes.
  - M 05/12: GTA VI, curiosidades. Só fatos confirmados pela Rockstar ou em 2 fontes confiáveis; boato marcado como boato; nada de data ou preço sem fonte. Sem imagem ou personagem do jogo desenhado igual (só referência e texto).
  - H 05/12: história inspirada em Your Name (Kimi no Na wa), paráfrase com personagens e lugares próprios, sem nomes nem visual do filme. Primeira fala exata: "Qual o seu nome?", logo seguida de "Ele não lembrava o nome dela". No lugar da fita, um par de pulseiras, uma para cada um. Capricho na animação das pulseiras (brilho, cor, o momento em que as duas se encontram). O final não tem conclusão e emenda de volta na pergunta "Qual o seu nome?" do começo, fechando o loop, como no Midas.
- 04/12 (Lucas): os horários intermediários de 03/12 (16h, 18h) valeram só naquele dia, porque a produção não tinha rodado. Agendar sempre nos slots padrão de guardrails.SLOTS. 05/12 (Lucas): a grade padrão voltou a ser a ORIGINAL de 26/11: seg-qui 12h07, 18h33, 21h17; sex 11h37, 17h04, 20h43; sáb 10h41, 15h52, 19h06; dom 11h13, 15h38, 19h09.
- 30/11: publicar o ep019 (H parte 3 da série olhos pra frente, hoje na reserva) num slot de 30/11 ou num slot extra, marcado abaixo_do_qa; corrigir antes o que o QA pediu em CORRIGE. Fecha a série.
- Série H em 3 partes, dias seguidos (parte 1 = ep013, 26/11; parte 2 = ep015, 28/11 19h06 (o H de 27/11 não saiu); parte 3 = próximo H, 29/11): "E se os animais tivessem olhos pra frente?" (cotidiano, dinossauros, evolução até a sociedade). Brief completo em docs/diretor/series/olhos_pra_frente.md.

## Pautas usadas (últimas 12)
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

## Decisões do Lucas
Só entra aqui o que é drástico para o negócio (dinheiro, mudar identidade do canal, apagar coisa pública, contas novas, risco legal). O resto o Diretor decide. Enquanto o Lucas não responde, vale a "alternativa enquanto isso". Quando ele perguntar "tem decisão pra mim?", o Diretor traz esta lista em poucas linhas.

| Data | Decisão | Opções | Recomendação do Diretor | Alternativa enquanto isso | Status |
|---|---|---|---|---|---|
| 26/11 | Limite do Metricool grátis (20 posts/mês, por rede) | A) Starter, cerca de US$ 25/mês, sem limite; B) API direta grátis do YouTube e da Meta (o Lucas cria as chaves uma vez, ~15 min com o Claude guiando no Chrome); C) depender do Chrome dele aberto | B (grátis e funciona sem o PC); A se quiser zero manutenção | Metricool só para os vídeos novos do YouTube e Instagram; resto pelo Chrome quando ele estiver aberto | aberta |
| 26/11 | Apagar a tarefa antiga "Pipo - publicação em lote (Studio)" de 24/11 (08:41) | o Lucas apagou por engano as novas; a semanal antiga foi reescrita pelo Claude; a de lote antiga não pôde ser reescrita | apagar no painel | o Vigia das 09:23 cobre o lote | FEITO (Lucas apagou, 26/11) |
| 26/11 | Modo enxuto (o limite de uso de 5 h estourou 3x com cerca de 25 agentes/dia) | A) gerente + O1 principal + 1 organizador de produção leve + QAs; B) estrutura completa com 2 vídeos/dia; C) tudo como está, aceitando atrasos | A | a produção de 27/11 roda o A se ele não responder | APLICADO 28/11 com OK do Lucas (produção enxuta; vigia 1x/dia sonnet); lapidação na Fase B do Órion de Vídeo (branch orion-video) |

## Último handover (0029_2026-12-05_pedidos-lucas.md)

## Escada de melhoria (últimas 4; o próximo vídeo ataca o ponto mais fraco)
| data | pasta | pilar | melhoria | melhor que o anterior? | ponto fraco |
| 04/12 | 2026-12-04_H | H | Mary Celeste no aniversário do achado; virada "virou conto"; convés com 1º plano; navio.py | NÃO (Gemini: Midas mais fluido; vai-e-vem entre mito, fato e autor; personagens desancorados). Gemini 9,0 (visual 8, antes da correção); QA-Claude CORRIGE (fato + 11 visuais) -> 2 passadas -> APROVA | MUDANÇA MAIOR no próximo H: uma linha do tempo só, 1 personagem seguido do começo ao fim, virada única, personagens do molde já apoiados |
| 05/12 | 2026-12-05_C | C | gato de Schrödinger (pedido do Lucas): parte do presente fechado, Pipo incha antes de estourar, retrato e átomo desenhados | NÃO (Gemini: o gato/Gleipnir de 04/12 integra melhor a piada ao cenário; árvore de Natal polui; explicação picotada). Gemini 7,8 (visual 7,5); QA-Claude CORRIGE -> APROVA (1 rodada) | objeto de cena sem relação com a fala; conceito abstrato: próximo C com cenário só do que a fala cita e ação física contínua |
| 05/12 | 2026-12-05_M | M | GTA VI (pedido do Lucas): só texto e desenho genérico; legenda longa quebra em blocos (compose.py) | NÃO (Gemini: o pisca-pisca é mais coeso). Gemini 5,4 (objeção de data é falso positivo); QA-Claude CORRIGE -> APROVA; abaixo_do_qa | cenário parado enquanto o assunto muda: próximo M troca de ambiente a cada assunto |
| 05/12 | 2026-12-05_H | H | pulseiras (pedido do Lucas): um rapaz do começo ao fim, virada única no caderno, toque com anéis de luz, loop | SIM (Gemini: roteiro e efeitos melhores; piorou profundidade e apoio na ponte). Gemini 6,2; QA-Claude CORRIGE -> APROVA; abaixo_do_qa | pés sem sombra na ponte, cena plana |

## Lições vivas do Diretor
Lições datadas, 1 a 3 linhas cada. Leia antes de começar; acrescente 1 no fim.
- 24/11 noite: o Lucas avalia bem quando vê tudo numa página com Gostei/Talvez/Não gostei e copia a resposta. Repetir sempre que o motor ganhar coisa nova (página "PipoPop: o que fica").
- 24/11: pedido de paródia de pessoa real/futebol ("Neymaro") recusado com alternativa; explicar o porquê em uma linha.
- 26/11: 10 agentes em paralelo estouraram o limite de 5 h da conta (3 paradas no dia). Um vídeo por vez, organizadores mecânicos no modelo leve, e checar o horário do reset antes de abrir uma leva grande.
- 28/11 (ep015 H): 215 palavras na voz Antonio deram 81 s (2,7 palavras/s), não 65. Para H de 45-65 s, roteiro com até ~170 palavras e rate +10%; conte antes de mandar ao produtor.
- 29/11 (ep019 H parte 3, reincidiu "parte 2/3 derruba"): Gemini 6,6 e 6,0 < 7 bloqueou o H. Falar "Parte três" no 4º segundo e repetir gag (café, agulha) derruba quem chega novo; série em Shorts: cada parte tem que se sustentar sozinha, "parte N" só pequeno na tela, nunca na fala do início.
- 30/11: produtor Sonnet gasta ~300k tokens reescrevendo gen_cenas.py do zero; o Gemini pro está sem cota (use --modelo gemini-3.6-flash ou 2.5-flash) e erra leitura de legenda; o QA-Claude derrubou 3 falsos positivos dele e achou o som ruim do M que o Gemini não viu.
- 01/12: o produtor reencoda o upload.mp4 sozinho e esquece o 720x1280/3,8 MB (correção C saiu 1080p 80 MB): todo brief de produtor/correção exige "ffprobe + guardrails de dentro de fila/" no fim. Roteirista Opus custou só ~85k por vídeo e entregou H forte; o gasto está nos produtores (200-400k por vídeo com correção).
- 02/12: nunca `git add -A` na fila: o produtor deixou frames/ (3 GB) na pasta e o push travou; mande gerar pesados em /tmp/claude-0/heavy e só adicione a pasta do vídeo. SendMessage ao produtor que já tem o contexto é mais barato que produtor novo para 1 ajuste (quadro 1, guardrails).
- 02/12 (Lucas): aprovei H com "resíduos de gosto" e o Lucas achou o gráfico péssimo (cachorro, patas, bebê). Bicho/personagem novo sem teste de poses não vai ao ar: peça a folha de poses antes do render e aborte o abaixo_do_qa quando o defeito é de desenho, não de gosto.
- 02/12 (ciclo 01): no Instagram o horário pesa mais que o pilar e que a nota do Gemini. Das 19h em diante, 6 de 7 reels passaram de 1.000 views; antes das 17h, 0 de 6. A nota do Gemini teve correlação -0,42 com as views (n=18): ela é portão de erro, não previsão de alcance. Julgar a escada pelos números das redes.
- 02/12 (ciclo 02): no Studio, os shorts que mais ficaram (60-68%) abriam falando com quem assiste + contradição + rosto assustado no quadro 0; os piores (28-45%) com número, ordem ou infográfico. Rode `kit/gancho.py` em todo roteiro (E3). A semanal de 06/12 julga E1 e E2; E3 em 09/12 (ler "stayed to watch" no Studio pelo Chrome pessoal).
- 02/12 (ciclo 03): no Studio, todo short faz ~1,1 mil views no 1º dia e depois zera; nenhuma métrica nossa separa quem fura (estamos abaixo da régua em tudo). % visto cai com a duração (-0,69). E4: C/M de 18-26 s em loop (gancho.py cobra 62 palavras). Julgar em 11/12. Não mexer em duração do H nem em abertura antes disso.
- 02/12 (pauta, Lucas): sopa de pedra e cão de Gelert foram "nada a ver": lenda de domínio público que ninguém conhece é morna, não segura. H e C saem do banco (docs/sistema/09_BANCO_DE_PAUTAS.md) com atenção >= 7/10; o M segue a atualidade do dia, citando as marcas pelo nome (Spotify, YouTube). Os exemplos do Lucas são o piso: expanda.
- 03/12 (Lucas): estilo misto vale já na vigia de 03/12 (ele perguntou por que o

[CORTADO: passou do teto de 14000 caracteres; enxugue a fonte maior]
