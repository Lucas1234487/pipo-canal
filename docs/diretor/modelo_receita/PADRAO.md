# Padrão de abertura "encrenca" (v1.3, 25/12/2026, prova final em 6.320 vídeos novos)

**26/12, confirmação:** a base inteira chegou (30.372 vídeos). Em 22.223 que nunca entraram em escolha nenhuma, os 8 itens acertam 75,5%: 0 item segura 10% e solta 63%; 3 itens, 42% e 24%; 5 itens, 59% e 14%; 6 ou mais, 66% e 12%. As dez receitas ficaram entre 59% e 68%. O modelo completo foi de 85,9% (10 mil vídeos) para 87,0% (30 mil): mais vídeo já quase não ajuda, a coleta pode parar.

**Só a abertura não faz estourar.** Ela leva até a parede. O que passa dela está em `ESTOURO.md`.

**Em uma linha:** nos 5 primeiros segundos alguém está prestes a se dar mal, e uma frase parada no alto conta a situação como se fosse com você. O fato curioso vem depois, como explicação.

É ponto de partida, não obrigação. Serve para short novo e para corte de longo. Checagem: `python3 kit/padrao.py fila/<pasta>`.

## Prova final
Tudo o que está aqui foi escolhido antes de chegarem 6.320 vídeos novos lidos no PC. Os números abaixo são só deles, salvo quando diz outra coisa. "Pontos" = quanto sobe a diferença entre os que seguram e os que soltam.

## Os 8 itens
Um ponto para cada. Acerto em separar quem segura de quem solta: 74,5% (a lista antiga, de 13 itens: 71,8%).

| Item | Como fazer | Soma, descontando os outros |
|---|---|---|
| 1. Mãos, algo prestes a acontecer | mão, vara, copo ou porta no meio do caminho; o desfecho só depois dos 5 s | +24 |
| 2. Som forte que depois baixa | já tocando alto no quadro 0, sem crescer; primeira pancada depois de 0,5 s; daí em diante mais baixo | +24 |
| 3. Frase de situação ou fala de alguém | ver "A frase" | +20 |
| 4. Conflito entre dois personagens | quem ameaça e quem vai levar, os dois no quadro 0 | +19 |
| 5. Cara irônica | cena comum com comentário debochado, ou personagem sério ouvindo um absurdo | +18 |
| 6. Frase na tela e fala logo | alguém já fala no 1º meio segundo | +15 |
| 7. Cara de meme com legenda | frase em cima, cena embaixo, tudo num quadro só | +14 |
| 8. Movimento que para e anda | gesto, pausa, gesto; ou parado e, entre 1,5 e 3 s, um arranque | +14 |

| Itens juntos | Segura | Solta | Vídeos |
|---|---|---|---|
| 0 | 11% | 61% | 725 |
| 1 | 18% | 48% | 1.358 |
| 2 | 31% | 31% | 1.429 |
| 3 | 41% | 24% | 1.192 |
| 4 | 47% | 20% | 859 |
| 5 | 59% | 16% | 494 |
| 6 ou mais | 64% | 12% | 263 |

O que mais tira: meio segundo mudo no começo (−18), ficar 5 s na mesma cena (−15), ninguém falando (−9). Nos vídeos parecidos com os nossos, clima de mistério tira 13.

**Não se confirmou:** pausa com som baixo e imagem parada no meio (−1, erro de 2).

## A frase: o tipo pesa mais que o tamanho
| Abertura | Segura | Solta | Vídeos |
|---|---|---|---|
| Sem frase | 22% | 47% | 2.014 |
| Outra frase | 35% | 30% | 3.403 |
| Situação, fala de alguém ou tentativa | **53%** | **17%** | 903 |

Vale até para começo ruim: em cenário vazio, a situação leva de 17% / 53% para 46% / 20%.

Efeito de cada tipo contra as outras frases, com o mesmo visual e o mesmo som:

| Tipo de frase | Efeito (erro) | Vídeos |
|---|---|---|
| "Eu quando...", "eu tentando..." | +29 (4) | 69 |
| Situação com família | +23 (4) | 59 |
| **Fala de alguém entre aspas**, com o personagem reagindo calado | +22 (4) | 175 |
| **"Todo mundo", "toda vez que", "ninguém"** | +22 (4) | 126 |
| Situação com virada ("até que", "mas") | +20 (4) | 61 |
| **"Quando..."** | +19 (4) | 302 |
| Pergunta | +18 (5) | 304 |
| Escola e trabalho | +18 (5) | 111 |
| Dinheiro | +17 (4) | 99 |
| "Se você..." | +17 (5) | 119 |
| Família | +16 (5) | 237 |
| Desafio, adivinhe | +16 (5) | 98 |
| Tentando e não conseguindo | +12 (4) | 103 |
| "POV: você..." | +9 (4) | 98 |
| Dizer "você" sem ser situação | +1 (5) | 469 |
| Número na frase | −6 (4) | 571 |
| 16 a 22 palavras | −12 (4) | 374 |

- "POV" parecia o melhor de todos (+42 na primeira amostra) e encolheu para +9. Com poucos vídeos e efeito ainda maior: "aquele momento em que" e "Nome: fala" (+40 a +47, de 20 a 31 vídeos).
- **Não existe palavra mágica.** 346 palavras e pedaços de frase testados: o que funciona numa parte dos vídeos não se repete na outra (0,09; 1 = igual). O que se repetiu foi começar com "você", as aspas e os dois-pontos de fala.
- O tamanho quase não importa até 15 palavras.
- **No alto da tela, letra de 3% a 7% da altura** (58 a 134 px em 1920). Não abrir com número, data nem palavra solta.

## O som, meio segundo por meio segundo
O que ajuda, já descontando a imagem e a frase (as duas bases concordam em 0,94):
1. **0 a 0,5 s:** já alto. Nada de silêncio nem de som crescendo.
2. **0,5 a 2 s:** é onde a primeira pancada ajuda. Pancada antes disso atrapalha.
3. **De 1 s até 5 s:** mais baixo que o começo.
4. O movimento não tem hora certa; só o arranque depois de uma parada (+21 e +29 entre 1,5 e 2 s; em 1 s é cedo demais, −14 e −4).

## A fala
Transcrevemos os primeiros 6 s dos 4.910 vídeos (metade tem fala de verdade). Números em pontos, base e PC.
- **Alguém falando desde 0,2 s:** +16 e +15. Ninguém falando: −11 e −11.
- **Ritmo:** com 4,5 sílabas por segundo ou mais, +11 (erro de 5) já descontando imagem, som e frase. No nosso Instagram vai na mesma direção (0,23 com não pular, 76 vídeos); no YouTube, não. Os nossos têm mediana de 4,7; os 4 shorts do teste, de 2,3 a 3,7.
- **Buraco na fala maior que 1,5 s** apaga o ganho (+2 e +8, contra +17 e +19 sem buraco). Isso puxa contra a "pausa dramática" do som, medida em menos vídeos. Na dúvida: pausa de até 0,8 s, com algo acontecendo na tela.
- **Começar com ordem** ("olha", "para", "espera", "vem"): −17 (erro de 7). Começar com espanto: +21 (erro de 7).
- Não muda nada: a voz ler a frase da tela ou dizer outra coisa (+3, erro de 6), "você", "eu", número, passado.

## Depois da abertura: do 4º ao 10º segundo (nossa curva do YouTube)
De cada 100 que estão no 5º segundo, 67 chegam ao 10º. Indícios de 62 vídeos nossos (`CURVA_2026-12-26.md`):
- Virada falada ("mas", "só que") entre 4 e 5 s, com algo mexendo junto.
- Número falado derruba: escrever na tela, depois da virada.
- Título e primeira fala não entregam a resposta.

## Onde estão os nossos
14 tipos de abertura achados pelo computador; as duas bases dão quase a mesma ordem (0,95).

