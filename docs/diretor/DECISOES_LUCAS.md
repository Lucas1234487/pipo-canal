# Decisões para o Lucas

Só entra aqui o que é drástico para o negócio (dinheiro, mudar identidade do canal, apagar coisa pública, contas novas, risco legal). O resto o Diretor decide. Enquanto o Lucas não responde, vale a "alternativa enquanto isso". Quando ele perguntar "tem decisão pra mim?", o Diretor traz esta lista em poucas linhas.

| Data | Decisão | Opções | Recomendação do Diretor | Alternativa enquanto isso | Status |
|---|---|---|---|---|---|
| 26/11 | Limite do Metricool grátis (20 posts/mês, por rede) | A) Starter, cerca de US$ 25/mês, sem limite; B) API direta grátis do YouTube e da Meta (o Lucas cria as chaves uma vez, ~15 min com o Claude guiando no Chrome); C) depender do Chrome dele aberto | B (grátis e funciona sem o PC); A se quiser zero manutenção | Metricool só para os vídeos novos do YouTube e Instagram; resto pelo Chrome quando ele estiver aberto | FEITO: B (Lucas criou as chaves do YouTube e da Meta em 05/12; ficam fora do repo) |
| 26/11 | Apagar a tarefa antiga "Pipo - publicação em lote (Studio)" de 24/11 (08:41) | o Lucas apagou por engano as novas; a semanal antiga foi reescrita pelo Claude; a de lote antiga não pôde ser reescrita | apagar no painel | o Vigia das 09:23 cobre o lote | FEITO (Lucas apagou, 26/11) |
| 26/11 | Modo enxuto (o limite de uso de 5 h estourou 3x com cerca de 25 agentes/dia) | A) gerente + O1 principal + 1 organizador de produção leve + QAs; B) estrutura completa com 2 vídeos/dia; C) tudo como está, aceitando atrasos | A | a produção de 27/11 roda o A se ele não responder | APLICADO 28/11 com OK do Lucas (produção enxuta; vigia 1x/dia sonnet); lapidação na Fase B do Órion de Vídeo (branch orion-video; a pasta foi para docs/arquivo/raiz/orion-video/) |

## Decisões de 19/12/2026 (virada para o ecossistema; texto literal em `docs/diretor/pedidos_lucas/2026-12-19_ecossistema.md`, regras em `docs/diretor/ecossistema/regras.md`)

| Hora (UTC) | Decisão do Lucas (citação curta) | O que passa a valer | O que substitui |
|---|---|---|---|
| 04:03 | "Libera as 3 regras." | Política, religião e futebol liberados. Canal à direita, anarcocapitalista; futebol de todos, a Pipo torce pelo Manchester City; a Pipo é agnóstica. `kit/guardrails.py` PROIBIDAS fica vazia. Escudo de clube e rosto ou nome de jogador em estampa ou miniatura dão AVISO (marca e direito de imagem) | Temas proibidos de 21/11 (Bíblia §0 e GUARDRAILS §1: nunca política, religião, futebol) |
| 04:03 | "Sobre gasto é tudo de graça. Tudo de graça." | Tudo grátis, sem exceção (ferramentas, voz, 3D, loja, e-book) | Regra de gasto antiga ("tudo grátis até os números provarem": pago liberado com curtida/view acima de 5% ou vídeo acima de 50 mil views) |
| 04:03 | "o quarto tem que ser um curta cinematográfico" | 4 longos por semana: quarta dark, sexta animação séria, sábado 3D, domingo curta cinematográfico, 11:00, a partir de 23/12 (`guardrails.LONGOS`, pastas `_LD`, `_LA`, `_L3`, `_LF`) | 1 longo por semana, terça 11:00 (12/12) |
| 04:10 | "A Pipa é mascote, sempre. Ela não é narradora. Eu acho que ela pode manter o desenho." | Pipo mascote, sem fala, mesmo desenho; público de 18 e de ~35 que se sente com 25 | Ideia de redesenho drástico da Pipo (R05) |
| 04:10 | "não fomentar nada de esquerda, de cultura woke" | Tema político só se viralizar e a Pipo tiver de citar; filtro de pauta do Diretor, não trava de palavra | - |
| 09:46 | "de 8 a 10 e meio, tá certo" | Longos de 480 a 630 s em todos os formatos (`LIMITES_LONGO`, `decupagem.DUR_LONGO`) | 6 a 9 min (12/12) |
| 09:46 | "o vídeo feito em português e a gente tem áudio em inglês, faixa de áudio em inglês" | Desde 20/12 o vídeo nasce em PT em todas as redes; inglês só como faixa de áudio dos longos no YouTube (`kit/faixa_en.py`). E-IDIOMA encerrado | YouTube em inglês de 07/12 (vídeo nascendo em EN, versão PT para IG/FB, faixa PT no YouTube) e o E-IDIOMA de 12/12 |
| 09:46 | "Perfeito sobre os cortes, pode ser 20 por semana." | Cada longo marca 6 cortes e publica 5; meta de 20 por semana, piso de 2 por dia; alta rotatividade: 2 no dia e o resto até +3; normal: 1 no dia e o resto até +6; 1º corte só depois do longo público (`kit/cortes.py`) | Cortes em +3 a +7 dias, espaçados de 2, nunca 2 no mesmo dia (09/12) |
| 04:03 a 09:46 (R31) | cena final "da Pipo pedindo like... Siga para valorizar o ensino" | Corte de longo pode ter UMA chamada na cena final de 3 s (siga, curtir, comentar, guia ou loja); no Facebook sem "curte" falado; gancho e corpo continuam sem pedido; short extra em loop sem cena final (`kit/contrato_roteiro.py`) | Pedido de like proibido no vídeo inteiro (06/12) |
| 09:46 | "Tudo liberado os bancos de imagem." | Pexels, Pixabay, Unsplash, Coverr e Mixkit aceitos com URL da página, data, nome do banco e licença guardados (`kit/licencas.py`). Giphy, Tenor, Google sem licença e ESA continuam proibidos | Só domínio público, CC0 e CC BY (07/12) |
| 09:46 | "Eu quero ver essas prévias dos 3D antes... Mesma coisa com a estética." | Estilo do 3D e estética esperam as prévias para ele escolher | - |
| 09:46 | "com esse cocoro pode fazer, mas tem que ser gratuito" | Kokoro liberado (grátis) | Instalação do Kokoro esperando o sim (03/12) |
| 09:46 | "Comentários políticos tudo igual." | Responder comentário político como os outros, sem pedir o sim dele (04:11: "você pode e deve responder os comentários") | - |

