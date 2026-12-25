# Padrão de abertura "encrenca" (v1.1, 25/12/2026, confirmado em vídeos novos)

**Em uma linha:** nos 5 primeiros segundos alguém está prestes a se dar mal, e uma frase parada no alto conta a situação como se fosse com você. O fato curioso vem depois, como explicação.

É ponto de partida, não obrigação. Serve para short novo e para corte de longo. Checagem: `python3 kit/padrao.py fila/<pasta>`.

## Os itens
"Chance" = quantas vezes mais o vídeo segura quando tem o item, já descontando os outros. Primeiro número: base de estudo (2.528 vídeos). Segundo: 1.829 vídeos novos, lidos no PC, com tudo já decidido antes.

| Item | Como fazer | Chance | Base que segura | Nós hoje |
|---|---|---|---|---|
| 1. Som forte que depois baixa | batida ou pancada no instante 0; de 1 s em diante, mais baixo | 2,5x e 2,7x | 67% | 95% |
| 2. Cara de meme com legenda | frase em cima, cena embaixo, tudo num quadro só | 1,6x e 2,4x | 48% | **0%** |
| 3. Conflito entre dois personagens | quem ameaça e quem vai levar, os dois no quadro 0 | 1,6x e 2,1x | 47% | 39% |
| 4. Movimento que para e anda | gesto brusco, pausa, gesto | 1,7x e 1,7x | 51% | 98% |
| 5. Algo prestes a acontecer no centro | mão, vara, copo ou porta no meio do caminho; o desfecho só depois dos 5 s | 2,2x e 1,6x | 32% | **7%** |
| 6. Frase de 6 palavras ou mais | ver abaixo | 1,5x e 1,5x | 38% | **2%** |

**Opcionais** (ajudam só de carona nos outros; nos vídeos novos o efeito próprio sumiu): nada de cenário vazio (1,6x e 1,05x), duas coisas que não andam juntas (1,5x e 1,1x), frase que fala com você (1,7x e 0,9x), família na frase (1,2x e 1,0x). Ainda assim, abrir com cenário e sem frase é o pior começo nas duas bases (17% segura, 54% e 55% solta).

Quanto mais itens, melhor. Só nos vídeos de prova, que não entraram na busca (13 itens contados):

| Itens juntos | Segura / solta, base de estudo | Segura / solta, vídeos novos do PC |
|---|---|---|
| 0 ou 1 | 12% / 59% | 13% / 56% |
| 2 ou 3 | 21% / 38% | 29% / 34% |
| 4 ou 5 | 45% / 23% | 41% / 28% |
| 6 ou 7 | 53% / 20% | 48% / 20% |
| 8 ou mais | 65% / 14% | 62% / 14% |

Os nossos publicados têm 4 (mediana). Os 11 agendados de 26 a 31/12 têm de 1 a 4.

## A frase, que é o que mais falta
- **6 a 13 palavras, em 2 ou 3 linhas.** 7 a 9 palavras: segura 47%, solta 20%. Com 1 a 4: 36% e 31%.
- **No alto.** No alto 62%/12%; no meio 44%/23%; embaixo 40%/28%. Nos vídeos novos: 52%/16%, 44%/22% e 28%/26%.
- **Letra de 3% a 7% da altura** (58 a 134 px em 1920). Menor ou maior que isso, 38%. Nos vídeos novos, de novo a melhor faixa.
- Parada por 3 s, para dar tempo de ler. Aqui a base deu empate: parada 48%/20%, trocando antes 57%/27%.
- Começa com "Quando", "Se", "POV: você", ou fala de "sua vó", "seu chefe". Frase assim com 6 a 9 palavras: 58%/12%.
- Não abrir com número, data nem palavra solta.

## Relações novas (25/12, noite)
Achadas na base de estudo e confirmadas nos vídeos novos do PC. Número = quantos pontos a mais de "segura" do que de "solta" (base | PC).

| Relação | Base | PC |
|---|---|---|
| **Pausa dramática:** começa alto, quase some entre 1,5 e 3,5 s e volta alto | +39 | +32 |
| Começa alto e continua alto, sem pausa | +18 | +19 |
| Meio segundo mudo no começo | −28 | −27 |
| Frase longa em vídeo de som fraco (ganho de pôr a frase) | +41 | +34 |
| Frase longa em vídeo de cenário vazio (ganho) | +34 | +37 |
| Frase longa em vídeo que já tem conflito (ganho) | +25 | +20 |

- **O 1º segundo do som decide.** Só ele já acerta 70% de quem segura; cada um dos outros segundos, de 56% a 59%.
- **Briga pesa mais que qualquer outra relação entre personagens** (0,65 nas duas bases; no nosso Instagram, +0,35 com as views). Quem briga importa menos, mas "professor e aluno discutindo" é a melhor combinação (0,68 e 0,68; no nosso Instagram, +0,32).
- **Temas que seguram:** castigo injusto (0,69 e 0,70), truque revelado (0,67 e 0,65), ser julgado pelos outros (0,64 e 0,65), perder uma aposta (0,65 e 0,63), tradição estranha (0,62 e 0,61), recusar algo (0,62 e 0,62).
- **Carinho solta:** mãe e filho abraçados, casal junto, alguém observando de longe (0,35 a 0,38).
- **Batida:** pouca ou muita segura; meio-termo solta. Som reto, sem acento nenhum, solta (−15 e −16).
- **Vídeo mudo sem frase é o pior** (−29 e −28). A frase resgata (+5 e +1).
- O formato da curva de movimento e de luz não diz nada; só importa ter arranque e parada.
- 0,50 = não diz nada; acima, segura; abaixo, solta. 369 situações e 121 grupos visuais testados; os dois mapas batem entre as bases em 0,94 e 0,79.

## Seis receitas, para não repetir sempre a mesma
Achadas numa metade da base; os números são da outra parte, que não entrou na busca. Última coluna: os vídeos novos do PC.

| Receita | Segura | Solta | Vídeos | No PC (segura / solta, vídeos) |
|---|---|---|---|---|
| **Briga:** conflito + som forte que baixa + para e anda | 67% | 15% | 213 | 61% / 19%, 166 |
| **É com você:** frase que fala com você + sem cenário vazio + som forte que baixa | 66% | 11% | 73 | 59% / 12%, 34 |
| **Escola:** cena de escola + frase longa + som forte que baixa + coisas que não andam juntas | 63% | 11% | 38 | 60% / 10%, 20 |
| **Vai dar certo?:** emoção no rosto + algo prestes a acontecer + frase longa | 62% | 17% | 29 | 47% / 27%, 15: não confirmou |
| **Quando...:** frase com "quando", "POV" ou "se" + para e anda | 61% | 7% | 67 | 74% / 3%, 31 |
| **Meme:** cara de meme + frase que fala com você | 61% | 14% | 125 | 55% / 11%, 66 |

Frase de situação + conflito + som forte: 67%/10% (147). Sem frase e com cenário: 17%/54% (621).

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
4. Todo vídeo novo leva no `meta.json`: `"padrao": {"frase": "...", "versao": "A", "itens": ["som","meme","conflito","para_anda","prestes","frase"], "opcionais": ["sem_cenario","mistura"]}`.
