# Nota de qualidade (26/12/2026)

Pedido do Lucas (20h58): "queria algo matemática por trás, não só ideias, mas de preferência métricas e medir qualidade".

**O que é.** 100 é a média do canal. 120 quer dizer: rende 20% mais inscrito por view que um vídeo médio nosso. É o "gol esperado" do canal: em vez de contar só o inscrito, que é raro, junta tudo o que o vídeo mostrou.

## A fórmula
nota = 100 × **curtida**^0,42 × **segura**^0,30 × **tamanho**^0,21 × **envio**^0,13 × **comentário**^0,04 × **inscrito**^0,66

Cada peça é o número do vídeo dividido pela média do canal. "Segura" é o tempo assistido contra o que se espera para aquela duração. Com pouca view, a peça é puxada para a média: (eventos + K × média) / (views + K).

## Quanto de cada número é sinal e quanto é sorte
Com as taxas do nosso canal (13,4 curtidas, 1,06 inscrito, 0,92 comentário e 0,12 envio por mil views):

| Número | Views até metade ser sinal (K) | Em um short de 1.100 views, é sinal |
|---|---|---|
| Curtida | 330 | **77%** |
| Comentário | 1.670 | 40% |
| Inscrito | 2.420 | 31% |
| Salvar | 2.510 | 31% |
| Envio | 13.180 | 8% |

## O laboratório
377 mil vídeos do Kuaishou, de 28 mil canais, com 163 mil views cada um (mediana). Com tanta view, a taxa verdadeira de inscrito é conhecida. Sorteei só 1.100 views de cada um, com as nossas taxas, e vi qual conta aponta o melhor entre dois vídeos vizinhos do mesmo canal. Pesos em uma parte dos canais, prova em outra.

| Conta, com 1.100 views | Acerto (sorte 50%) |
|---|---|
| **Nota completa** | **69,4%** |
| Nota sem olhar inscrito | 65,3% |
| Contar só inscrito | 63,7% |
| Só curtida | 63,3% |
| Só tempo assistido | 54,7% |
| Terminar o vídeo | 51,3% |
| Pular nos 3 primeiros segundos | 50,7% |

Contando só inscrito, seriam precisas umas 2.800 views para acertar o mesmo. **A nota faz cada view valer 2,5.** Se desse para saber a verdade de cada sinal, salvar seria o melhor de todos (71,6%), mas o YouTube não mostra salvar.

**A nota cumpre o que diz** (canais que não entraram na conta):

| A nota disse | Aconteceu |
|---|---|
| abaixo de 60 | 53 |
| 60 a 80 | 71 |
| 80 a 95 | 86 |
| 95 a 105 | 99 |
| 105 a 125 | 113 |
| 125 a 160 | 140 |
| acima de 160 | 213 |

## A prova no nosso canal
Mesmos pesos do Kuaishou, **sem olhar inscrito**, nos nossos 72 shorts com 300 views ou mais: junto com inscrito por mil views, 0,47 (sorte daria em 0,0%); descontando a época, 0,37 (0,1%).

| Terço | Nota | Inscritos por mil views |
|---|---|---|
| de cima | 134 | **1,80** |
| do meio | 98 | 0,97 |
| de baixo | 78 | 0,50 |

## O que ela mostrou
Sempre contra os outros da mesma época e língua:

| | Nota completa | Só reação (tira o tamanho da conta) |
|---|---|---|
| **Mais de 37 s** (18 vídeos, de 40 a 93 s) | **1,54** (sorte 0,0%) | **1,28** (0,1%) |
| 29 a 37 s contra até 28 s | 1,26 (13%) | 1,20 (24%) |
| História e lenda | 1,40 (0,1%) | 1,18 (6%) |
| História, só entre os de mais de 37 s | 0,98 | 0,95 |
| Bicho | 1,13 (28%) | 1,10 (32%) |
| Natal e família | 0,87 (14%) | 0,89 (12%) |
| Dinheiro | **0,76** (0,5%) | 0,85 (6%) |

- **O que separa é o tamanho, não o tema.** Os de mais de 37 s trazem 18,3 curtidas e 1,59 inscrito por mil; os de até 28 s, 10,3 e 0,68. As views são quase as mesmas (1.051 e 1.228). Paramos de fazer esse tamanho em 22/12.
- **Custo:** dos 24 de mais de 37 s, 6 ficaram abaixo de 300 views (5 deles em inglês); dos 40 de até 28 s, 3.
- **25 contra 35 s é pouco.** Na base, passar de 25 para 35 s rende só 9% mais inscrito por view e 6% no total. Com 14 vídeos, o teste não enxerga isso. De 25 para 55 s: 22% na base, 28% a 54% nos nossos.
- **O palpite do Gemini quase não acerta** a nota: 0,18 na mesma época e língua (sorte daria em 10%). O Lucas tinha razão em não querer a regra do 7,5.

