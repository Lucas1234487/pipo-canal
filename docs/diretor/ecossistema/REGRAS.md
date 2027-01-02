# Regras do PipoPop (versão única, 22/12/2026)

Aprovada pelo Lucas em 22/12 (respostas 0 a 13 da revisão, `revisao_2212/relatorio.md` §3). Substitui: `regras_historico_1912.md` (R01 a R87), `docs/sistema/02_GUARDRAILS.md`, os "Pedidos do Lucas" de `PAUTAS.md` e as regras soltas em nucleo, juiz, specs e skills. O texto literal e o histórico ficam em `pedidos_lucas/` e no `regras_historico_1912.md`, que vira arquivo.

Como ler: cada linha é regra. [T] = o código confere (arquivo). [D] = o Diretor confere. (Pn) = resposta do Lucas à pergunta n da revisão de 22/12. Horas das falas em UTC, como no texto literal.

## 0. Ordem de valor
1. A palavra do Lucas mais recente, numa conversa.
2. Este arquivo.
3. `docs/sistema/longos/README.md` (como produzir longo e corte).
4. O resto é manual de execução. Onde contradisser 1 a 3, vale 1 a 3 e o doc é corrigido na mesma semana.

## 1. Nunca
1. Gastar dinheiro, conta paga ou assinatura. Tudo grátis, sem exceção (04:03). [D]
2. Fato falso ou exagerado como verdade. Hipótese é hipótese; ficção é declarada. [T fatos.md]
3. Material protegido: personagem, logo, música, trecho de filme, série ou jogo, escudo de clube, rosto ou nome de jogador em miniatura e estampa. [T licencas.py, checa_marca_clube]
4. Pessoa real exposta (pessoa privada, ou rosto e voz de alguém sem licença). Viral de pessoa pública: foto de notícia com crédito (fonte, autor e link) pode, e mostrar o rosto ou o vídeo dela, quando der, é melhor (P8). O portão avisa o risco de reivindicação de direitos.
5. "Made for kids". Público: 18 anos que quer aprender e o de ~35 que se sente com 25. [T buffer.py]
6. Senha, chave, e-mail, telefone ou documento no repo, no painel ou em mensagem. [T guard.py, a ampliar]
7. Commit, PR ou comentário com autoria que não seja "Lucas Costa Oliveira" + noreply do GitHub, ou com Co-Authored-By, "Claude" ou "Generated with Claude Code". [T gancho de commit, a criar]
8. Chrome do PC do trabalho, ou digitar senha em site.
9. Deixar aba aberta no Chrome do Lucas depois de usar: no máximo 1 ou 2 abas e cada uma fechada na hora em que parar de usar (22/12). [D]

## 2. O que o canal é
1. Canal PipoPop, em português nas 3 redes; o YouTube leva faixa de áudio EN em todo vídeo, longo e short (09:46, 12:57). [T checa_idioma_pt, faixa EN = FALHA]
2. Todo vídeo conta uma história (início, desenvolvimento, desfecho) e entrega pelo menos 1 conhecimento novo e verificável. [D]
3. Tom sério e realista, nunca impróprio; estética clean. O clima segue o tema. [D]
4. Temas livres: o filtro é "dá para contar como história com conteúdo relevante". Política, religião e futebol liberados (04:03). Não fomentar pauta de esquerda ou woke. A pauta é neutra; quando um tema político viralizar e entrar, o canal fala do ponto de vista da direita (P7). Terror liberado (P2).
5. Foco é o canal. Loja, camiseta e e-book são marketing e nunca escolhem a pauta (12:46). A pauta Aura de 24 e 25/12 é exceção única; daqui em diante o produto vem depois do vídeo (P13).

