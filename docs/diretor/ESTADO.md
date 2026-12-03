# ESTADO do PipoPop (gerado por kit/estado.py em 03/12 14:42; não editar)

## Agora
- produzir: - · agendar: ['2026-12-03_M'] · trava ativa: True · comentários pendentes: 2

## Pauta (duas trilhas; regras em docs/sistema/09_BANCO_DE_PAUTAS.md)
- M = atualidade: G1 pesquisa o assunto do momento todo dia (cite as marcas e nomes que o público conhece).
- H e C saem do banco (dados/banco_pautas.jsonl), pela rotação abaixo; pode trocar por outra do banco ou nova, se passar no filtro de atenção (>= 7/10). `kit/gancho.py` cobra o bloco "pauta" no roteiro.json; `kit/pauta.py usar <id> <data>` ao pôr na fila.
- 2026-12-03 H: [H-REGRAS] h-regras-porteiro: Porteiro novo do turno da noite recebe uma folha com regras estranhas do condomínio. Gancho: "Regra três: se o interfone tocar do 13º andar, não atende. O prédio tem doze." Virada: A folha está escrita com a letra dele, datada de amanhã.
- 2026-12-03 C: [C-TELA] c-tela-raptor: O velociraptor de 'Jurassic Park' era do tamanho de um peru e tinha penas. Gancho: "O bicho que te assustou no filme tinha o tamanho de um peru." Virada: O monstro do filme foi feito com base em outro dinossauro maior, e o raptor de verdade tinha penas.
- 2026-12-04 H: [H-MITO] h-mito-midas: Rei Midas pede que tudo que toque vire ouro. Gancho: "Ele pediu pra tudo que tocasse virar ouro. E abraçou a filha." Virada: Ele troca todo o ouro do mundo para ter a filha de volta (versão de Hawthorne, 1852).
- 2026-12-04 C: [C-MITO] c-mito-gato: Por que o gato anda sem barulho: os nórdicos diziam que o som foi usado na corrente do lobo Fenrir. Gancho: "Seu gato anda sem barulho. Os vikings tinham uma explicação." Virada: O som dos passos do gato foi um dos ingredientes da corrente; por isso ele não existe mais.

