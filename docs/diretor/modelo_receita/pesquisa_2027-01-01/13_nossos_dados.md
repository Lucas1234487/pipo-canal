# 13. O que os nossos próprios vídeos dizem (01/01/2027)

Só leitura. Scripts e base em `/home/user/pesquisa/nossos/` (`rotulos.py`, `analise.py`, `extra.py`, `saida.txt`, `base.json`, `ig_reels_metricool_2027-01-01.json`).

## Base
- **YouTube**: 80 shorts de 21/11 a 26/12 (`dados/yt_dias_2026-12-28.json`, soma dos dias: views, curtidas, envios, inscritos; % visto de `yt_curvas_2026-12-26.json`). Longos e reposts fora; cortes de longo marcados à parte. Total: 85.830 views, 10 envios, 86 inscritos.
- **Instagram**: 85 reels de 26/11 a 28/12, puxados do Metricool hoje (alcance, views, envios, salvos, comentários, pulo nos 3 s). Total: 53.277 de alcance, **20 envios, 35 salvos**, 114 comentários.
- Facebook ficou fora (só alcance, sem salvos).
- Rótulos feitos à mão pelo título, tema e campo `emocao` dos vídeos (`rotulos.py`). São subjetivos; dá para revisar e rodar de novo.
- Controle de data: cada vídeo comparado com a mediana dos 14 vizinhos da mesma rede (7 antes, 7 depois) e teste de permutação embaralhando só dentro da mesma semana. Também Mann-Whitney nos números crus. Taxas (por mil) somam eventos do grupo e testam por permutação dentro da semana.
- **Aviso de múltiplos testes**: foram ~90 comparações. Com p < 0,05, umas 4 ou 5 dariam "significativo" por puro acaso. Tratar p entre 0,01 e 0,05 como pista, não prova.

## Dois fatos que mandam em tudo
1. **YouTube é chapado**: a mediana é ~1.100 views e quase todo short cai entre 1.000 e 1.300. As quedas fortes não vêm do conteúdo, vêm de blocos de tempo: no período em inglês (07 a 17/12) os shorts de 50 a 70 s tiveram 7 a 729 views, e na semana da Lua (23 a 25/12) vários ficaram abaixo de 300. Qualquer diferença de conteúdo em views no YouTube some dentro desse ruído.
2. **Instagram é bimodal**: 36 reels abaixo de 300 de alcance, 13 entre 300 e 800, 36 acima de 800. Ou o Instagram empurra para fora dos seguidores, ou não. O que mais anda junto é o pulo nos 3 s (Spearman -0,55, p < 0,001), mas ele também é resposta, não causa. A hora de postar não separa (33% a 50% chegam a 800 em todas as faixas). O mesmo vídeo não rende parecido nas duas redes (correlação dos resíduos 0,07, p 0,53): sorte/distribuição pesa mais que o vídeo.

## 1. Série x avulso
| Rede | n série x avulso | Resultado principal | p |
|---|---|---|---|
| YT views | 12 x 68 | mediana 1.036 x 1.110; 0,99x dos vizinhos | 0,85 |
| YT inscritos/mil | 12 x 68 | **1,77 x 0,87** (22 inscritos em 12 vídeos x 64 em 68) | 0,02 |
| YT % visto | | 67% x 65% | |
| IG alcance | 13 x 72 | 0,44x dos vizinhos; chegam a 800: 46% x 42% | 0,13 / 1,00 |
| IG salvos/mil | | 1,16 x 0,56 | 0,09 |
| IG envios/mil | | 0 x 0,45 | 0,19 |
Por série (n 3 a 4 cada, pequeno demais para conclusão):
- "Olhos pra frente" (Parte 1, 2, 3): YouTube 2,44 inscritos/mil (8 inscritos, p 0,05); no Instagram os 3 passaram de 1.100 de alcance (100% x 42%, p 0,04). É a série mais promissora, mas são 3 vídeos de fim de novembro e todos passam de 59 s, então duração e série estão misturadas.
- Spot the clue (4): views iguais; Instagram com alcance 0,26x dos vizinhos (p 0,02) e comentários 8,8/mil (p < 0,01), mas 15 dos 18 comentários vêm de um só vídeo ("Já sabe quem foi?", 1.547 de alcance) e a parte 1 pedia "comenta TORTA".
- Arco da Pipo (3): nada diferente (0,71 inscrito/mil; alcance 0,32x, p 0,11).
- Mito ou verdade (1 vídeo), Midas (1), A Pipo responde (1, só 3 dias e 10 de alcance): n = 1, não dá para testar.
**Leitura**: série não aumentou alcance. Há sinal de mais inscrito por mil views no YouTube, puxado pela série dos olhos. Base pública (ESTOURO.md) também não achou efeito de "parte 2" em views.

