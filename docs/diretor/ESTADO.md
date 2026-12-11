# ESTADO do PipoPop (gerado por kit/estado.py em 11/12 15:49; não editar)

## Agora
- produzir: - · agendar: - · trava ativa: True · comentários pendentes: 35

## Pauta (07/12: banco brasileiro aposentado; o canal nasce em inglês para os EUA)
- O Diretor escolhe o GÊNERO (docs/sistema/roteiro/cartoes/INDICE.md); o pesquisador de tendências (G1) acha o TEMA em alta nos EUA dentro dele.
- O roteiro.json traz o bloco "pauta" {tema, tendencia {fonte, sinal}, atencao (5 notas, >= 7)}; `kit/gancho.py` cobra (FALHA no H e C, AVISO no M).

## Fila, últimos 7 dias (evite repetir tema)
| pasta | tema | aposta | Gemini | QA-Claude | agendado |
|---|---|---|---|---|---|
| 2026-12-04_C | por que o gato não faz barulho: o mito nórdico da fita Gleip | ousado | 8.5 | APROVA | sim |
| 2026-12-04_H | Mary Celeste (achado em 4/12/1872): o mistério real e a part | seguro | 9.0 | APROVA | sim |
| 2026-12-04_M | pisca-pisca que dá nó sozinho: experimento do barbante na ca | seguro | 8.8 | APROVA | sim |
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

## Pedidos do Lucas (prioridade)
- 11/12 (Lucas: "tô com um limite pra gastar até sábado"): **ADIANTAR**. Até sábado 13/12, se o dia que a rodada ia produzir já estiver completo (C, M e H na fila), produza o PRIMEIRO dia seguinte que tiver pilar faltando (12/12 -> 13/12 -> 14/12), com as regras de hoje (lote 2 e E-MUSICA: `kit/batida.py` antes do render; IG/FB "espera Chrome"). Um dia por rodada.
- 11/12 (lote 2 dos reels, para o banco do C/H; checar 2 fontes): **"Newton stuck a needle behind his own eye"** (absurd-true-history; caderno "Of Colours", Cambridge MS Add. 3975, e carta a Locke de 1691; virada: as cores acontecem no cérebro, o magenta nem está no arco-íris; o reel de @marcondes.ai fez 192 mil curtidas) · **paradoxo de Zenão** ("you never reach the wall", 26 mil) · **enigma das garrafas** no cartão logic-puzzle (versão nossa: a garrafa estragada, 245 mil curtidas no original).
- 11/12 (Lucas): **experimento E-APRES a partir de 12/12** (docs/diretor/EXPERIMENTOS.md): nos C/M explicativos, dia PAR = Pipo apresentadora fixa (`"pipo_apresentadora": true` na decupagem, decupagem.md "Padrões de tela"), dia ÍMPAR = como hoje; meta.json `"experimento": "E-APRES"` e `"braco"`. E-FUNIL espera o Lucas dizer o mimo: não rodar antes.
- 11/12 (Lucas, aprovado na conversa dos reels): **série "Spot the clue" (cartão spot-the-clue, H + C)**. Na próxima produção sem pedido mais urgente: parte 1 no H (3 suspeitos A/B/C, caso leve e doméstico, pista física no cenário, "Who's lying?") e parte 2 no C do MESMO dia, que fica na fila e é publicada no dia seguinte, no slot do C. Ep. 1 sugerido: "The missing pie" (Thanksgiving/Natal americano). Guarda dura: pista nunca é a aparência; culpado sorteado.
- 11/12 (Lucas): **"The Pipo in 18 styles"** (M ou C, uma vez): o mesmo estouro da Pipo passando pelos 18 estilos, com a lista crescendo na tela e corte seco a cada estilo (docs/sistema/estilos_polimento.md). Gancho de exemplo: "You've seen her pop once. Never like this." Encaixar num dia sem tema forte de atualidade.
- 06/12 (Lucas, via Órion) para 07/12: H 07/12: A Loira do Banheiro no banheiro da firma (pauta h-lenda-loira do banco; gancho 'Na escola você ria dela. Na firma, ela respondeu.'; virada: ela só aparece pra quem deixa a torneira pingando e só quer que alguém feche). OK do Lucas em 06/12 ao vivo. ATUALIZADO 06/12 (Lucas): TERROR DESLIGADO até o canal ter estética e voz próprias; contar como MISTÉRIO/LENDA LEVE, sem susto pesado, sem estética VHS/analog horror e sem neon synthwave (o H do Papai Noel em neon_cinema foi apagado, nota 2); estilo de mistério já usado com sucesso (ex.: o do Mary Celeste). Final sem verbo de pedido (comenta/compartilha/marca/manda pra quem): só pergunta ligada ao conteúdo ou convite a rever um detalhe real; meta de interação = envio e rever. Antes do render completo, o produtor renderiza 1 quadro de teste e o QA-Claude confere estilo, proporções e camadas; personagem humano com folha de poses. Pipo nunca sobre o corpo de ninguém.
  - H 05/12: história inspirada em Your Name (Kimi no Na wa), paráfrase com personagens e lugares próprios, sem nomes nem visual do filme. Primeira fala exata: "Qual o seu nome?", logo seguida de "Ele não lembrava o nome dela". No lugar da fita, um par de pulseiras, uma para cada um. Capricho na animação das pulseiras (brilho, cor, o momento em que as duas se encontram). O final não tem conclusão e emenda de volta na pergunta "Qual o seu nome?" do começo, fechando o loop, como no Midas.
