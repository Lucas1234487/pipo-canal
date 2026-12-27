# Caderno de padrões

Pedido do Lucas (26/12, 11h36): "Quando encontrar 1 padrão pra cada, salvem, e procure outros".

**Como cada um entra aqui.** A busca é em série: acha o mais forte, confere em canais que não participaram, guarda, desconta o efeito dele e procura o próximo. Assim o mesmo padrão não volta com outro nome. O número é sempre contra o costume do próprio canal: 1,5 quer dizer 50% mais chance que o normal daquele canal. "Achou" e "conferiu" são canais diferentes. A última prova, nos canais trancados, ainda não foi aberta.

**Nada aqui mudou a produção.** São relações, não provas de causa: servem para escolher o que testar.

## Para bombar em views

Base: TikTok, 315 mil vídeos de 2.583 canais. "Bombar" = passar de 3x o costume, com peso maior para 10x. V5 e V6 são só de 10x.

| # | Padrão | Achou | Conferiu | Canal pequeno | Canais em português ou espanhol | Outras redes |
|---|---|---|---|---|---|---|
| V1 | **Frase na tela com mais de 15 palavras** | 1,57 | 1,45 ± 0,08 | 1,76 | 1,49 | Kuaishou: capa com texto 1,15 |
| V2 | **Até 7 s com mais de 25 palavras na tela** (a mais, por cima do V1) | 2,01 | 1,88 ± 0,25 | 3,38 | 19 vídeos, pouco | YouTube, até 7 s: muito texto 1,63, sem texto 0,65 |
| V3 | **5 a 7 segundos** | 1,47 | 1,36 ± 0,08 | 1,50 | 1,66 | Kuaishou 1,29 e 1,29. YouTube 1,13 ± 0,13, na mesma direção |
| V4 | **Vídeo longo também foge do meio** (acima de 3 min) | 1,16 | 1,09 ± 0,13, não conclui | 1,06 | 1,58 ± 0,37 | Kuaishou: 1,24 e 1,14 de 2 a 5 min; 1,73 e 1,85 acima de 5 min. YouTube: 1,24 ± 0,08 de 2 a 3 min |
| V5 | **Embalo:** o próximo vídeo depois de um que passou de 10x | 2,01 | 1,72 ± 0,13 | 1,97 | não medido | YouTube: 1,30 ± 0,08 |
| V6 | **Continuação rápida:** o próximo, em até 1 dia, no mesmo assunto do que bombou | 2,71 | 2,14 ± 0,30 | 2,14 (até 4 vídeos depois) | não medido | YouTube, título muito parecido: 1,46 |
| V17 | **Repetir o que deu certo há pouco no canal** | 1,66 | 1,59 ± 0,06 | 1,59 | não medido | Kuaishou 1,16 |
| V7 | **Responder comentário com vídeo** | 1,43 | 1,59 ± 0,17 | 1,62 | 1,35 | sem dado |
| V8 | **História de casal na frase da tela** | 1,43 | 1,36 ± 0,14 | 1,88 | 1,52 | Kuaishou 1,08. YouTube não confirmou (0,75 ± 0,13) |
| V9 | **Bebê, gravidez, criança** | 1,37 | 1,42 ± 0,19 | 1,55 | 1,48 | Kuaishou 1,22; YouTube 1,18 ± 0,11 |
| V10 | **Hashtag que está quente em outros canais** | 1,35 | 1,33 ± 0,05 | 1,44 | 1,40 | sem dado |
| V11 | **Foto (carrossel)** (perdeu força: 1,13 até setembro de 2024, 1,01 depois; não usar) | 1,27 | 1,34 ± 0,10 | 1,37 | 1,39 | Kuaishou 1,34 e 1,46 |
| V12 | **Emoji chorando** na legenda ou na tela | 1,27 | 1,37 ± 0,10 | 1,39 | 1,40 | |
| V13 | **Emoji rindo** | 1,24 | 1,22 ± 0,08 | 1,32 | 1,49 | Kuaishou, riso 1,19 |
| V14 | **Hashtags curtas** | 1,26 | 1,21 ± 0,07 | 1,34 | 1,32 | |
| V15 | **Falar de outra pessoa** ("ele", "ela", "eles") | 1,20 | 1,18 ± 0,05 | 1,50 | 1,59 | Kuaishou 1,11; YouTube 1,12 ± 0,07 |
| V16 | **Historinha em primeira pessoa, no passado, com muitas palavras** (a mais) | 1,89 | 1,91 ± 0,36 | 2,08 | pouco | |