## 3. Grade
1. 4 longos por semana às 11:00, 8 a 10,5 min (480 a 630 s): quarta dark (`_LD`), sexta animação séria (`_LA`), sábado 3D simples e bonito (`_L3`), domingo curta cinematográfico (`_LF`). [T LONGOS, LIMITES_LONGO] Dentro da faixa a duração é livre (P9).
2. Shorts todo dia, sem exceção, no mínimo 2 por dia; meta 20 por semana. Acabaram os 3 shorts por dia gerados do nada. [T checa_grade, a ligar no portão]
3. Todo longo novo marca 6 cortes e publica os 3 melhores, todos com cena própria em pé na abertura (Lucas, 02/01/2027; eram 5). Cada corte é trecho real do longo. Datas pela tabela da §5.7. O 1º corte só depois do longo público. As outras vagas do dia são de short próprio. [T cortes.py]
4. Segunda, terça e quinta: 1 short extra próprio, em loop, sem cena final. [T contrato_roteiro]
5. Transição: até a base de cortes cobrir o piso, completa-se com short extra em loop. Sábado sem pipeline 3D pronta = 2D sério, até a data que o Diretor marcar no ESTADO. [D]

## 4. Longo
1. O longo é a peça principal; tudo deriva do documento-mãe `mae.md` (pauta, fatos, capítulos, cortes, arte, chamada, legenda). [D]
2. Gancho nos primeiros segundos e pago até o fim; título e miniatura nascem com o roteiro. [T gancho.py]
3. Cenas grandiosas, efeito no nível mais alto que der de graça: pelo menos 1 no começo e 1 no meio (`meta.cenas_grandiosas_s`). [T AVISO]
4. Quando o tema de um longo pedir naturalmente, ele pode ter um momento de quiz ABC ou de detetive que depois vire short ou reels. Só usar quando e se fizer sentido; nunca forçar, nunca cobrar. No detetive, a pista nunca é a aparência de uma pessoa e o narrador não induz ("você vai achar que é tal", 12/12). [D]
5. Dark: imagem e vídeo real de licença livre a maior parte do tempo (bancos liberados com URL, data e licença). [T licencas.py]
6. Fontes: 3 por ponto na pesquisa de pauta; 2 por fato central no `fatos.md` (P10). [T guardrails.py]
7. Referência de qualidade: o cinematográfico "Os 10 dias que nunca existiram" (23/12: "a progressão da história foi muito encantadora, foi a que mais me pegou"). O que se copia dele é a progressão (cada parte puxa a próxima e o fim responde o começo) e a imersão, não a aparência. [D]
8. Trilha e narração próprias em cada longo, no tom do tema (23/12). Proibido usar a mesma cama de música e a mesma leitura em todos: tema sério não leva música leve de fundo. A trilha tem viradas e silêncio; a narração varia ritmo, pausa e tom. [D] No longo da Mega ele preferiu a leitura uniforme do Antonio à versão com ritmo e tom variados por frase, e aprovou a trilha original.
9. A marca e a estampa no meio do longo só como corte surpresa, que destoe do que está em volta, 1 ou 2 vezes. Em vídeo que já troca de cena o tempo todo, repetir a marca vira mais um quadro e não desperta interesse (23/12). [D] Teste no longo da Mega (26/12): a Pipo 2D em corte seco no meio do 3D foi reprovada ("não gostei da pipa no meio"); saiu do vídeo e ficou só na cena final.
10. As imagens e cenas formam um conjunto que faz sentido com o tom, não uma coletânea solta (23/12). [D]
11. O encerramento do longo (2 últimas falas) pode pedir curtir, seguir e comentar (22 e 23/12). A cena é a mesma peça adaptada ao tom de cada vídeo, com animação caprichada. No Facebook, sem "curte". [T contrato_roteiro FECHO_LONGO] Cena padrão aprovada em 23/12: "O balão vazio" (Pipo muda, coração, letras que seguem, balão com 3 milhos), modular por tema: `cinema` no cinematográfico, `serio` em história e mito, `papel` nos mais simples, `3d` nos 3D.
12. Capa: a estética é uma só (impacto, cor viva, textura, recorte, contraste, marca pequena), a composição muda com o vídeo. "Uma palavra + rosto com X" foi a do 27/12 e não é padrão (23/12). [D]
13. Antes de renderizar um longo novo, o Lucas vê um piloto com trechos de partes diferentes, não só o começo (23/12). [D]
14. Todo longo, mesmo o de imagem real, tem animação nossa no INÍCIO e na parte MAIS IMPACTANTE, que são os trechos que viram short (23/12, 19h17: "não ela inteiro, mas o início e a parte mais impactando pra pipo estourar"). O resto pode seguir em outra técnica. Cada uma dessas cenas é renderizada também em 9:16. [D]
15. Render pesado vai no GitHub Actions (repo público, sem custo): 1 job por plano ou fatia, branch de render próprio, sem segredo no workflow. Modelo: branch render-l3. [D]
16. Ordem de criação (24/12): primeiro os 3 shorts do tema, cada um com gancho e história próprios, animados por nós; depois o longo é montado em volta deles e abre com o mais forte. O resto do longo é imagem real ou técnica barata. A narração se entende só ouvindo. [D]
17. Sábado 3D: os shorts são episódios de uma novelinha com personagens NOVOS (nunca a Pipo como protagonista), que funcionam sozinhos e avançam; entre eles, a parte de estudo com imagem real. [D]
18. A Pipo participa ao fundo das cenas animadas, com história paralela própria, interagindo com o que está na cena (24/12). Não é corte seco nem interrupção: ela está no mundo da cena. [D]
19. Estilo ESTAMPA EM MOVIMENTO aprovado (Lucas, 24/12 08:16: "ficou muito legal", "vai virar Reels"). Modelo: `testes/estilo_estampa/`. Pede BEM mais exagero e música marcada. Serve para short autoral em loop e para encaixar nos vídeos: o longo é a cutscene e essa cena é "o jogo". Caminhos: confronto de personagens e progressão do fraco ao forte (jornada do herói). O exagero vem de movimento, escala, eco e explosão, nunca de mais clarões (no máximo 3 por segundo). A Pipo fica visível o tempo todo. Assinatura do estilo: antes da virada a tela escurece, a música para e tudo volta de uma vez (24/12 08:46: "a pausa, o tema ter ficado escuro e depois voltado. Fantástico"). Referência atual: `raio_v2.mp4`. [D]
20. Série BATALHAS (24/12 08:52): sempre educativa, com a personalidade de cada personagem saindo da característica real dele. Elenco e regras em `docs/diretor/series/batalhas.md`. [D]
21. FORMATO É POSSIBILIDADE, não obrigação (Lucas, 24/12 18:21: "tudo que a gente decide são possibilidades, nem tudo deve girar só nesse ecossistema"). Batalha, estampa viva, clímax primeiro, série, cena final: usar quando servir ao tema. Todo mês deixar espaço para vídeo solto, de estilo e tema diferentes. Seguem fixos: fato conferido, licença, segurança (clarões), nada publicado sem ok dele. [D]
22. DIREÇÃO DE ARTE ANTES DE PRODUZIR (Lucas, 24/12 22:56: "perdeu o padrão de o produtor pensar no vídeo e no estilo"). Ordem obrigatória em todo vídeo, longo ou short: [D]
   a) entender o tema: que sensação ele pede, qual imagem só este tema tem;
   b) propor 3 direções visuais realmente diferentes entre si (técnica, paleta, câmera, tipo de personagem ou nenhum), cada uma com a referência de onde vem (escultura, cinema, gravura, cartaz, fotografia, brinquedo) e por que combina;
   c) escolher uma e fazer 1 quadro parado dela, no tamanho do celular. Só anima o que impressiona parado;
   d) mostrar o quadro ao Lucas antes do render. Foi assim que o Véu saiu, e foi sem isso que saíram os 3 shorts de 30/12 a 01/01, que ele não gostou e ficam só como teste.
   e) três perguntas antes de aprovar o quadro (Lucas, 24/12 22:58):
      - a ideia faz sentido para o tema? Briga só quando há mesmo duas forças opostas. Calendário etíope não é briga ("não faz nem sentido ser uma briga").
      - dá para reconhecer o lugar ou o assunto na hora? Tema de país pede bandeira, mapa, paisagem ou objeto real de lá.
      - quem vê sem som e sem contexto entende o que é aquilo? Linha da data solta no mar não se entende; no globo ou no mapa, sim. Símbolo abstrato (mancha, facho, aura) não substitui a coisa explicada.
   Proibido partir do último motor que funcionou. Reusar código pode; reusar a cara do vídeo anterior precisa de motivo escrito.