- 04/12 (Lucas): os horários intermediários de 03/12 (16h, 18h) valeram só naquele dia, porque a produção não tinha rodado. Agendar sempre nos slots padrão de guardrails.SLOTS. 05/12 (Lucas): a grade padrão voltou a ser a ORIGINAL de 26/11: seg-qui 12h07, 18h33, 21h17; sex 11h37, 17h04, 20h43; sáb 10h41, 15h52, 19h06; dom 11h13, 15h38, 19h09.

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
| 26/11 | Limite do Metricool grátis (20 posts/mês, por rede) | A) Starter, cerca de US$ 25/mês, sem limite; B) API direta grátis do YouTube e da Meta (o Lucas cria as chaves uma vez, ~15 min com o Claude guiando no Chrome); C) depender do Chrome dele aberto | B (grátis e funciona sem o PC); A se quiser zero manutenção | Metricool só para os vídeos novos do YouTube e Instagram; resto pelo Chrome quando ele estiver aberto | FEITO: B (Lucas criou as chaves do YouTube e da Meta em 05/12; ficam fora do repo) |
| 26/11 | Apagar a tarefa antiga "Pipo - publicação em lote (Studio)" de 24/11 (08:41) | o Lucas apagou por engano as novas; a semanal antiga foi reescrita pelo Claude; a de lote antiga não pôde ser reescrita | apagar no painel | o Vigia das 09:23 cobre o lote | FEITO (Lucas apagou, 26/11) |
| 26/11 | Modo enxuto (o limite de uso de 5 h estourou 3x com cerca de 25 agentes/dia) | A) gerente + O1 principal + 1 organizador de produção leve + QAs; B) estrutura completa com 2 vídeos/dia; C) tudo como está, aceitando atrasos | A | a produção de 27/11 roda o A se ele não responder | APLICADO 28/11 com OK do Lucas (produção enxuta; vigia 1x/dia sonnet); lapidação na Fase B do Órion de Vídeo (branch orion-video) |

## Último handover (2026-12-11.md)