### Prazo de validade (26/12, 21h45)
Repeti a conta em duas épocas do TikTok (junho a setembro de 2024 e outubro de 2024 a janeiro de 2025). Das 150 características fortes, 99% apontaram para o mesmo lado. Nos longos do YouTube (2013 a 2019) sobra uns 94% do efeito a cada ano.
- **Ganhando força:** até 7 s (1,19 e 1,42), "ele, ela" na tela (1,29 e 1,55), muitas palavras na tela (1,15 e 1,27), frase com "quando" (1,16 e 1,35), casal na tela (1,43 e 1,74).
- **Perdendo:** foto (1,13 e 1,01), resposta a comentário (1,40 e 1,27), começar com número (1,18 e 1,00).
- **Nos longos, subindo:** "deu errado" (0,89 em 2013 a 2015, 1,23 em 2018 e 2019), "ele, ela" (1,07 e 1,18), "antes e agora" (0,94 e 1,08). **Descendo:** lista (1,48 e 1,32), "como fazer" (1,38 e 1,20). **Parado:** "por que" (1,18 e 1,19).

Programas: `codigo/regra_envelhece_shorts.py` e `codigo/regra_envelhece.py`.

### O que derruba views

| Padrão | Achou | Conferiu | Outras redes |
|---|---|---|---|
| **Nada escrito**, nem na tela nem na legenda | 0,60 | 0,62 | Kuaishou 0,65 e 0,65 |
| **15 a 20 s** (em português ou espanhol: 0,64) | 0,87 | 0,85 | Kuaishou, 20 a 30 s: 0,85. YouTube, 20 a 25 s: 0,94 |
| **"Meu dia", rotina** | 0,59 | 0,62 | |
| **Mesmo assunto de novo em 7 dias, sem ele ter bombado** | 0,87 | 0,87 | |
| **Som que já foi mal no canal** | 0,85 | 0,73 | |
| **Som que já está esfriando** | 0,90 | 0,88 | |
| **Mudar de assunto nos 12 vídeos depois de um que bombou** (10x) | 0,88 | 0,77 | YouTube 1,08 ± 0,07: lá não derruba |

### Curva de duração (chance de passar de 3x o costume)

| Segundos | TikTok | TikTok em pt e es | Kuaishou | YouTube Shorts |
|---|---|---|---|---|
| menos de 5 | 0,44 | pouco dado | 0,47 | 0,64 |
| 5 a 7 | **1,42** | **1,66** | **1,17** | 1,13 |
| 7 a 10 | 1,06 | 1,12 | 1,11 | 1,03 |
| 10 a 15 | 0,94 | 0,87 | 1,01 | 0,98 |
| 15 a 20 | 0,89 | 0,64 | 0,98 | 1,08 |
| 20 a 25 | 0,88 | 0,89 | 0,90 | 0,94 |
| 25 a 30 | 0,97 | 0,88 | 0,89 | 0,99 |
| 30 a 60 | 0,95 | 0,94 | 0,94 | 1,01 |
| 60 a 90 | 0,97 | 0,95 | 0,95 | 0,92 |
| 90 a 120 | 0,99 | 1,21 (90 a 180) | 0,92 | 0,91 |
| 120 a 180 | 0,96 | | 0,97 | **1,24** |
| mais de 180 | 1,10 | 1,58 | 1,09 a **1,22** | sem dado |

