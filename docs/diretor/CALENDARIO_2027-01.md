# Calendário de testes de janeiro/2027 (PipoPop)

> **02/01/2027, 00:10, calendário por bancada aprovado pelo Lucas ("Pode aplicar o negócio do calendário"):** de 12/01 em diante cada rede roda o seu teste. YouTube: personagens, duração e os 6 pilotos da fábrica (15 a 20/01 às 09:00, 2º episódio dos 3 melhores de 23 a 25/01). Instagram: abertura e capa (pilotos só como Trial Reel). TikTok: TK1 formato até 10 s x 25 s (12 a 25/01, julga 27/01), depois TK2 horário. Facebook: repete os vencedores a partir de 15/01. As vagas T1 e T2 deixam o TikTok e, de 15/01, o Facebook. Detalhe e regra de confirmação entre redes em `CALENDARIO_BANCADAS_2027-01.md`. A tabela abaixo continua valendo para o que vai no YouTube e no Instagram.

> **02/01/2027, lote aprovado pelo Lucas às 00:46 ("Pode ser"; `pedidos_lucas/2027-01-02_lote_calendario.md`):** o calendário começa em **12/01**, não em 04/01. Tudo anda +8 dias: aposta 1 de 12 a 23/01 (decisão 26/01), aposta 2 de 12 a 21/01 (julga 23/01), F1 e F2 a partir de 26/01, F3, F4, P1 e P2 até ~08/02, D5 a partir de 02/02. De 04 a 11/01 é a **semana 0**: os 49 vídeos já agendados saem como estão, e o D1 e o Kwai começam neles. Motivo: de 04 a 11/01 todas as vagas T já estavam ocupadas nas 4 redes e o teste PADRAO (A/B de 06 a 11/01) mede a mesma coisa que a aposta 2. Trocas nas redes para liberar as vagas de 12/01 em diante: `recados/2027-01-12_lote_calendario.md`.

Base (na pasta de pesquisa do Diretor, fora do repo): 20_sintese.md (apostas 1 a 4), 40_mais_possibilidades.md (D1 a D5, F1 a F4, P1, P2, PL1), 31_interativos.md, 32_outros_nichos.md, REGRAS.md §3 e ESTRATEGIA_REDES.md. Aprovado pelo Lucas em 01/01/2027 ("aprovo o calendario"; literal em `pedidos_lucas/2027-01-01_calendario_janeiro.md`). Avals diários em `aval/`: semana 0 de 04 a 11/01, testes de 12 a 25/01; bíblia dos personagens em `series/personagens_fixos.md`; testes registrados em `EXPERIMENTOS.md`.

## 0. Regras do calendário

- Longos (qua a dom 11:00) e os cortes de cada longo (3 nos longos novos desde 02/01, REGRAS §3.3) seguem como estão. Os testes ocupam as vagas de short autoral (a vaga extra de seg/ter/qui vira vaga de teste todo dia) e, onde a tabela diz, uma 2ª vaga de teste.
- Vaga T1 (aposta 1, depois vencedor): YouTube 18:00, Instagram 21:30, TikTok 21:35, Facebook 15:07.
- Vaga T2 (aposta 2, depois F1/F2/F4/P1): YouTube 12:00, Instagram 19:30, TikTok 12:10, Facebook 12:07.
- Teste de duração 25 x 55 s (de 08 a 21/01, `testes/2027-01_duracao_25x55.md`): de 12 a 21/01 o YouTube sai às 15:00, para a T1 ficar com as 18:00; Instagram e Facebook às 18:03 (escolha do Lucas em 02/01).
- Vaga T3 (só 30/01 a 05/02, F3 e P1-4): YouTube 17:00, TikTok 18:05, Instagram fica de fora (já há 2 reels de teste à noite).
- Instagram: nunca 2 reels a menos de 1 h. Cortes do dia no IG ficam de manhã/tarde (até 17:30), longe de 19:30 e 21:30.
- Nunca dois testes que medem a mesma coisa no mesmo período: aposta 2 (pulo 3 s) e F4 (pulo 3 s) não se cruzam; P2 (envios) não entra nos pares da aposta 2 nem nos F1/F2 (que usam envios como critério); ele corre só nos episódios do vencedor da aposta 1, que já está decidido e não é julgado por envio.
- Nenhum bloco em inglês em dia de teste (20 §5.5). Registrar série, formato, capa, semeado e tradução no videos.jsonl na hora de publicar.
- Coluna D1: semeado no WhatsApp ou não, alternando dia a dia nas duas vagas, para equilibrar os braços.

## 1. Tabela dia a dia (semana 0 de 04 a 11/01; testes de 12/01 a 08/02)