## 2. Gente conhecida x temas distantes
Grupos: perto (família, amigo, vó, tio, colega, carteiro) 18-20 vídeos; você (cotidiano sem outra pessoa) 25; distante (mito, história, ciência, bicho, gente estranha) 37-40.
- YT views: perto+você x distante, 1.131 x 1.034 (MW p 0,02), mas **some quando tiro o período em inglês e a semana da Lua** (1.150 x 1.178, p 0,97; vs vizinhos p 0,70). Era confundidor: os vídeos distantes se concentraram nos blocos ruins.
- YT curtidas/mil: perto 10,7 x distante 16,2 (p < 0,01). Tema distante ganha mais curtida, não mais view.
- YT % visto: perto 71% x distante 54% (distantes são mais longos).
- IG: perto x distante, chegam a 800: 35% x 52% (p 0,24); salvos/mil perto+você 0,40 x distante 0,88 (p 0,03); pulo 3 s 32,5% x 29,9% (p 0,04).
**Leitura**: nos nossos dados, gente conhecida **não** rendeu mais. No Instagram o distante até segura um pouco melhor e é mais salvo. Isso contradiz o 1,6x de "amigo/família" da base pública; uma diferença: lá é personagem/gente na tela, aqui é só o assunto do título, e a nossa narração é de terceira pessoa, sem personagem humano fixo.

## 3. Emoção dominante
n: assombro/medo/mistério 28 (YT) e 31 (IG); humor 24 e 25; explicação neutra 21 e 22; ternura/tristeza 7 e 7.
- YT views: nenhuma diferença (assombro x humor 0,94x dos vizinhos, p 0,30; x explicação p 0,66). Inscritos/mil: assombro 1,18 x humor 0,71 (p 0,12).
- IG salvos: assombro **24 salvos em 23 mil de alcance (1,04/mil)** x humor 6 (0,44/mil, p 0,04), explicação 5 (0,41/mil, p 0,03), ternura 0 (p 0,02).
- IG envios: assombro 15 em 31 vídeos (0,65/mil) x humor 3 (0,22/mil) x explicação 1 (0,08/mil); p 0,34 a 0,61 porque os números absolutos são minúsculos.
- IG chegam a 800: assombro 55% x humor 32% (p 0,11); pulo 3 s 29,7% x 32,3% (p 0,07).
**Leitura**: a direção bate com Berger & Milkman (assombro > neutro; ternura/tristeza no fim), principalmente em salvos e envios no Instagram. Mas são 35 salvos e 20 envios no total: um vídeo a mais ou a menos muda tudo. É o sinal mais coerente desta rodada, não é prova.

## 4. Título com pergunta em aberto x título que já responde
Grupos: A = pergunta ou provocação sem resposta (25 YT, 28 IG); R = pergunta já respondida no próprio título, tipo "Gato não faz barulho? Culpa dos vikings" (11 e 12); F = afirmação (44 e 45). Só título; a 1ª fala não estava estruturada nos dados.
- YT views: A x R, 0,89x dos vizinhos (p 0,07), medianas 1.089 x 1.132. Inscritos/mil: A 1,47 x R 0,48 (p 0,03), mas 39 inscritos em 25 vídeos; ao tirar séries e vídeos de 45 s ou mais, cai para 1,08 x 0,76 (p 0,32). A vantagem vinha das séries longas, que têm título em aberto.
- IG: A x R, alcance mediano 948 x 458 (p 0,69); chegam a 800 54% x 42% (p 0,71); salvos 14 x 1 (0,68 x 0,13/mil, p 0,02); pulo 3 s 29,4% x 32,7% (p 0,13).
**Leitura**: nada firme. Leve tendência a título em aberto segurar melhor no Instagram. Na base pública a pergunta no título deu -4,7% em views (LEIA.md), e na SnapUGC a manchete de pergunta segura mais (QUEM_FICA.md). Os nossos dados não desempatam.