Os nossos shorts avulsos têm de 20 a 30 s, que é a faixa fraca nas três redes. O efeito do meio é pequeno (uns 10%); o das pontas é maior.

## Para ganhar inscrito

Base: Kuaishou (KuaiRand), 469 mil vídeos de 31.982 canais, com as seguidas medidas em cada vídeo. "Render" = seguidor por view, contra o resto do próprio canal.

| # | Padrão | Achou | Conferiu |
|---|---|---|---|
| I1 | **Vídeo bem mais longo que o costume do canal** (1,6x ou mais) | 1,33 | 1,34 ± 0,02 |
| I2 | **Repetir um tema que já trouxe seguidor** | 1,15 | 1,15 ± 0,01 |
| I3 | I1 e I2 juntos | 1,51 | 1,46 ± 0,04 |
| I4 | **Um pouco mais longo que o costume** (1,2 a 1,6x) | 1,11 | 1,11 ± 0,01 |
| I5 | **Pedir para seguir, por escrito** | 1,19 | 1,15 ± 0,06 |
| I6 | **Número na capa, num tema que já deu certo** | 1,13 | 1,19 ± 0,05 |
| I7 | **Saúde e corpo, num vídeo bem mais longo que o costume** (a mais) | 1,11 | 1,17 ± 0,05 |
| I8 | **Notícia e acontecimento, com 1 a 2 min** (a mais) | 1,20 | 1,20 ± 0,07 |

### O que derruba inscrito

| Padrão | Achou | Conferiu |
|---|---|---|
| **Até 7 s** | 0,82 | 0,78 ± 0,02 |
| **Até 7 s sobre saúde** (a mais) | 0,73 | 0,68 ± 0,06 |
| **Mais curto que o costume** | 0,83 | 0,81 ± 0,01 |
| **Parecido com vídeos que não trouxeram seguidor** | 0,74 | 0,73 ± 0,01 |
| **Aviso, "cuidado", em saúde** (a mais) | 0,78 | 0,82 ± 0,07 |

### Só no nosso nicho: animação, ciência, história e coisa estranha (Kuaishou)
Inscrito: 994 canais, 17,7 mil vídeos. Views: 872 canais, 16,2 mil vídeos. Entre parênteses, a conferência em canais novos.

| Característica | Inscrito por view | Views |
|---|---|---|
| Repete o que já deu certo no canal | **1,27** (1,16) | **1,34** (1,56) |
| Bem mais longo que o costume | **1,31** (1,22) | |
| 2 a 5 min | **1,22** (1,21) | |
| Mais de 5 min | 1,21 (1,17) | **1,81** (2,17) |
| 7 a 15 s | 0,89 (0,84) | **1,48** (1,37) |
| 30 a 60 s | 0,91 (0,87) | |
| 1 a 2 min | 0,92 (0,91) | **0,69** (0,75) |
| Bicho | | 1,36 (1,37); em ciência e história 1,59 (1,60) |
| "Por que", em ciência e história | | 1,40 (1,91) |
| Mãe, pai, avós | | 1,28 (1,43) |
| "Não", "nunca" | | 1,22 (1,32) |
| Número na legenda | | 1,20 (1,49) |
| "O mais", "o único" | | 1,17 (1,17) |
| Termina com pergunta | 0,92 (0,91) | |
| Mais curto que o costume | **0,80** (0,80) | |
| Foto | 0,60 (0,49) | |
| Nada escrito | | **0,52** (0,38) |

**A nota de inscrito também passou na prova:** quando disse 0,66, aconteceu 0,62; 0,81 deu 0,81; 1,26 deu 1,28; 1,62 deu 1,84 (canais que não participaram).

**Conta que importa: inscritos no total = views x inscrito por view.** O curtinho de 7 s com muito texto rende 0,7x por view, mas traz 2,6x as views: no total, 1,8x os inscritos.