**Semana 0 (04 a 11/01):** sem vaga de teste. Saem os agendados como estão (cortes, reprises, acervo do TikTok, os 5 A/B do teste PADRAO e 8 vídeos sem teste: 5 CulpaDoCérebro, 2 BATALHAS e o Sol esmagado). D1 (4 semeados e 4 não, contando o S7 porta de 03/01) e Kwai (2 por dia) rodam nos vídeos sem teste; Trial Reels piloto em 07 e 09/01 (fora da conta da aposta 3). Lista por dia nos avals de 04 a 11/01.

**Da vaga T2 de 12 a 21/01:** o raptor da reserva (`reserva/2026-12-06_C_raptor`) entra como braço de um par da aposta 2 (capa A "ESQUECE O RAPTOR DO FILME" ou B "O raptor era do tamanho de um peru", pelo sorteio do par), depois de tum-pim, marca Eco, Gemini e guardrails e sem #jurassicpark. Economiza 1 dos 10 shorts da T2.

| Dia | Vaga T1 | Vaga T2 (e T3) | D1 WhatsApp |
|---|---|---|---|
| 12/01 ter | Aposta 1 personagem A ep 1 | Aposta 2 par 1 capa A | semeado |
| 13/01 qua | Aposta 1 personagem B ep 1 | Aposta 2 par 1 capa B | não semeado |
| 14/01 qui | Aposta 1 personagem C ep 1 | Aposta 2 par 2 capa A | semeado |
| 15/01 sex | Aposta 1 personagem A ep 2 | Aposta 2 par 2 capa B | não semeado |
| 16/01 sáb | Aposta 1 personagem B ep 2 | Aposta 2 par 3 capa A | semeado |
| 17/01 dom | Aposta 1 personagem C ep 2 | Aposta 2 par 3 capa B | não semeado |
| 18/01 seg | Aposta 1 personagem A ep 3 | Aposta 2 par 4 capa A | semeado |
| 19/01 ter | Aposta 1 personagem B ep 3 | Aposta 2 par 4 capa B | não semeado |
| 20/01 qua | Aposta 1 personagem C ep 3 | Aposta 2 par 5 capa A | semeado |
| 21/01 qui | Aposta 1 personagem A ep 4 | Aposta 2 par 5 capa B | não semeado |
| 22/01 sex | Aposta 1 personagem B ep 4 | Aposta 2 par 6 capa A | semeado |
| 23/01 sáb | Aposta 1 personagem C ep 4 | short normal (sem teste de capa) | não semeado |
| 24/01 dom | Aposta 1 folga: reserva para dobrar (aposta 4) ou short normal | short normal (sem teste de capa) | semeado |
| 25/01 seg | Aposta 1 folga: reserva para dobrar (aposta 4) ou short normal | short normal (sem teste de capa) | não semeado |
| 26/01 ter | Dia de julgar apostas 1, 3 e D4: short normal | F1 habitat ep 1 | semeado |
| 27/01 qua | Vencedor da aposta 1 (ou aposta 2 pura), com P2 frase | F2 narração ep 1 | não semeado |
| 28/01 qui | Vencedor, P2 sem frase | F1 ep 2 | semeado |
| 29/01 sex | Vencedor, P2 com frase | F2 ep 2 | não semeado |
| 30/01 sáb | Vencedor, P2 sem | F1 ep 3 · T3: F3 pista ep 1 | semeado |
| 31/01 dom | Vencedor, P2 com | F2 ep 3 · T3: F3 ep 2 | não semeado |
| 01/02 seg | Vencedor, P2 sem | F1 ep 4 · T3: F3 ep 3 | semeado |
| 02/02 ter | Vencedor, P2 com | F2 ep 4 · T3: F3 ep 4 | não semeado |
| 03/02 qua | Vencedor, P2 sem | F4 simulador ep 1 · T3: F3 ep 5 | semeado |
| 04/02 qui | Vencedor, P2 com | F4 ep 2 · T3: F3 ep 6 | não semeado |
| 05/02 sex | Vencedor, P2 sem | F4 ep 3 · T3: P1 resposta ep 1 | semeado |
| 06/02 sáb | Vencedor, P2 com | F4 ep 4 | não semeado |
| 07/02 dom | Vencedor, P2 sem | P1 ep 2 | semeado |
| 08/02 seg | Vencedor, P2 com | P1 ep 3 | não semeado |

Notas da tabela:
- Aposta 1: 12 episódios de 12 a 23/01 (A, B, C em rodízio, 4 cada). 24 e 25/01 ficam de reserva para a aposta 4 (dobrar) ou short normal.
- Aposta 2: 5 pares A/B de 12 a 21/01; a rede de estreia alterna por par (par ímpar estreia no IG, par par no YT). 22/01 (par 6 capa A, fora da conta) e 23 a 25/01 sem teste de capa na T2.
- Aposta 3 (Trial Reels): as 2 ou 3 aberturas de cada episódio da aposta 1 sobem como teste no IG; o Lucas promove a melhor em 24 h.
- Se a aposta 1 não tiver vencedor em 26/01, a T1 de 27/01 a 08/02 vira short com capa vencedora da aposta 2 (ou formato atual), e o P2 segue nela do mesmo jeito.
- P2: 10 shorts (27/01 a 05/02 ou 27/01 a 08/02, 5 com e 5 sem), critério só sobre envios/mil.