| Tipo | Saldo (base e PC) | Nossos |
|---|---|---|
| Som alto com imagem parada, frase que fala com você, cara de meme, conflito | +48 e +46 | 2% |
| Parado e depois arranca, meme, emoção no rosto, problema do dia a dia | +33 e +38 | 2% |
| Som alto e imagem parada, divertido, sem os outros | +3 e +17 | **40%** |
| Fundo liso, poucos elementos, imagem antiga | +2 e −6 | **20%** |
| Fofo, contando história, sem frase | −31 e −23 | 10% |
| Cenário sem ninguém, clima de mistério | −61 e −70 | 6% |

Nos vídeos da base mais parecidos com os nossos, o que mais ajuda é frase com alguém já falando (+40), arranque depois de uma parada (+39) e situação (+28). O que mais tira: meio segundo mudo (−21), ninguém falando (−16) e ficar na mesma cena (−14).

## Relações novas (25/12, noite)
Achadas na base de estudo e confirmadas nos vídeos novos do PC. Número = quantos pontos a mais de "segura" do que de "solta" (base | PC).

| Relação | Base | PC |
|---|---|---|
| **Pausa dramática:** começa alto, quase some entre 1,5 e 3,5 s e volta alto | +39 | +32 |
| Começa alto e continua alto, sem pausa | +18 | +19 |
| Meio segundo mudo no começo | −28 | −27 |

**A frase de situação salva até começo ruim.** Ganho sobre o mesmo tipo de vídeo sem frase, em pontos (base | PC):

| Tipo de vídeo | Outra frase | Situação, fala de alguém ou tentativa |
|---|---|---|
| Som fraco no começo | +33 e +35 | **+68 e +70** |
| Cenário vazio | +31 e +43 | **+71 e +80** |
| Com conflito | +24 e +17 | +45 e +30 |
| Cara de animação (só na base) | +48 | **+92** (51 vídeos) |

Na animação, que é o nosso caso: sem frase, 16% segura e 61% solta; com outra frase, 33% e 34%; com situação, fala ou tentativa, **59% e 12%**.

- **O 1º segundo do som decide.** Só ele já acerta 70% de quem segura; cada um dos outros segundos, de 56% a 59%.
- **Briga pesa mais que qualquer outra relação entre personagens** (0,65 nas duas bases; no nosso Instagram, +0,35 com as views). Quem briga importa menos, mas "professor e aluno discutindo" é a melhor combinação (0,68 e 0,68; no nosso Instagram, +0,32).
- **Temas que seguram:** castigo injusto (0,69 e 0,70), truque revelado (0,67 e 0,65), ser julgado pelos outros (0,64 e 0,65), perder uma aposta (0,65 e 0,63), tradição estranha (0,62 e 0,61), recusar algo (0,62 e 0,62).
- **Carinho solta:** mãe e filho abraçados, casal junto, alguém observando de longe (0,35 a 0,38).
- **Batida:** pouca ou muita segura; meio-termo solta. Som reto, sem acento nenhum, solta (−15 e −16).
- **Vídeo mudo sem frase é o pior** (−29 e −28). A frase resgata (+5 e +1).
- O formato da curva de movimento e de luz não diz nada; só importa ter arranque e parada.
- 0,50 = não diz nada; acima, segura; abaixo, solta. 369 situações e 121 grupos visuais testados; os dois mapas batem entre as bases em 0,94 e 0,79.

## Dez receitas, para não repetir sempre a mesma
Nos 6.320 novos. Comparação: um vídeo qualquer segura 34% e solta 34%.