## Escada de melhoria (últimas 4; o próximo vídeo ataca o ponto mais fraco)
| data | pasta | pilar | melhoria | melhor que o anterior? | ponto fraco |
| 06/12 | 2026-12-06_C | C | raptor do tamanho de um peru; maquete (tilt-shift); cozinha única com ação física; bicho próprio com folha de poses | SIM (Gemini: mais dinâmico, sombras e adereços contextuais; piorou fundo do meio genérico e cena da máquina de escrever desconexa). Gemini visual 7; QA-Claude CORRIGE -> APROVA (1 rodada) | cena sem relação com a fala (objeto 'máquina de escrever' na fala das penas); primo do cartaz parecia bicho aquático |
| 06/12 | 2026-12-06_M | M | 12.12/carrinho cheio; isometrico_lofi com 4 ambientes novos (lofi_lugares.py); troca de lugar a cada assunto | NÃO (Gemini: o M de 05/12 tem hook e ritmo melhores; piorou fluidez, transição do museu e carrinho poluído; melhorou perspectiva e fundos ligados à fala). Gemini 8,5 visual; QA-Claude APROVA | gancho menos envolvente e ritmo: 12 cenas picotam a piada; próximo M com menos cenas e hook visual forte |
| 06/12 | 2026-12-06_C (Marie Curie) | C | pedido do Lucas: cadernos radioativos; infografico_vintage com lugares novos; alturas em px por elemento; Pipo sempre ao lado | (sem comparativo: substituiu o raptor, reprovado pelo Lucas). Gemini ~8 (visual 8,5); QA-Claude CORRIGE -> APROVA | gancho de 12 palavras; terço inferior pouco ocupado |
| 06/12 | 2026-12-06_H (creepypasta) | H | pedido do Lucas: releitura da babá e da estátua do palhaço, Papai Noel de tamanho real; neon_cinema; tabela de alturas | SIM (Gemini: plot twist e tensão melhores que o H de 05/12; piorou fundo synthwave/profundidade). Gemini 6,0 (visual 6); QA-Claude CORRIGE -> APROVA; abaixo_do_qa | neon doce demais para terror; grade conflita com móveis: próximo H de terror com vhs_analog_horror ou quadro_investigacao |

## Lições vivas do Diretor
Lições datadas, 1 a 3 linhas cada. Leia antes de começar; acrescente 1 no fim.
- 03/12 (Lucas): estilo misto vale já na vigia de 03/12 (ele perguntou por que o C saiu no antigo; não forçar classico) (kit2d/estilo.py; `PIPO_ESTILO=classico` volta ao antigo). Lugar fora dos moldes C/M/H ainda sai no visual antigo (handover 0023): passe para misto_cen.py antes de usar. Objeto novo de vídeo (ex.: kit2d/oxigenio.py) vai para o main no mesmo dia, senão o próximo não consegue refazer.
- 04/12: os 3 produtores passaram de 150 mil e o dia fez ~1,6 mi em agentes; o gasto é redesenhar gente e apoio. Antes de elenco/lugar novo, pôr personagem pronto no molde; limitar a 1 lugar novo por dia.
- 05/12: o limite semanal acabou no meio da produção (reset sáb 8h); a vigia salvou M e H. Fim de semana de limite: produzir primeiro o mais barato e deixar reserva quando houver folga.
- 06/12 (Lucas): reprovou C raptor e H por tema fraco, proporção, Pipo sobre o peito e camadas. Ao refazer: tabela de alturas em px por elemento antes do render, Pipo ao lado, história com sentido contínuo. Tema interessante vence truque de estilo. Gemini com busca em 429: use WebSearch.
- 06/12 (Lucas, nota 2): H creepypasta Papai Noel (neon_cinema) apagado: Buffer removido, Metricool virou rascunho (id 456604601). Lição: creepypasta em neon synthwave e personagem humano genérico não funcionam; testar o estilo num quadro e mostrar ao Lucas antes de produzir H novo.
- 06/12 (Órion): retomar 6 agentes em paralelo, cada um já com 150-200k de contexto, estourou o limite de 5 h (reincidência da lição de 26/11). Rodada nova de debate = agentes NOVOS e enxutos, no máximo 3 por vez; nunca retomar agente grande só para tarefa nova.
- 07/12 (Lucas, bronca): o Diretor parou a produção dizendo que o TTS estava bloqueado, testando o edge_tts cru em vez do kit/tts.py que já funcionava. Regra: nunca declarar bloqueio por validação própria; use o caminho que já funcionou; só pare após 2 tentativas reais, com o erro exato.
- 08/12: produtor não consegue disparar subagentes; o Diretor roda o QA-Claude (sonnet, ~70k) depois de cada produtor e decide se paga a rodada de correção (guardrail aceita CORRIGE sem regra dura só com nota de decisão no qa_claude.md). Agente de roteiro retomado para a decupagem custou pouco; produtor sempre novo.
- 09/12: Buffer YouTube exige categoryId (kit/buffer.py agora m

[CORTADO: passou do teto de 14000 caracteres; enxugue a fonte maior]