## 2. O que roda em paralelo (mede outra coisa)

- D1 WhatsApp: começa em 04/01 na semana 0, nos 8 vídeos sem teste (4 semeados e 4 não, lista nos avals), só com o link do YouTube (o pulo 3 s do IG é a métrica da aposta 2 e do PADRAO). De 12/01 em diante, alternado dia a dia (coluna da tabela), link nos primeiros 10 min. Mede efeito do 1º sinal; equilibrado entre braços. Os A/B do PADRAO, cortes, reprises e acervo do TikTok não são semeados. Postar o link é do Lucas; sem canal, o teste começa no dia em que ele existir e o julgamento anda junto.
- D3 Facebook nativo: os mesmos verticais pelo Metricool em 12:07/15:07; anotar temas com pico. Kwai: mesmo arquivo, sem marca d'água, 2 por dia à mão (~10 min) de 04 a 17/01 (28 vídeos): de 04 a 11/01 os da semana 0 (dos A/B do PADRAO, só a versão do YouTube), de 12 a 17/01 os das vagas T. Depende da conta que o Lucas cria.
- D4 tradução Meta para espanhol: só IG, metade dos reels de teste de 12 a 25/01 (o mesmo sorteio, andando com os avals), sorteada antes e equilibrada entre A e B da aposta 2 e entre personagens.
- D5 SEO: começa 02/02 em 10 vídeos (termo no título, 1ª frase falada, texto de tela) nos cortes e nos shorts normais, x 10 normais. Leitura em março.
- D2 collab: janeiro só contatos e produção (6 criadores BR de 10 mil a 200 mil no IG). Nada publicado antes de 26/01; publicações em fevereiro.
- Trial Reels: piloto em 07 e 09/01 (S7 vestir e S7 óculos, 2 aberturas cada, Trial Reel às 15:00, fora da conta da aposta 3); depois junto da aposta 3 e em qualquer short novo com 2 aberturas.
- Aposta 4 (dobrar o que pega): regra fixa todo dia: vídeo acima de 3x a mediana da rede no 1º dia ganha continuação ou variação em até 24 h, na vaga de reserva ou no lugar de um short normal (nunca no lugar de um braço de teste em andamento).
- PL1 animação sob encomenda: página de oferta até 10/01, envio a 20 contatos da prospecção de sites a partir de 11/01 (envio é do Lucas). Não anda com o lote de 02/01.
- Teste PADRAO (A/B de 06 a 11/01, `modelo_receita/PADRAO.md`): fecha em 11/01, antes da aposta 2. A inversão dos 4 temas de dezembro (repostagem de janeiro) só depois de 23/01, quando a aposta 2 já tiver sido julgada, para os dois não medirem o pulo 3 s ao mesmo tempo.

## 3. Métrica, critério (escrito antes) e data de julgar