### Inscritos no total (views vezes inscrito por view): a conta que decide
Busca em série com a resposta "quantos inscritos este vídeo trouxe, contra o costume do canal". Entre parênteses, a conferência em canais que não participaram.

| Padrão | Todos os canais (468 mil vídeos) | Só o nosso nicho (15 mil vídeos) |
|---|---|---|
| **Repete o que já rendeu inscrito no canal** | 1,27 (1,30) | **1,41 (1,51)** |
| **Bem mais longo que o costume do canal** (1,6x) | 1,26 (1,24) | **1,37 (1,38)** |
| Um pouco mais longo (1,2 a 1,6x) | 1,14 (1,12) | não separou |
| Mais de 5 min | 1,32 (1,39) | não separou |
| 2 a 5 min | 1,20 (1,14) | não separou |
| **Nada escrito** | 0,81 (0,80) | **0,70 (0,70)** |
| **1 a 2 min** | não passou | **0,77 (0,75)** |
| Foge do que já rendeu | 0,82 (0,80) | 0,82 (0,78) |
| Mais curto que o costume | 0,90 (0,90) | 0,67 (0,46) quando o vídeo é importado |

Só no nicho, em série: **views** = deitado 1,72 (2,17), 7 a 15 s e mais curto que o costume 1,79 (1,82), 1 a 2 min 0,69 (0,67), nada escrito 0,59 (0,42). **Inscrito por view** = bem mais longo 1,33 (1,23), um pouco mais longo 1,15 (1,16), mais curto 0,88 (0,85), foge do que rendeu 0,74 (0,82).

### O PC novo refez a conta do nicho com o dobro de canais (27/12, 1h09)
Kuaishou, só animação, ciência, história e coisa estranha. Primeiro número: canais da busca. Entre parênteses: canais que não participaram. A última coluna diz quantos canais têm vídeo daquele jeito.

| O que conta | Característica | Vezes o costume | Canais |
|---|---|---|---|
| inscritos no total | Repete o que já rendeu | **1,29** (1,36) | 1873 |
| inscritos no total | Nada escrito | **0,70** (0,67) | 2104 |
| inscritos no total | Mais de 5 min | **1,71** (1,59) | 446 |
| inscritos no total | Os 3 vídeos mais parecidos do canal renderam pouco | **0,80** (0,78) | 1899 |
| inscritos no total | 2 a 5 min | **1,33** (1,37) | 1553 |
| inscritos no total | Deitado | **1,33** (1,45) | 1071 |
| inscrito por view | Os 3 vídeos mais parecidos do canal renderam muito | **1,26** (1,20) | 1835 |
| inscrito por view | Foge do que já rendeu | **0,78** (0,80) | 1863 |
| inscrito por view | Bem mais longo que o costume (1,6x) | **1,29** (1,28) | 1253 |
| inscrito por view | Mais curto que o costume | **0,85** (0,87) | 1734 |
| inscrito por view | Um pouco mais longo (1,2 a 1,6x) | **1,11** (1,11) | 2138 |
| inscrito por view | Os 3 vídeos mais parecidos do canal renderam pouco | **0,87** (0,88) | 1899 |
| views | Mais de 5 min | **1,88** (1,77) | 390 |
| views | Nada escrito | **0,55** (0,46) | 1882 |
| views | Deitado | **1,54** (1,80) | 957 |
| views | 1 a 2 min | **0,78** (0,79) | 1567 |

**O que mudou:** com menos canais, "2 a 5 min" e "mais de 5 min" não separavam no total de inscritos. Agora separam, e o vídeo deitado também. Os três apontam para o mesmo lado: no nosso nicho, vídeo comprido e deitado traz mais inscrito que o curtinho. É Kuaishou, então serve de reforço para os longos, não de prova para o YouTube.

**Leitura da frase por rede neural (conv), sem mais nada:** acerta 59,9% dos pares de estouro (62,8% em canais do nosso tamanho). Lendo só a frase, chega perto do modelo completo (64,9%), que usa também duração, som e histórico do canal.