23. MINIATURA também passa pela regra 22 (mesma mensagem: "nada criativa, sempre caindo nesse padrão, já disse que não é o que queria"). A receita da palavra gigante com eco e X nos olhos é UMA opção, não o padrão. Levar 3 capas de conceitos diferentes, no máximo 1 nessa receita. [D]
24. SEM MENÇÃO A IA nos textos públicos (Lucas, 25/12 07:55: "não quero nada que indique que foi feito com IA, nem na descrição nem nos comentários, em nenhum dos vídeos, nunca"). Vale para título, descrição, legenda, hashtag e comentário, nas 5 redes. Crédito de imagem, música e fonte continua. Exceções: vídeo cujo assunto é IA pode falar do assunto; a marcação de conteúdo realista que a plataforma exige não é texto e segue a regra dela. Não negar para quem perguntar: não responder. [T mencao_ia]

## 5. Corte (short que sai do longo)
1. Não precisa de loop. Termina numa cena final de 3 s com leve variação pelo tema. [T]
2. Na cena final o narrador fala e a Pipo gesticula (P3); chamadas: seguir e o produto do momento (P4). No Facebook nunca "curte/curtir" falado. Gancho e corpo sem verbo de pedido. [T fala_fb]
3. Cita o produto sempre que houver produto ou amostra grátis ativa (P5). Sem produto, fica o seguir. [D]
4. Todo corte leva ao longo em 1 toque, e o convite aparece antes do "ver mais" (Lucas, 24/12 07:44). [T a criar, AVISO]
   - YouTube: campo "Vídeo relacionado" do short apontando para o longo. Link em descrição ou comentário de short não é clicável.
   - Instagram: "Vincular um reel" apontando para o longo publicado no próprio Instagram. Link em legenda ou comentário não é clicável; a 1ª linha da legenda chama para o botão.
   - Facebook: link do longo NO FACEBOOK na 1ª linha da legenda e no 1º comentário. Link para fora da Meta pode ter teto de 2 por mês por página, contando comentário; link do próprio Facebook não conta.