| Teste | Métrica | Critério | Julgar |
|---|---|---|---|
| Aposta 1 personagens | alcance IG, envios/mil, comentários/mil, pulo 3 s; views 1º dia YT | personagem vence se 2 de 4 eps passam de 3.000 de alcance IG ou 3.000 views YT no 1º dia, ou envios > 1/mil. Nenhum vence: volta à aposta 2 pura | 1º dia de cada ep; decisão 26/01 |
| Aposta 2 capa A/B | pulo 3 s IG, "escolheram assistir" YT | A vence se pulo ≤ 27% (hoje 31%) em 4 de 5 pares | 23/01 |
| Aposta 3 Trial Reels | vencedora do teste x desempenho publicado | vira rotina se a vencedora do teste vence na publicação em 3 de 4 casos | 26/01 |
| Aposta 4 dobrar | views 1º dia | > 3x a mediana da rede no 1º dia → continuação em até 24 h | diário |
| D1 WhatsApp | views/alcance 1ª hora e 1º dia, envios/mil | semeado com mediana do 1º dia ≥ 1,5x e ganho continua depois da 1ª hora (16 vídeos) | 17/01 (8 da semana 0 + 8 das vagas T de 12 a 15/01; o resto confirma) |
| D2 collab | seguidores em 48 h, alcance | média ≥ 300 seguidores ou 1 post > 20 mil; média < 100, parar | 7 dias após a 6ª (fim de fev) |
| D3 Kwai / Facebook | mediana views Kwai; temas de pico FB | Kwai continua se mediana > ~300 ou 1 vídeo > 10 mil | 18/01 (28 vídeos de 04 a 17/01) |
| D4 tradução | alcance, % público fora do BR | ≥ 1,3x alcance ou ≥ 20% de fora sem queda no BR | 26/01 |
| D5 SEO | views em 30 dias, % de busca | ≥ 1,5x e ≥ 15% de busca | 30 dias após o último (março) |
| F1 habitat | views YT / alcance IG 1º dia, envios/mil, comentários marcando amigo | vence se 2 de 4 passam de 3.000 no 1º dia ou envios > 1/mil | 02/02 |
| F2 narração | igual F1 + retenção até o fim e pulo 3 s | igual F1 | 03/02 (ep 4 sai 02/02: ler o 1º dia em 03/02) |
| F3 pista em loop | % visualizado YT (> 100% = replay), comentários/mil | 2 de 6 acima de 3x a mediana ou comentários/mil ≥ 3x a mediana dos últimos 30 dias | 05/02 (ep 6 é 04/02) |
| F4 simulador | critério comum + pulo 3 s e salvos | 2 de 4 passam de 3.000 no 1º dia ou envios > 1/mil | 07/02 (ep 4 sai 06/02) |
| P1 resposta | alcance, seguidores, comentários no vídeo seguinte, salvos/mil | 2 de 4 ≥ 2x a mediana de comentários | 09/02 (ep 4 cai em 05/02 na T3; ep 3 sai 08/02) |
| P2 "manda pra quem" | envios/mil | com frase ≥ +25% de envios/mil sobre sem frase | 09/02 (1º dia do último, que sai 08/02) |
| PL1 oferta | pedidos e vendas | 1 venda ou 3 pedidos de orçamento em 30 dias | 10/02 |

## 4. O que não coube e ordem

Com o lote de 02/01 (calendário +8 dias), passa para fevereiro: F1 ep 4 (01/02) e F2 ep 4 (02/02), com decisões em 02/02 (F1) e 03/02 (F2); F3 eps 3 a 6 (01 a 04/02, julga 05/02); F4 inteiro (03 a 06/02, julga 07/02); P1 (05, 07 e 08/02, julga 09/02); P2 até 08/02 (julga 09/02); D5 começa 02/02 (leitura em março). Já eram de fevereiro: publicação das collabs D2 (julgar fim de fev) e PL1 (10/02). F4 e P1 são julgados 1 dia depois do último episódio (o último precisa do 1º dia). Se faltar capacidade de produção, a ordem de corte é: P1, depois F4, depois F2; a aposta 1, a aposta 2, D1, F1 e F3 ficam.

## 5. O que depende do Lucas

| # | Item | Data limite |
|---|---|---|
| 1 | ~~Aprovar este calendário no main~~ FEITO em 01/01/2027 | 03/01 |
| 2 | ~~Criar o canal de WhatsApp PipoPop~~ canal existe (link em `recados/2027-01-12_lote_calendario.md`); mandar o convite (mensagem dele) e postar o link do YouTube dos vídeos semeados nos primeiros 10 min | convite 03/01; links a partir de 04/01 |
| 3 | Criar a conta no Kwai (o Kwai começa em 04/01 com a semana 0) | 03/01 |
| 4 | Manifestar interesse na monetização do Facebook | 08/01 |
| 5 | Ligar a tradução automática da Meta, se o app pedir | 12/01 |
| 6 | Promover o Trial Reel vencedor no celular, 24 h depois de cada episódio (piloto: 08 e 10/01) | diário, 13 a 24/01 |
| 7 | Definir o preço da oferta PL1 e a conta de recebimento | 09/01 |
| 8 | Enviar as mensagens da oferta PL1 aos 20 contatos | 11/01 |
| 9 | Enviar os convites de collab D2 (rascunho nosso) | 12/01 |
| 10 | Aceitar os convites de coautoria das collabs | ao chegar, fev |
| 11 | Pegar o consentimento de quem tiver comentário ou relato na tela (P1) | 03/02 |
| 12 | Ver o quadro parado de cada personagem antes do 1º render (Dona Celma, Brito, Jurema) | 11, 12 e 13/01 |

Texto sugerido da descrição do canal de WhatsApp:

> Aqui eu solto primeiro os vídeos novos do PipoPop: histórias curtas animadas, curiosidade estranha e umas coisas do dia a dia que ninguém explica. Chega um aviso quando sai vídeo, sem spam.

Texto sugerido do primeiro convite (Lucas, para amigos, família e alunos):

> Oi! Criei um canal no WhatsApp pro PipoPop, aquele meu projeto de vídeos animados. Sempre que sair vídeo novo eu mando o link lá primeiro. Se puder entrar e dar uma olhada logo que chegar, ajuda demais o vídeo a andar. É só um aviso por vídeo, prometo não encher. Segue o link: [link do canal]