| Receita | O que tem | Segura / solta | Vídeos |
|---|---|---|---|
| **Briga com pausa** | conflito + som e imagem alternados + arranque depois de 1,5 s | 68 / 14 | 73 |
| **Susto** | cara de meme forte + som forte que baixa + arranque depois de 1,5 s | 66 / 11 | 71 |
| **Briga** | conflito + som alto no 1º segundo + para e anda | 66 / 17 | 338 |
| **É com você** | frase que fala com você + cara de meme + som forte que baixa | 63 / 15 | 137 |
| **Foto falante** (a mais barata) | imagem parada com som alto no 1º segundo + fala logo + cara de meme forte | 58 / 19 | 139 |
| **Bronca** | cara de reclamação + frase com alguém já falando + para e anda | 58 / 20 | 207 |
| **Disseram isso** | fala de alguém entre aspas + cara de meme forte | 56 / 16 | 103 |
| Dia a dia | frase que fala com você + problema comum + gente em cena | 52 / 24 | 75 |
| Quando... | "quando", "POV" ou "se" + cara de meme + para e anda | 49 / 19 | 85 |
| Sala de aula | escola + frase com alguém já falando + pausa | 48 / 18 | 130 |

As três últimas encolheram na prova final. "Som e imagem alternados" = quando a imagem mexe, o som baixa; quando ela para, o som sobe.

**Pior começo:** cenário e sem frase, 17% segura e 54% solta. Mapa antigo, livro aberto, retrato de rei, castelo, pirâmide e planeta girando estão entre os piores quadros de abertura testados (0,37 a 0,43; 0,50 = tanto faz).

## Como virar conhecimento em encrenca
| Como está | Como ficaria |
|---|---|
| Seu corpo x vírus | Quando alguém espirra do seu lado no ônibus |
| Gelo x Vulcão | Quando um vulcão cancela a sua viagem de avião |
| Ele levantou um touro | Quando seu amigo da academia aparece com um boi |
| O ano que teve 445 dias | Quando mudam o calendário e seu ano não acaba |

## O que sustenta
- Base pública: 119 de 258 tipos de cena se repetem em três partes separadas; por acaso seriam uns 5. Nos vídeos novos do PC, os 119 foram na mesma direção, e os dois mapas batem em 0,94 (1 = iguais).
- Vídeos quase gêmeos (mesmo assunto e visual, resultado oposto; 137 pares): quando só um dos dois tem frase, quem segura é o que tem (85% e 64% das vezes, em duas metades).
- Nosso YouTube: a leitura de 02/12 (23 shorts, `kit/gancho.py`) já dizia o mesmo: segura quem fala da sua vó, da sua filha, do seu ouvido; solta quem abre com número, data ou infográfico.
- Nosso Instagram (76 vídeos): o mapa de cenas da base acompanha as nossas views, já descontando época e duração (chance de ser sorte: 2% com a base toda, 0,2% só com a parte de animação). O terço com mais conflito: 28% pulam e 1.282 views; o resto: 32% e de 306 a 549.

## O que ainda não está provado
- A base é do Snapchat, quase toda de gente de verdade, e mostra associação, não causa.
- No nosso YouTube o mapa de cenas não aparece; só a frase.
- Descontando época, duração e o vídeo ser de história, o efeito do conflito nos nossos fica fraco (0,19).
- Família na frase: 55% contra 32%, mas em poucos vídeos, e some quando se descontam os outros itens. O mesmo nos vídeos novos.
- Brilho e cor medidos não importam. O que perde é o cartão-postal parado.

## Teste
1. Quatro temas novos, dois por versão em cada rede (`CICLO_2026-12-28.md`). Versão A: frase do padrão. Versão B: título curto de sempre. O resto é igual.
2. Num tema a A vai no Instagram e a B no YouTube; no seguinte, o contrário. Na repostagem de janeiro, inverte.
3. **Deu certo** se a A tiver até 25% de pulo no Instagram (hoje 31%) e 60% ou mais ficando no YouTube (hoje 53%). Aí os antigos ganham a frase. Se ficar igual a hoje, volta tudo como estava. São só 2 vídeos A por rede nesta semana: serve de primeiro sinal, e a decisão final sai depois da inversão de janeiro.
4. Todo vídeo novo leva no `meta.json`: `"padrao": {"frase": "...", "versao": "A", "itens": ["prestes","som","frase","conflito","ironia","meme","para_anda","fala_logo"], "opcionais": ["sem_cenario","mistura","troca_cena"]}`.