5. Cena final = `kit2d/cena_final_v2.py --estilo charmosa --troca` (22/12, aprovada): a Pipo chega andando, vira a cabeça suave, acena, estoura em pipoca e fecha em iris-out; o título da tela é do próprio vídeo (`cena_final.tela`), a legenda é a fala gravada e o cartão mostra o produto mais recente ligado ao tema. [T]
6. Short que SAI DE LONGO termina pedindo curtir e seguir (no Facebook, sem "curte"). O short AVULSO, sem longo junto, continua em loop e sem pedido (correção do Lucas, 24/12 07:39). [D]
7. Agenda dos cortes (Lucas, 24/12 07:44): 3 shorts por dia, nunca 2 cortes do mesmo longo no mesmo dia, e corte só depois do longo dele no ar. Longos A quarta, B sexta, C sábado, D domingo. [T cortes.datas_agenda]
   | dia | cortes | autorais |
   |---|---|---|
   | qua | A1, D3 | 1 |
   | qui | A2 | 2 |
   | sex | B1, A3 | 1 |
   | sáb | C1, B2 | 1 |
   | dom | D1, C2 | 1 |
   | seg | D2, B3 | 1 |
   | ter | C3 | 2 |

## 6. Pipo
1. Mascote, sempre; nunca narradora; mantém o desenho (04:10). Sem bordão nem frase pronta. [T contrato_roteiro]
2. Pequena, em segundo plano, como o Stan Lee: liga as peças, nunca protagonista. Pode ganhar a variação do estilo do tema. [D]
3. Histórias paralelas dela costuram os vídeos da semana (arco_pipo.md). No dark e no curta, só abertura e fecho. [D]
4. Assinatura sonora "tum, pim" (Q110_inv100_x1.5) no 1º segundo de todo short e quando ela aparece no fundo; no longo é opcional. [T compose.py, checa_som_pipo] O estouro do fim (pula + pisca + som "estouro") continua junto (P1). [T decupagem.py]
5. A Pipo "charmosa" de 12/12 foi aposentada (P11), mas a charmosa da CENA FINAL v2 (piscadinha, cílios, sorriso de canto, coraçãozinho, nada sensual) foi aprovada em 22/12 e é o padrão do fecho dos cortes (§11). [T cena_final_v2.py]
6. Marca d'água animada Eco (aprovada em 22/12) em todo short, corte e extra: só no comecinho, começando junto com o tum-pim; a espiguinha estoura no fim do som, a Pipo pipoca entra e a marca some em 2,3 s. Canto superior direito. Passo `python3 kit/marca_eco.py <pasta>`, depois da cena final e antes do guardrails. [T marca_eco.py, checa_marca_eco]

