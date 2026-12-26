# Como o algoritmo reage (26/12/2026, em andamento)

Ideia do Lucas (12h06): simular a conta do algoritmo e usar a equação como alvo das outras MLs. A fórmula exata é por pessoa e ninguém de fora tem; o que dá para medir é a reação.

## TikTok, dia a dia (primeira conta)
Cerca de 350 mil vídeos, sempre contra o próprio canal. Quanto as views que **ainda vão vir** mudam quando o sinal dobra:

| Fim do dia | Envio por view | Salvo por view | Curtida por view | Comentário por view | Ritmo de hoje |
|---|---|---|---|---|---|
| dia da postagem | 1,15 | 1,10 | 0,87 | 1,00 | |
| 1º dia | 1,10 | 1,08 | 1,03 | 1,02 | 1,10 |
| 2º dia | 1,06 | 1,06 | 0,99 | 1,01 | 1,32 |
| 4º dia | 1,05 | 1,05 | 1,00 | 1,00 | 1,39 |

Leitura: **envio e salvo é que puxam**; curtida e comentário quase não mudam nada. Depois do 2º dia manda o embalo que o vídeo já tem. Os sinais explicam pouco do total (de 9% para 13% no 1º dia, dentro do canal): há muita sorte no meio. É relação, não prova de causa.

## Kuaishou, a medida mais limpa que existe
KuaiRand-Pure: o app mostrou 7.583 vídeos **ao acaso** para 27 mil pessoas, 1,2 milhão de vezes. Isso dá a reação verdadeira a cada vídeo, sem o filtro do algoritmo. Depois comparei com quantas vezes o app escolheu mostrar cada um por conta própria (mediana de 638 mil vezes no mês), descontando idade e duração do vídeo.

Subir 1 degrau (1 desvio) no sinal multiplica as vezes em que o app mostra:

| Sinal | Multiplica por | Faixa | Medida confiável? |
|---|---|---|---|
| **Ficou bastante** (long view) | **1,66** | 1,58 a 1,75 | sim (0,87) |
| **Foi ao perfil** | 1,42 | 1,21 a 1,65 | pouco (0,23) |
| **Curtiu** | 1,38 | 1,18 a 1,62 | pouco (0,17) |
| **Comentou** | 1,19 | 1,04 a 1,35 | pouco (0,07) |
| Mandou | 1,03 | 0,92 a 1,15 | quase nada (0,04): não dá para concluir |
| Seguiu | 0,82 | 0,69 a 0,99 | quase nada (0,04): não dá para concluir |
| "Não quero ver" | 0,96 | 0,86 a 1,07 | quase nada (0,09) |

Todos juntos explicam **20%** do que o app mostrou. O resto é gosto de cada pessoa, sorte e coisas que a base não traz.

**A equação que sai daqui:** o que mais pesa é a pessoa ficar vendo. É o que o modelo 1 (quem fica) prevê. Envio e salvo, que puxam no TikTok, não dá para medir nessa base.

## O teste da ideia: usar o algoritmo como alvo das outras MLs
Mesma conta, mesmos 498 mil vídeos, 13 alvos diferentes. Prova: achar o vídeo que bombou, em canais que não participaram.

| Alvo do treino | Acerto |
|---|---|
| Como era (razão, 3x e 10x juntos) | **64,15%** |
| Como era + envio, salvo, curtida e comentário | 64,16% |
| Como era + tudo do algoritmo | 63,92% |
| Só os alvos do algoritmo | 62,69% |
| Views do 1º dia | 60,76% |
| Envio, salvo, curtida ou comentário sozinhos | 48% a 51% (sorte) |
| Empurrão depois do 1º dia | 49,55% (sorte) |

**Não melhorou.** E mostra por quê: antes de postar dá para prever o arranque (60,8%), mas **não dá para prever o empurrão que vem depois** (49,6%, igual a jogar moeda). O empurrão depende de como as pessoas reagem, e isso só aparece com o vídeo no ar.

## Onde a ideia funciona: depois de postar (régua do 1º dia)
TikTok, canais do nosso tamanho, 328 mil vídeos. Views até a meia-noite do dia da postagem, contra o que o canal costuma fazer em 14 dias:

| Views no dia da postagem | Chance de passar de 3x | Chance de passar de 10x | Com envio entre os 20% de cima |
|---|---|---|---|
| menos de 1x o costume | 2 a 5% | 0,7 a 1,7% | 3 a 4% e 1,2 a 1,4% |
| 1 a 1,5x | 9% | 2,4% | 11% e 3,7% |
| 1,5 a 2x | 27% | 6% | 36% e 11% |
| 2 a 3x | 58% | 11% | 73% e 20% |

Com as mesmas views, **muito envio dobra a chance de 10x**. Junta com o padrão V6 (continuação rápida): passou de 1,5x o costume no 1º dia e tem bastante envio, vale soltar a continuação no dia seguinte. No YouTube a curva é mais lenta; falta conferir com os nossos números antes de virar regra.

## Instagram e YouTube: o que dá para buscar dentro da regra (lido em 26/12)
- **Raspar:** fora. Os termos proíbem e o risco é da conta do Lucas.
- **API da Meta (Business Discovery):** traz views, curtidas, comentários, legenda e data dos Reels de outras contas profissionais, sem duração. Mas a página de permissões exige App Review para dado que não é da própria conta. Não compensa agora.
- **Metricool, que já usamos:** no plano grátis dá para acompanhar 5 perfis do Instagram, com curtidas e comentários (sem views). A escolha é definitiva. Concorrente no YouTube só no plano pago (10 canais, com views).
- **Bases públicas de YouTube em uso:** YTShorts-92K (CC0) e YouNiverse (CC BY 4.0).

## Onde parei (26/12, 14h)
1. Inscrito no vídeo longo: `longo_dados.inscritos` refeito para contar só as views novas; falta rodar (`ALVO=longo_ins python padroes.py`).
2. PC: na fila, `e16_especialistas` e `e17_real_ou_sorte` com as 170 contas.
3. `perguntas_todos.py`: terminar o teste e pôr na fila.
4. `le_frase.py`: rodar inteira (rede que lê a frase).
5. `nota_ideia.py`: primeira versão pronta; falta calibrar a nota com os canais da conferência.
6. Régua do 1º dia com as nossas curvas do YouTube.