## Fila, últimos 7 dias (evite repetir tema)
| pasta | tema | aposta | Gemini | QA-Claude | agendado |
|---|---|---|---|---|---|
| 2026-11-26_C | Por que o sorvete dói na testa? 🍦 | - | 8.6 | APROVA | NÃO |
| 2026-11-26_H | animais com olhos pra frente: o cotidiano | ousado | 9.0 | APROVA | sim |
| 2026-11-26_M | black_friday_preco_antes | seguro | 8.8 | APROVA | sim |
| 2026-11-27_C | comida de fim de ano / ciência do panetone | evolucao | 8.0 | APROVA | sim |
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
| 2026-12-03_M | uva-passa no arroz da ceia: recado de fartura (Roma antiga:  | seguro | 6.2 | - | NÃO |

## Pedidos do Lucas (prioridade)
- 03/12 (tarde, vale para a vigia que o Lucas vai rodar à mão hoje): H de HOJE 03/12 = Midas, produzir DEPOIS da uva-passa e agendar às 20h13 (ordem do Lucas, 14h39: oxigênio 16h, uva-passa ~18h, Midas 20h13; o 21h17 fica vazio hoje), estilo misto, voz de sempre (Antonio). Roteiro pronto: docs/diretor/series/midas_roteiro.json (copiar para fila/2026-12-03_H/roteiro.json) e fatos em midas_fatos.md; brief em midas_capitulos.md. Pedido do Lucas: gancho rápido, Capítulo 1 e Capítulo 2 mais lentos, fim sem conclusão que emenda no começo num loop forte (último quadro = quadro 0). Se não ficar pronto até 20h13, vai às 21h17; se nem isso, vira o H de 04/12.
- 03/12 (tarde): M de HOJE 03/12 = refazer a uva-passa no arroz, PRODUZIR PRIMEIRO e agendar às 18h00; se passar no portão depois das 17h45, agendar 15 min depois de pronto, sempre antes das 19h45 (aviso de horário fora da tabela é esperado). A da vigia da manhã se perdeu quando a sessão caiu, nada foi salvo. Molde M, uma cozinha à noite em loop, estilo misto. Objetos novos (ex.: kit2d/ceia_m.py) vão para o main no mesmo dia.
- 03/12 (tarde): oxigênio (2026-12-03_C) foi para 16h00. YouTube já movido no Metricool (novo id 452945352). Vigia: LOGO NA POSSE, mover Instagram e Facebook no Buffer de 18h47 para 16h00 (ids em fila/2026-12-03_C/agendado.json) e atualizar o agendado.json; se já passou das 15h50, deixar como está e registrar.
- 03/12: estilo misto já vale HOJE para tudo que a vigia produzir (não forçar PIPO_ESTILO=classico).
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

## Último handover (0023_2026-12-03_estilo-misto.md)

## Escada de melhoria (últimas 4; o próximo vídeo ataca o ponto mais fraco)
| data | pasta | pilar | melhoria | melhor que o anterior? | ponto fraco |
| 02/12 | 2026-12-02_C | C | 2º lugar no MOLDE C (festa_firma, 13 objetos desenhados, desfoque no final) + final LIMPO (1 imagem, sem botões) + quadro 0 mudo (nome cochichado atravessa o barulho) + ângulo novo (65% x 20%, memória de trabalho) | NÃO (Gemini: A, sala da vó, vence pela emoção afetiva; B melhorou fundo ligado à fala e metáfora do porteiro; piorou ancoragem no chão e dado científico abstrato). Gemini plateia 7,4 (visual 6; várias queixas eram falsos positivos, QA-Claude confirmou); QA-Claude CORRIGE -> APROVA (1 rodada) | dado 65%/20% abstrato e sem emoção; pés atrás do bufê no final; tema frio: próximo C precisa de emoção universal antes do dado |
| 02/12 | 2026-12-02_M | M | 2º lugar do MOLDE M (sala_sofa) + Pipo sempre apoiada no braço do sofá com sombra grande (ponto fraco do M anterior) + emoção/espelho antes do dado ("30 ANOS E MEIO") + LP/fonte em escala; fala marca que é "uma pesquisa" (Deezer 2018, 1.000 britânicos) | SIM (Gemini: fundo ligado à fala, profundidade e curiosidade melhores; piorou: ritmo final sem a tensão da contagem do A e mascote ainda passiva). Gemini plateia 6,4 (visual 6,5; "Pipo flutuando" foi falso positivo, QA-Claude confirmou); QA-Claude CORRIGE -> APROVA (1 rodada) | mascote passiva (apoiada mas sem ação na cena); ritmo do final; fato de pesquisa de 2018 fraco como notícia: próximo M com gancho de data/utilidade |
| 02/12 | 2026-12-02_H | H | MUDANÇA MAIOR: perigo no quadro 0 (cão arrastando o carrinho às 3 da manhã), plot semeado em 8 s (cachorro latindo pro teto), virada "o teto cai" + lenda de Gelert com final leve, 37 cenas com cortes de 1-3 s, lugar novo quarto_bebe no molde H, bicho cachorro caramelo; segurança: bebê sempre seguro | SIM (Gemini: roteiro com mais tensão, ritmo ágil, reviravolta impactante; piorou: profundidade e pés/patas sem apoio em algumas cenas, queda do teto plana). Gemini plateia 6,8 (visual 5); QA-Claude CORRIGE -> APROVA (1 rodada); publicado abaixo_do_qa | pés/patas sem apoio sólido; rosto do cão na faixa da legenda; queda do teto sem impacto: próximo H precisa de efeito de virada mais forte e profundidade |
| 02/12 | AVALIAÇÃO DO LUCAS | todos | ver docs/diretor/avaliacoes_lucas/2026-12-02.md | H: gráfico péssimo (cachorro horroroso, patas desconectadas, bebê grudado na cara da mãe); C/M: ok, nada extraordinário; M: tema da retrospectiva elogiado | anatomia/conexão de membros de bicho novo, sobreposição de personagens (bebê x rosto), subir de "ok" para extraordinário |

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
- 02/12 (ciclo 03): no Studio, todo short faz ~1,1 mil views no 1º dia e depois zera; nenhuma métrica nossa separa quem fura (estamos

[CORTADO: passou do teto de 14000 caracteres; enxugue a fonte maior]