## 7. Pauta
1. O Diretor pesquisa e propõe; o Lucas só entra em dúvida séria de tema ou roteiro (R67, R73).
2. Ponto de partida = o que viralizou recentemente (fofoca, meme, notícia), como gancho para o conhecimento. Toda pauta registra viral, data da pesquisa e ponte. [T pauta.py, a criar]
3. Tema que a pessoa já pensa: prova de que as pessoas falam, buscam ou brigam por isso (18/12). [D]
4. Os vídeos da semana se respondem (real e mítico). [D]

## 8. Loja e produtos
1. Estampa sob demanda, sem estoque; dropshipping só depois da 1ª venda. [D]
2. Estilo das estampas: streetwear com um pouco de bootleg (15:02). A estampa sai de um frame do próprio vídeo (`meta.cena_estampa_s`). No mínimo 1 estampa por vídeo; mais se houver mais cenas boas (P6). [T cena_estampa_s]
3. A Pipo é detalhe minúsculo na camiseta; só uma linha própria é focada nela. [D]
4. E-book: amostra grátis por comentário (pasta pública do Drive), completo pago, também na Amazon. [D]

## 9. Publicação e voz
1. YouTube pela API do Órion local e Instagram pela API da Meta; Buffer de reserva; Chrome por último (P12). Nunca publicar 2 vezes a mesma rede; nunca deixar vídeo sem registro em `agendado.json`. [T]
2. Narração pelas vozes do edge, +8 de velocidade, roteiro escrito para a voz (grafia falada em `pronuncia.py`); Kokoro de reserva; misturar vozes entre vídeos pode. [T tts.py]
3. Comentários: responder sem pedir o sim do Lucas, na voz do canal, em português; político igual aos outros. [D]

## 10. Processo
1. Tudo o que o Lucas fala, no chat ou em chamada, entra aqui no mesmo dia, com o texto literal em `pedidos_lucas/`. O que não ficar claro é perguntado antes de virar código.
2. Antes de algo grande, todas as perguntas de uma vez, em lista. Durante a execução, o Diretor decide e segue.
3. Exemplos do Lucas são piso, não pauta.
4. Toda semana pelo menos 1 mudança registrada e o `guardrail.py` semanal diz se o canal melhorou.
5. Rotinas: o texto de toda rotina é cópia de `docs/diretor/prompts/` e cita este arquivo como fonte. Mudou a regra, muda a rotina no mesmo dia.