**A fila não terminou:** o limite de 14 horas acabou à 1h09, com 17 das 34 tarefas feitas. Faltam as redes grandes, os ajustes finos e as misturas. Para continuar: `roda.py --horas 24`; ela pula o que já fez.

### O nosso Moneyball: qual número anda junto com inscrito (26/12, 20h32)
Ideia do Lucas: o Oakland A's de 2002 achou o número que ganhava jogo e que ninguém olhava. Conta com 61 shorts nossos do YouTube com coleta completa, 72 inscritos (`codigo/nosso_canal_moneyball.py`). De -1 a 1, e entre parênteses a chance de ser sorte:

| Número | Junto com inscrito | Descontando a época (4 e 8 épocas) |
|---|---|---|
| **Curtidas** | **0,53** (0%) | **0,38** (0%) e **0,42** (0%) |
| Views | 0,36 (0%) | 0,19 (15%) e 0,24 (8%) |
| Porcentagem assistida | -0,20 (13%) | 0,10 (46%) e 0,10 (49%) |
| Duração | 0,20 (10%) | -0,01 (95%) e -0,02 (87%) |

- **É o mesmo que o Kuaishou mostrou em 469 mil vídeos:** salvar (0,53) e curtir (0,44) andam com seguir; terminar o vídeo, não (0,00).
- **Um inscrito a cada 13 curtidas.** Até 10 curtidas: 0,33 inscrito por vídeo (15 vídeos). De 11 a 20: 1,24 (34). De 21 a 35: 2,18 (11).
- **View quase não varia:** dos 84 shorts no ar, 62 têm entre 900 e 1.400. Um short traz 1,2 inscrito em média; 100 inscritos pedem uns 85 shorts, ou mais inscrito por short.
- **Em português, 1,55 inscrito por vídeo (40); em inglês, 0,48 (21).**
- **Uso:** curtida é a medida de apoio para ler testes com poucos vídeos. É relação, não causa: pedir curtida não é o mesmo que merecer.

### No nosso canal, a duração não se confirma
**Corrigido em 26/12 às 20h32.** A coleta das curvas perdeu o primeiro dia de 16 vídeos das 21h (o YouTube conta o dia pelo horário da Califórnia). Refeita só com os completos: 29 a 37 s, 1,69 inscrito por vídeo (13 vídeos); até 28 s, 0,86 (35). Sem descontar nada, 1,9x (sorte daria em 3%). **Descontando a época, 1,04x e 0,94x: a vantagem some.** Em novembro tudo rendia 2 por vídeo, curto ou longo. A conta anterior (1,54x e 1,21x) usava os vídeos com o primeiro dia faltando. O teste de 25 contra 55 s decide (`docs/diretor/testes/2027-01_duracao_25x55.md`).

**Tema também não separou** (`codigo/nosso_canal_temas.py`): céu 1,28 vezes o esperado, história 1,18, bicho 1,07, dia a dia 1,00, dinheiro 0,89, Natal e debate de família 0,76. Tudo dentro do acaso.

**Alarme falso que quase entrou aqui:** pelo arquivo, short das 21h em diante parecia morrer (11 de 16 abaixo de 300 views, chance de sorte de 0,01%). A contagem do canal mostrou que era o buraco da coleta: quase todos têm mil views. Antes de virar padrão, conferir na fonte.

### Tom da frase: parecia padrão e não serve para nós
Dei nota a cada texto de quanto ele soa como 60 coisas (fato surpreendente, dica prática, pegadinha, diário, opinião...).
- **Em geral, o tom que traz view é o contrário do que traz inscrito por view.** Correlação de -0,64 entre as duas listas de 45 tons (TikTok para views, Kuaishou para inscrito) e -0,66 repetindo em canais novos. "Fato surpreendente": views 1,38 (1,33), inscrito por view 0,78 (0,77). "Mensagem que inspira": 0,85 (0,87) e 1,22 (1,16).
- **No total de inscritos dá empate:** dos 60 tons, só "mãe e filho" repetiu, e fraco (1,09 e 1,10).
- **Em canal que já é assim, some.** No TikTok, "fato surpreendente" rende 1,56 em canal que quase nunca usa e 1,07 em canal que sempre usa. No nosso nicho (956 canais), nenhum tom passou.
- **Decisão:** não mudar o tom por causa disso.

