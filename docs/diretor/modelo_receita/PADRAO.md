# Padrão de abertura "encrenca" (v1.2, 25/12/2026, confirmado em vídeos novos)

**Em uma linha:** nos 5 primeiros segundos alguém está prestes a se dar mal, e uma frase parada no alto conta a situação como se fosse com você. O fato curioso vem depois, como explicação.

É ponto de partida, não obrigação. Serve para short novo e para corte de longo. Checagem: `python3 kit/padrao.py fila/<pasta>`.

## Os 8 itens
Um ponto para cada. Acerto em separar quem segura de quem solta: 76% nas duas bases (a lista antiga, de 13 itens, fazia 74% na de estudo e 71% nos vídeos do PC). Prova: escolhendo os itens só na base de estudo, 75,7% no PC; escolhendo em metade de tudo, 75,8% na outra metade.

| Item | Como fazer | O que soma sozinho, em pontos (base e PC) |
|---|---|---|
| 1. Mãos, algo prestes a acontecer | mão, vara, copo ou porta no meio do caminho; o desfecho só depois dos 5 s | +31 e +25 |
| 2. Som forte que depois baixa | já tocando alto no quadro 0, sem crescer; primeira pancada depois de 0,5 s; daí em diante mais baixo | +28 e +28 |
| 3. Frase de situação ou fala de alguém | ver "A frase" | +25 e +14 |
| 4. Conflito entre dois personagens | quem ameaça e quem vai levar, os dois no quadro 0 | +20 e +25 |
| 5. Cara irônica | cena comum com comentário debochado, ou personagem sério ouvindo um absurdo | +17 e +17 |
| 6. Cara de meme com legenda | frase em cima, cena embaixo, tudo num quadro só | +14 e +19 |
| 7. Movimento que para e anda | gesto, pausa, gesto. Melhor ainda: parado e, entre 1,5 e 3 s, um arranque com pancada junto | +15 e +15 |
| 8. Frase na tela e fala logo | alguém já fala no 1º meio segundo | +15 e +9 |

"Pontos" = quanto sobe a diferença entre os que seguram e os que soltam, já descontando os outros sete.

| Itens juntos | Segura / solta, base de estudo | Segura / solta, vídeos do PC |
|---|---|---|
| 0 | 7% / 67% | 6% / 66% |
| 1 | 18% / 47% | 16% / 46% |
| 2 | 33% / 31% | 31% / 34% |
| 3 | 44% / 25% | 46% / 21% |
| 4 | 53% / 20% | 48% / 21% |
| 5 | 58% / 15% | 56% / 10% |
| 6 ou mais | 65% / 11% | 65% / 20% |

Ajudam de carona: trocar de cena pelo menos uma vez em 5 s (ficar na mesma cena tira 9 pontos), nada de cenário vazio, duas coisas que não andam juntas, família na frase.

## A frase: o tipo pesa mais que o tamanho
**Correção de 25/12, noite.** A regra antiga dizia "6 a 13 palavras". O leitor de texto colava palavras ("Whenyousubmit" contava como uma), e a contagem saía errada: a mediana era 5 e virou 8. Refeita a conta, o tamanho quase não importa. Frase longa que não é situação, não fala com você e não é fala de alguém tira 10 pontos.

Efeito contra as outras frases, com o mesmo visual e o mesmo som, nas duas bases juntas (vídeos na base de estudo e no PC):

| Tipo de frase | Efeito | Vídeos |
|---|---|---|
| **"POV: você..."** | +42 | 50 e 33 |
| **Situação com virada** ("Quando..., até que...", "..., mas...") | +37 | 30 e 16 |
| **Fala de alguém entre aspas** (Vendedor: "leva esse mesmo"), com o personagem reagindo calado | +29 | 86 e 59 |
| "Todo mundo", "toda vez que", "ninguém" | +24 | 42 e 45 |
| Alguém tentando e não conseguindo | +21 | 53 e 35 |
| Situação em geral ("quando", "se", "eu tentando") | +19 | 298 e 167 |
| "Depois de...", "antes de..." | +19 | 37 e 26 |
| Desafio, adivinhe | +13 | 42 e 31 |
| Família (mãe, pai, irmão, filho) | +13 | 90 e 58 |
| Dizer "você" sem ser situação | −2 | 211 e 134 |
| Número na frase | −4 | 281 e 192 |
| Amor, saudade, beleza | −11 | 78 e 43 |

- **No alto.** No alto 62%/12%; no meio 44%/23%; embaixo 40%/28%. Nos vídeos novos: 52%/16%, 44%/22% e 28%/26%.
- **Letra de 3% a 7% da altura** (58 a 134 px em 1920).
- **Frase e fala juntas:** situação na tela com alguém já falando no 1º meio segundo: +54 e +56 de saldo. Outra frase qualquer com a fala chegando depois: +8 e +8, e é onde estão 38% dos nossos.
- Não abrir com número, data nem palavra solta.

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

Nos vídeos da base mais parecidos com os nossos, o que mais ajuda é a frase de situação (+48), a pausa com som baixo e imagem parada no meio (+32) e falar com você (+31). O que mais tira é a cara de mistério e medo (−19). A cara fofa tira pontos na base, mas nos nossos ela não atrapalha.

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
Achadas na base de estudo, nas duas metades dela, e conferidas no PC. Das 1.170 combinações que passaram na base, 86% continuaram bem acima da média no PC. Comparação: um vídeo qualquer segura 35% e solta 32%.

| Receita | O que tem | Base: segura / solta | PC: segura / solta | Vídeos |
|---|---|---|---|---|
| **Bronca** | cara de reclamação + frase com alguém já falando + para e anda | 72 / 11 | 69 / 19 | 116 e 70 |
| **Foto falante** (a mais barata) | imagem parada com som alto no 1º segundo + fala logo + cara de meme forte | 72 / 7 | 70 / 12 | 74 e 40 |
| **Susto** | cara de meme forte + som forte que baixa + arranque depois de 1,5 s | 84 / 7 | 74 / 11 | 43 e 19 |
| **Briga com pausa** | conflito + som e imagem alternados + arranque depois de 1,5 s | 82 / 7 | 64 / 9 | 56 e 22 |
| **Quando...** | "quando", "POV" ou "se" + cara de meme + para e anda | 64 / 9 | 79 / 0 | 86 e 24 |
| **Sala de aula** | escola + frase com alguém já falando + pausa de som baixo e imagem parada | 70 / 12 | 71 / 7 | 66 e 42 |
| **Disseram isso** | fala de alguém entre aspas + cara de meme forte | 73 / 4 | 62 / 15 | 55 e 40 |
| **É com você** | frase que fala com você + cara de meme + som forte que baixa | 67 / 11 | 64 / 9 | 132 e 47 |
| **Dia a dia** | frase que fala com você + problema comum + gente em cena | 64 / 2 | 55 / 5 | 86 e 20 |
| **Briga** | conflito + som alto no 1º segundo + para e anda | 67 / 14 | 67 / 19 | 207 e 100 |

"Som e imagem alternados" = quando a imagem mexe, o som baixa; quando a imagem para, o som sobe.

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