## 5. Duração
Acima de 60 s: 10 vídeos por rede (n pequeno). Como quase não temos nada entre 36 e 45 s, também comparei 45 s ou mais (22) com menos de 45 s (58).
- YT views: >60 s, mediana 827 x 1.110, 0,71x dos vizinhos (p < 0,01). Mas o efeito vem do período em inglês (≥45 s: 199 x 1.050, p < 0,01). No período em português: 1.080 x 1.168, 0,93x (p 0,16).
- YT inscritos/mil: >60 s 1,80 x 0,93 (p 0,02); ≥45 s 1,54 x 0,86 (p 0,01); só português 1,76 x 1,03 (p 0,04). **Mas inscritos por vídeo não sobem** (≥45 s 0,73 x <45 s 1,0, p 0,41), porque o longo tem menos views. Só avulsos: 1,01 x 0,85/mil (p 0,56).
- YT curtidas/mil: >60 s 20,1 x 13,1 (p < 0,01). % visto 44% x 68% (esperado).
- IG: >60 s, alcance mediano 176 x 512 (p 0,14); ≥45 s pulo 3 s 28,2% x 32,0% (p 0,01), salvos 0,97 x 0,54/mil (p 0,12).
**Leitura**: mais de 60 s traz mais inscrito e curtida por mil views, como na base pública (ESTOURO.md), mas no nosso tamanho a perda de views come o ganho: inscrito por vídeo empata. O pulo menor no Instagram para vídeos de 45 s ou mais é real no teste, mas são os H (histórias), e a história também conta.

## 6. Vídeos fora da curva
Não houve estouro. O maior foi 2,6x a mediana do canal; o "estouro" da base pública é 10x.
- YouTube (views vs vizinhos): "Gato não faz barulho? Culpa dos vikings" 2.891 (2,4x), "Oxigênio sumindo por 5 segundos" 2.198 (2,0x), "O caderno dela ainda é radioativo" 1.958 (1,8x), "O tio que cata a fruta do panetone tem razão?" 1.756 (1,7x), "Don't squeeze cranberries" 1.708 (1,7x). "Dormiu na igreja?" aparece 7,4x, mas só porque os vizinhos da semana da Lua caíram a quase zero; em número absoluto (1.295) é normal. O que os 3 primeiros têm em comum: 20 a 23 s, fato estranho ou "e se" de ciência/história, assombro, nenhuma pessoa próxima, 0 ou 1 inscrito cada. Tudo dentro do início de dezembro.
- Instagram (alcance, quem passou de 1.000 fora do normal da semana): "O ossinho da sorte é de dinossauro", "E se o pombo tivesse olho na frente? Parte 1", "Dinossauro com olho na frente? Parte 2", "Liberdade ou laço?" (Cuba, 1.402 de alcance e 2 envios; tema político, contra a regra do canal), "Três enfeites parecem vermelho, verde e azul" (ilusão de cor, 1.357). Teto: 1.547 ("Já sabe quem foi?"). Padrão: assombro em 5 de 6, pulo 3 s de 23% a 31%.
- Piores (YouTube): em inglês, 55 a 70 s, postados à noite (7 a 23 views) e a semana da Lua (4 a 175 views). Isso parece freio de distribuição (idioma, duplicação, horário), não tema.

## O que sobra de útil
1. Nenhuma das 6 hipóteses mexe em views no YouTube de forma que dê para ver; o canal está num teto de ~1.100 por short, e o que derruba é bloco de tempo (idioma, semana), não conteúdo.
2. Sinais coerentes, mas fracos: assombro/mistério gera mais salvo e envio no Instagram; vídeo mais longo e série dão mais inscrito por mil views no YouTube; tema de família/gente conhecida não ajudou.
3. Números absolutos são pequenos demais (20 envios, 35 salvos, 86 inscritos). Para testar de verdade, precisa de teste planejado: o mesmo roteiro em duas versões (ex.: assombro x humor, título aberto x respondido), postado alternando dias, por umas 3 semanas, julgando pulo 3 s e chance de passar de 800 no Instagram.
4. Dica de medição: guardar a coleta do Metricool com data no repo (hoje não há base de Instagram salva com salvos e envios por reel) e marcar série, emoção e tipo de título no `videos.jsonl` na hora de publicar, em vez de rotular depois.