### Inscrito no vídeo longo do YouTube
**Dentro do mesmo canal** (28,5 mil vídeos em que dá para separar as views novas): o tamanho é o que mais mexe. Bem mais longo que o costume 1,07 ± 0,02; bem mais curto 0,93 ± 0,02; postado 1 a 2 dias depois do anterior 0,88 ± 0,03. É a mesma direção do Kuaishou, mais fraca. Título, número e tema não mudaram nada que passasse na conferência.

**Canal contra canal** (YouNiverse, 5.464 canais de 10 mil a 300 mil inscritos, 2015 a 2019, mediana de inscritos novos por mil views):

| Tipo de canal | Inscritos por mil views |
|---|---|
| Como fazer e estilo | 9,0 |
| **Educação** | **8,4** |
| Ciência e tecnologia | 6,5 |
| Entretenimento | 5,1 |
| **Animação e filme** | **4,4** |
| Música | 3,5 |

| Duração mediana do canal (educação, ciência, animação e entretenimento) | Inscritos por mil views |
|---|---|
| até 3 min | 3,4 |
| 3 a 5 min | 4,6 |
| 5 a 8 min | 6,6 |
| **8 a 12 min** | **7,1** |
| 12 a 20 min | 7,7 |

| Vídeos por semana | Inscritos por mil views | Inscritos por vídeo |
|---|---|---|
| até 1 | 6,5 | 272 |
| 1 a 2 | 6,4 | 176 |
| 2 a 4 | 4,9 | 93 |
| mais de 4 | 3,8 | 60 |

**Comparação com o nosso canal:** os shorts de 20 a 30 s rendem 0,66 inscrito por mil views e os de 30 s ou mais, 1,55. Uma view de vídeo longo desses canais vale de 4 a 10 views do nosso short para ganhar inscrito. Cuidado: são canais que já deram certo, de outra época e em inglês.

Salvar anda junto com seguir (0,53); curtir (0,44) e mandar (0,34) também; terminar o vídeo não (0,00).

## Para o vídeo longo do YouTube

Base: YouNiverse (CC BY 4.0), 1,39 milhão de vídeos de mais de 1 minuto, de 5.694 canais em inglês com 10 mil a 300 mil inscritos, até 2019. Cada vídeo contra os 24 vizinhos do mesmo canal. É antiga e em inglês: serve para escolher o que testar.

| # | Padrão | Achou | Conferiu |
|---|---|---|---|
| L1 | **"Como fazer" no título** (how to) | 1,55 | 1,64 ± 0,08 |
| L2 | **Reação a alguma coisa** | 1,46 | 1,55 ± 0,23 |
| L3 | **Lista** ("10 coisas", "5 motivos") | 1,27 | 1,40 ± 0,10 |
| L4 | **Descrição longa** (mais de 1.000 letras) | 1,30 | 1,34 ± 0,04 |
| L5 | **"O mais, o maior, o pior"** | 1,14 | 1,30 ± 0,06 |
| L6 | **Tutorial e dica** | 1,32 | 1,30 ± 0,07 |
| L7 | **Comparação** ("isso contra aquilo") | 1,19 | 1,20 ± 0,09 |
| L8 | **15 etiquetas ou mais** | 1,12 | 1,18 ± 0,03 |
| L9 | **Um pouco mais longo que o costume** (1,2 a 1,6x) | 1,13 | 1,14 ± 0,02 |
| L10 | **Título mais comprido que o costume** (3 palavras a mais) | 1,11 | 1,12 ± 0,02 |