## 19/12/2026, chamada de voz (12:46): loja, estampa e Pipo
- O canal é o foco; loja e camisetas são marketing (R63). Estampa só quando o título vira frase de camiseta (R64), estilosa por si (R65).
- A Pipo fica pequena, detalhe minúsculo em segundo plano; só uma linha própria é focada nela; pode ter variações por tema, como o Stan Lee nos filmes (R44, R66).
- A arte da estampa aparece no vídeo em algum momento, para reaproveitar frame (R48); o portão confere `meta.cena_estampa_s`.
- O Diretor pesquisa e propõe o tema da semana (R67). Texto literal em docs/diretor/pedidos_lucas/2026-12-19_ecossistema.md.
- Pauta (12:48): o foco é o viral recente (fofoca, meme, acontecimento) como gancho, com conhecimento por trás; não fica só em mitologia e astronomia (R68).

## 22/12/2026: revisão das regras (texto literal em `docs/diretor/pedidos_lucas/2026-12-22_revisao_regras.md`)
- Vale acima de tudo `docs/diretor/ecossistema/REGRAS.md`, versão única; `regras_historico_1912.md` (R01 a R87) e `docs/sistema/02_GUARDRAILS.md` viram histórico.
- Terror liberado. Pauta neutra; tema político que viralizar entra com o ponto de vista da direita.
- Foto de notícia com crédito pode; mostrar rosto ou vídeo da pessoa, quando der, é melhor.
- Cena final do corte: narrador fala, Pipo gesticula; chamadas: seguir e o produto do momento, sempre que houver produto ou amostra grátis.
- No mínimo 1 estampa por vídeo, mais se houver mais cenas boas.
- Duração do longo livre entre 8 e 10,5 min. Fontes: 3 por ponto na pauta, 2 por fato no roteiro.
- O estouro da Pipo no fim continua junto do "tum, pim". Pipo "charmosa" aposentada.
- Publicação: YouTube e Instagram pela API do Órion local, Buffer de reserva, Chrome por último.
- Pauta Aura de 24 e 25/12 é exceção única; daqui em diante o produto vem depois do vídeo.
- As 4 rotinas velhas (pautas, 2ª tentativa, vigia, semanal) ganham o texto novo de `docs/diretor/prompts/`.

## 27/12/2026
- 09h46: aprovou o piloto de 1min10 das "7 profissões" e fechar as 7 vagas nesse estilo.
- 10h16: "por que tá com um dia sem vídeo agendado? [...] A gente tem produção pra caramba feita aí. E já agenda toda essa brincadeira." 10h20: "Não só lá, em todos os lugares, com estratégias." Virou `ESTRATEGIA_REDES.md`, `kit/calendario.py` e o recado `2026-12-27_calendario_cheio.md`.
- Causa do TikTok vazio: 12 pastas (cortes K e batalhas R) foram agendadas sem o TikTok no recado.
- Achado no caminho: o app da Meta que publica no Facebook estava "Em desenvolvimento"; desde 24/12 12h15 os posts feitos pela API não aparecem para o público (1 a 4 views em 5 posts). 12h05: "Ok". 12h12: política colada, app publicado, sem termo nenhum na tela; Raio, Aura, uva-passa, Mega e 10 dias já abrem deslogado.
- O sorteio da Mega da Virada de 2026 é em 1º/01/2027, às 11h, e não na noite do dia 31.
- O cutucador é o único que o Facebook marcou como 18+ (deslogado pede login; a Página segue "Recomendável" e sem problema). Não repostar esse arquivo lá; a história volta ao Facebook dentro do longo das 7 profissões.

## 02/01/2027: quantos cortes por longo (DECIDIDO pelo Lucas em 02/01, 12h43: "2 ok", opção A)
A §3.3 da REGRAS manda publicar 5 por longo; a tabela da §5.7, mais nova (24/12), só tem vaga para 3. Os cortes recortados do longo perdem gente no começo (pulo de 40% contra 31% dos próprios) e os de cena própria em pé, não (29%). São 11 cortes medidos. Detalhe em `aprendizado/LEIA.md`.
- **A) 3 por longo, todos com cena própria em pé (recomendação).** São os 3 shorts que a §4.16 já pede. As vagas que sobram recebem short próprio. Menos peças e mais render em cada uma.
- **B) 5 por longo**, com os recortados passando pela arrumação da abertura antes de sair.
Vale só para longo novo; nada agendado muda. O final com pedido de curtir e seguir fica igual: nenhum número aponta contra ele.