## 11. Animação e camadas (22/12)
1. A animação da cena final v2 é o PADRÃO de animação dos vídeos ("muito fluida, muito bonita"). A receita está em `docs/sistema/animacao_receita.md`; todo motor novo e toda cena nova seguem ela. [D]
2. Física: o desenho respeita o mundo real. Tudo apoiado (chão ou sombra de contato), tamanhos pela régua, nada atravessando nada. Sobreposição natural pode (mesa na frente das pernas, personagem na frente da casa); o que reprova é a feia: objetos um dentro do outro e camada trocada. Exemplos reprovados pelo Lucas: a pilha de frutinhas doces (uma fruta dentro da outra) e o cachecol com neve (neve e cachecol se atravessando). No isométrico, quem está mais perto da câmera fica na frente. [T kit/camadas.py]
3. Camada = ordem de desenho, número inteiro, MAIOR fica na frente; o mesmo sentido na decupagem, no produtor e no QA. "X na frente de Y" = onde os dois se cruzam, aparece X. [T]
4. O produtor grava `WORK/camadas_produtor.json` (ordem de desenho e apoio de cada trecho). O QA, sem abrir esse arquivo, grava `WORK/qa_camadas.json` com o que viu em 1 quadro de cada trecho. `python3 kit/camadas.py WORK` compara: divergência é REPROVA, mesmo que o QA ache que o vídeo pode estar certo. O QA não deixa passar leve. [T kit/camadas.py]


25. LONGO NÃO VAI PARA O INSTAGRAM (Lucas, 25/12): lá não dá visualização nem engajamento. Longo sai no YouTube e no Facebook; no Instagram vão só os verticais. Legenda de corte no Instagram não aponta para "reel vinculado" do longo.

## 12. Calendário de testes de janeiro de 2027 (Lucas, 01/01/2027: "gosto de todas as ideias", "aprovo o calendario")
Literal e motivos em `pedidos_lucas/2027-01-01_calendario_janeiro.md`. Vale de 12/01 a ~08/02/2027 (lote aprovado pelo Lucas em 02/01/2027 às 00:46, "Pode ser": calendário +8 dias; `pedidos_lucas/2027-01-02_lote_calendario.md`); de 04 a 11/01 é a semana 0, com os agendados como estão (sem vaga de teste; só D1 nos vídeos sem teste e Kwai). Depois de ~08/02, só com nova palavra dele.
1. O calendário `docs/diretor/CALENDARIO_2027-01.md` manda nos shorts autorais: vaga T1 e T2 todo dia de 12/01 em diante (T3 de 30/01 a 05/02). Longos e cortes seguem a §3. [D]
2. O limite de 12/12 ("só 2 experimentos por vez") fica suspenso para os testes do calendário; vale a regra do próprio calendário: nunca dois testes que medem a mesma coisa no mesmo período, braços equilibrados, critério escrito antes (EXPERIMENTOS.md). Fora do calendário, nenhum experimento novo até ~08/02. [D]
3. Série de personagem fixo (Dona Celma, Brito, Jurema): bíblia em `docs/diretor/series/personagens_fixos.md`, cartão `personagem-fixo`. Short próprio, sem cena final; o fecho é a ponta do personagem e emenda no 1º quadro. Legenda termina com "Personagens fictícios. O fato é real." [D]
4. Dias de teste sem vídeo, bloco ou texto em inglês; a faixa de áudio EN do YouTube continua (§2.1). [D]
5. Na publicação, registrar série, formato, capa, semeado e tradução no videos.jsonl. [D]
6. Calendário por bancada (Lucas, 02/01/2027: "Pode aplicar o negócio do calendário"; `CALENDARIO_BANCADAS_2027-01.md`, `pedidos_lucas/2027-01-02_calendario_bancadas.md`): de 12/01 a 08/02 cada rede roda o seu teste, com A contra B só dentro da mesma rede. As vagas T1 e T2 não vão ao TikTok (lá roda o TK1 de formato e depois o TK2 de horário) e, de 15/01, não vão ao Facebook (lá repete o vencedor). Exceção ao §13.2: os 6 pilotos da fábrica saem de 15 a 20/01 no YouTube às 09:00 e no Instagram só como Trial Reel, e o 2º episódio dos 3 melhores de 23 a 25/01. [D]