## Limites
- Um vídeo sozinho ainda tem margem larga: a nota explica 35% da verdade. Nota 150 pode ser de 90 a 250. Serve melhor para comparar grupos.
- Os pesos vêm do Kuaishou. A prova nos nossos mostra que servem aqui, mas são relação, não causa: pedir curtida não melhora o vídeo.
- Falta a nota do Instagram, onde o que manda é outra coisa: o pulo nos 3 primeiros segundos (`IDEIAS_DE_FORA.md`).

Programas: `codigo/laboratorio_qualidade.py`, `codigo/nota_qualidade.py`, `codigo/nota_grupos.py`. Notas em `dados/nota_qualidade_2026-12-26.json`.

## Os 72
| Nota | Vídeo | Dia | Tamanho | Views | Curtidas | Inscritos |
|---|---|---|---|---|---|---|
| 201 | Em 10 dias ele envelheceu 10 anos. O motivo: 😶 | 24/11 | 62 s | 1232 | 34 | 3 |
| 193 | Pernilongo no ouvido: o zumbido é uma cantada 🦟 | 30/11 | 36 s | 1185 | 25 | 5 |
| 189 | Asteroide extinguiu os dinossauros. Mas nem todos. | 21/11 | 93 s | 438 | 10 | 1 |
| 181 | Tudo que ele tocava virava ouro. Tudo. 👑 | 03/12 | 50 s | 1065 | 20 | 4 |
| 175 | Navio fantasma: o escritor que o 'consertou' 🚢 | 04/12 | 58 s | 1096 | 44 | 1 |
| 167 | O cachorro puxou o carrinho do bebê às 3 da manhã | 02/12 | 64 s | 1013 | 23 | 1 |
| 166 | Dinossauro com olho na frente? 🦖 Parte 2 | 28/11 | 64 s | 1039 | 13 | 4 |
| 164 | De onde vem a poeira que volta todo dia? 🧹 | 28/11 | 34 s | 1106 | 22 | 2 |
| 161 | Lua gigante no horizonte? Teste da unha | 23/12 | 32 s | 1043 | 18 | 4 |
| 158 | Por que o sorvete dói na testa? 🍦 | 26/11 | 33 s | 1330 | 30 | 4 |
| 153 | Já sabe quem foi? Três álibis, uma mentira. | 21/12 | 46 s | 1124 | 11 | 3 |
| 148 | E se o pombo tivesse olho na frente? 👀 Parte 1 | 26/11 | 61 s | 1263 | 24 | 2 |
| 147 | Everyone blames the nervous one. Wrong? | 13/12 | 46 s | 1109 | 13 | 2 |
| 146 | O ossinho da sorte do Natal é de dinossauro 🦖 | 24/11 | 35 s | 1820 | 33 | 3 |
| 146 | Extinto há 66 milhões de anos. Pescaram um vivo. | 22/12 | 48 s | 1002 | 16 | 2 |
| 146 | A voz da sua filha pedindo Pix pode ser falsa 🚨 | 01/12 | 28 s | 1165 | 14 | 3 |
| 143 | Dá pra ver o Natal do espaço 🛰️ | 25/11 | 43 s | 1232 | 28 | 2 |
| 140 | E se o seu olho fosse do lado? 👀 Parte 3 | 30/11 | 59 s | 973 | 15 | 2 |
| 140 | Por que a areia queima e o mar não? 🔥🌊 | 29/11 | 36 s | 1115 | 28 | 2 |
| 129 | Mito ou verdade? Verão é a Terra perto do Sol | 22/12 | 23 s | 1023 | 13 | 3 |
| 128 | A casa dela foi a única da rua que apagou 💡 | 25/11 | 63 s | 1327 | 22 | 2 |
| 128 | Sua vó não sente o cheiro da própria casa 👵 | 01/12 | 34 s | 1110 | 15 | 2 |
| 126 | O casal briga: Papai Noel é magia ou mentira? | 20/12 | 23 s | 1031 | 15 | 2 |
| 123 | Eles esquecem o nome um do outro ✨ | 05/12 | 58 s | 1310 | 20 | 1 |
| 110 | 60 dias: o que o feed comeu do seu ano 📱 | 24/11 | 22 s | 1269 | 19 | 2 |
| 110 | Missing for 11 days. She was at a spa hotel. | 10/12 | 55 s | 729 | 15 | 0 |
| 110 | Amigo secreto: quase sempre alguém se tira 🎁 | 29/11 | 34 s | 1227 | 19 | 1 |
| 110 | "Vou te despachar pra vó!" Em 1914, despacharam. | 20/12 | 62 s | 639 | 11 | 0 |
| 109 | A lista de Natal que custa mais que o aluguel | 15/12 | 22 s | 1177 | 12 | 3 |
| 107 | 13º cai até segunda. A promoção, na sexta 💸 | 25/11 | 33 s | 1208 | 16 | 2 |
| 107 | The German Christmas pickle Germans never heard of | 07/12 | 22 s | 1034 | 12 | 1 |
| 106 | O gato de Schrödinger nunca existiu 🐈 | 05/12 | 20 s | 1454 | 25 | 2 |
| 105 | Hot Christmas or snowy one? There's a catch | 08/12 | 21 s | 1015 | 11 | 1 |
| 105 | Por que você parou de achar música nova aos 30 | 02/12 | 33 s | 1089 | 19 | 1 |
| 97 | Black Friday: tira print do preço hoje 📸 | 26/11 | 37 s | 1172 | 13 | 1 |
| 96 | Metade do dobro: a promoção mais honesta do ano | 21/11 | 30 s | 1206 | 12 | 1 |
| 93 | Sua árvore sai dia 26 ou dia 6? | 18/12 | 28 s | 1150 | 12 | 1 |
| 92 | Reindeer eyes turn blue in winter. Yours can't. | 07/12 | 21 s | 458 | 9 | 0 |
| 91 | Uva-passa no arroz: por que sua vó faz isso? | 03/12 | 19 s | 1399 | 14 | 2 |
| 90 | O medo da sua tia é um boato de 1919 | 19/12 | 26 s | 1020 | 12 | 1 |
| 90 | Seu amigo sumiu? É o GTA VI 🎮 | 05/12 | 23 s | 1096 | 15 | 1 |
| 88 | Por que o panetone demora pra mofar? 🎄 | 27/11 | 36 s | 1048 | 17 | 0 |
| 88 | A kid dialed Santa. A colonel picked up. | 17/12 | 50 s | 1077 | 13 | 0 |
| 87 | Ela é adulta. Ela aguenta. 🎁 | 21/11 | 29 s | 1085 | 14 | 1 |
| 85 | Ele bateu em todas as portas com uma pedra 🪨 | 01/12 | 60 s | 1254 | 15 | 0 |
| 85 | Don't squeeze cranberries. Drop them. | 12/12 | 24 s | 1708 | 11 | 2 |
| 84 | Rojão no seu quintal: direito seu ou multa? | 22/12 | 21 s | 1311 | 8 | 2 |
| 81 | Your elf moved again. Cute or creepy? | 20/12 | 23 s | 1033 | 6 | 1 |
| 80 | That shooting star isn't comet dust. It's rock. | 12/12 | 21 s | 1111 | 17 | 0 |
| 77 | Oxigênio sumindo por 5 segundos: e o chão? 🍿 | 03/12 | 23 s | 2198 | 24 | 1 |
| 76 | Brazil's Secret Santa doesn't end with the gift | 12/12 | 22 s | 941 | 9 | 0 |
| 75 | Black Friday: o fone de R$100 virou metade do dobro | 21/11 | 30 s | 1106 | 16 | 0 |
| 73 | Pisca-pisca com nó: ninguém mexeu nele | 04/12 | 24 s | 1175 | 14 | 0 |
| 72 | Ano que vem eu começo? Quem promete vai longe 📅 | 30/11 | 30 s | 1507 | 18 | 0 |
| 71 | O carteiro não pode ficar com a sua caixinha | 15/12 | 20 s | 1016 | 8 | 1 |
| 71 | Quem quebrou a bola da vovó? O cupom entregou. | 22/12 | 23 s | 1031 | 12 | 0 |
| 71 | Christmas Eve gifts aren't cheating | 13/12 | 20 s | 1111 | 11 | 0 |
| 70 | Those red 'petals'? They're not petals. | 12/12 | 23 s | 1006 | 11 | 0 |
| 70 | Your friend replies slow? NASA waits 2 days | 09/12 | 23 s | 1186 | 13 | 0 |
| 70 | Why can't you tickle yourself? It's your brain | 08/12 | 21 s | 1131 | 15 | 0 |
| 69 | Your kid's 'sugar rush' isn't the sugar | 16/12 | 22 s | 1133 | 12 | 0 |
| 68 | Your family regifts. Nobody admits it. | 16/12 | 23 s | 956 | 7 | 0 |
| 66 | Red, green, blue? It's one color. | 10/12 | 21 s | 1077 | 9 | 0 |
| 66 | Seu tio apagou na ceia? Não foi o peru. | 20/12 | 23 s | 1129 | 11 | 0 |
| 66 | It's not your tree. It's your cat's tower | 12/12 | 21 s | 1067 | 8 | 0 |
| 65 | Por que você escuta seu nome na barulheira? 🍿 | 02/12 | 36 s | 1028 | 6 | 0 |
| 65 | Her money really multiplied. It's a trap | 09/12 | 24 s | 1002 | 8 | 0 |
| 62 | Quem pegou a torta? A neve sabe | 15/12 | 21 s | 1005 | 8 | 0 |
| 60 | O caderno dela ainda é radioativo ☢️ | 06/12 | 21 s | 1958 | 22 | 0 |
| 59 | Gato não faz barulho? Culpa dos vikings 🐈 | 04/12 | 21 s | 2890 | 28 | 1 |
| 59 | O tio que cata a fruta do panetone tem razão? | 21/12 | 22 s | 1753 | 7 | 1 |
| 57 | Seu carrinho não é lista. É um museu 🛒 | 06/12 | 24 s | 1230 | 8 | 0 |