| O que derruba | Achou | Conferiu |
|---|---|---|
| **"Parte 2", "episódio" no título** | 0,69 | 0,73 ± 0,05 |
| **Data comemorativa** | 0,67 | 0,73 ± 0,06 |
| **Bem mais curto que o costume** | 0,68 | 0,73 ± 0,03 |
| **Sem etiquetas** | 0,69 | 0,63 ± 0,03 |
| **Descrição de até 100 letras** | 0,78 | 0,76 ± 0,03 |
| **Ao vivo** | 0,66 | 0,68 ± 0,08 |
| **Mais de 1 hora** (30 a 60 min: 0,86) | 0,82 | 0,72 ± 0,08 |
| **Dois vídeos no mesmo dia** | 0,87 | 0,86 ± 0,03 |
| **Título mais curto que o costume** | 0,86 | 0,84 ± 0,02 |

**Só nos nichos parecidos com o nosso** (o número entre parênteses é a conferência em canais novos):

| Educação e ciência (414 canais, 50 mil vídeos) | Vezes |
|---|---|
| Bem mais longo que o costume do canal | 1,49 (1,58) |
| 20 a 30 min | 1,42 (1,69) |
| Mais de 1.000 letras na descrição | 1,37 (1,38) |
| "Como fazer" | 1,37 (1,46) |
| História antiga | 1,34 (1,38) |
| Comparação ("contra") | 1,33 (1,87) |
| "Como" ou "por que" no título | 1,32 (1,31) |
| 15 a 20 min | 1,30 (1,42) |
| "Não" ou "nunca" no título | 1,28 (1,29) |
| 3 a 5 min | 0,84 (0,83) |
| "Eu", "meu" no título | 0,81 (0,74) |
| Parte, episódio | 0,67 (0,67) |
| 1 a 2 min | 0,61 (0,64) |
| Data comemorativa | 0,41 (0,36) |

| Animação (178 canais, 18 mil vídeos) | Vezes |
|---|---|
| Lista | 1,88 (2,03) |
| "Como fazer" | 1,76 (1,86) |
| "Como" ou "por que" | 1,50 (1,59) |
| "Não" ou "nunca" | 1,33 (1,33) |
| Título que começa perguntando | 1,29 (1,68) |
| Ponto de exclamação | 0,83 (0,86) |
| "Eu", "meu" | 0,75 (0,75) |
| Data comemorativa | 0,68 (0,45) |
| Parte, episódio | 0,63 (0,60) |

**No longo, "eu" no título atrapalha; no curtinho com texto, "eu" ajuda.** São públicos em momentos diferentes.

Etiqueta e descrição podem ser só sinal de capricho: quem se dedica mais num vídeo também preenche mais. Não é prova de que a etiqueta em si traga view.

## Views e inscrito puxam para lados diferentes
O curtinho com muito texto traz view e pouco inscrito. O mais longo que o costume traz inscrito e, acima de 2 minutos, também traz view no Kuaishou e no YouTube. O pior dos dois mundos é o vídeo do meio, de 15 a 30 s.

## O que procurei e não achei
- **Palavra mágica:** 6.542 palavras, duplas e trios, na tela, na legenda e nas hashtags. Descontando os padrões acima, sobraram 6, e a melhor é "respondendo a" (V7).
- **Tipo de gancho** nos Shorts do YouTube (segredo, desafio, virada, dia a dia, coisa satisfatória, teste): todos entre 0,96 e 1,05. Emoção do vídeo: entre 0,94 e 1,03. Movimento e ritmo de imagem: entre 0,94 e 1,00.
- **Hora e dia de postar:** nada passou sozinho.
- **Tom da frase no nosso nicho:** 60 tons, nenhum passou (acima).

Programas: `codigo/pc/padroes.py` (busca em série), `embalo.py`, `expressoes.py`. Resultados em `resultados/nuvem/`.