## 13. Fábrica de personagens (Lucas, 02/01/2027: "acho legal implementarmos uma versão otmizada da fábrica no fluxo da pipo, sim")
Literal em `pedidos_lucas/2027-01-02_fabrica_personagens.md`. É um plano ainda não testado com personagem de verdade; detalhe em `docs/diretor/fabrica/FABRICA.md`.
1. Personagem novo passa por: gerar (`python3 kit/fabrica.py prompt`), cortar (`python3 kit/fabrica.py cortar fichas.json`), registrar em `docs/diretor/fabrica/personagens.json` e quadro parado aprovado pelo Lucas antes do render (§4.22). [T kit/fabrica.py, D]
2. Piloto de personagem novo só depois de ~08/02, ou antes com palavra do Lucas (§12.2). Palavra dada em 02/01: pilotos de 15 a 20/01 e 2º episódio de 23 a 25/01 (§12.6). O calendário e a regra da aposta 1 não mudam. [D]
3. O `meta.json` de cada episódio leva `personagem` e `episodio`, e o `kit/dados.py video` grava no videos.jsonl. [T]
4. Juiz em sombra: depois de coletar as métricas (rodada semanal e antes do julgamento de 26/01), rodar `python3 kit/fabrica.py sombra`. Só anota em `dados/personagens_sombra.jsonl`: não dobra, não mata e não decide nada. [D]
5. Produção religada só no PC novo (Lucas, 02/01: "Pode religar sim, no PC novo"; `pedidos_lucas/2027-01-02_religar_producao.md`). Texto: `docs/diretor/prompts/producao_pc.md`. As rotinas de produção e pauta da nuvem seguem desligadas. [D]

## 15. Aprender com os vídeos (Lucas, 02/01/2027: "ele aprender o que é melhor, sabe? Ele só fazer coisa baseada nisso")
Literal em `pedidos_lucas/2027-01-02_aprender_com_os_videos.md`; como funciona em `docs/diretor/aprendizado/LEIA.md`.
1. O que o Lucas diz de um vídeo é registrado na hora, com as palavras dele; os números entram todo dia; as lições se refazem sozinhas em `aprendizado/LICOES.md`. [T kit/aprender.py]
2. A produção lê `LICOES.md` e passa as aberturas por `kit/aprender.py escolher` antes de escrever. A nota ordena, não reprova: no teste com os vídeos já publicados ela não acertou o bastante. [T, D]
3. Um resultado isolado nunca vira regra. Lição pede 8 vídeos, 95% de chance e confirmação em vídeo publicado depois; a que deixa de se confirmar cai, com data. [T]
4. Corte de longo passa pela mesma seleção antes de ser produzido (`kit/aprender.py cortes`): cena própria em pé na abertura e 1ª fala que já diz o que acontece. O que não passar ganha abertura nova. [T]
5. Quantos cortes por longo: 3, com cena própria (Lucas, 02/01/2027, "2 ok"; §3.3). Vale para longo novo. Não muda o calendário de 12/01 a 08/02 nem o que já está agendado. Longo com menos de 3 bons: arruma a abertura do próximo candidato; se nem assim, sai com menos e a vaga vira short próprio. [T, D]
