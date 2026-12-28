# Três modelos independentes (26/12/2026, em andamento)

Pedido do Lucas (26/12, 08h34 e 08h37): arquivar o modelo da abertura e rodar o processo inteiro para vídeo que estoura e, separado, para vídeo que ganha inscrito. **Nada aqui mudou a produção ainda.**

| Modelo | Pergunta | Base | Estado |
|---|---|---|---|
| 1. Quem fica | a pessoa fica nos 5 primeiros segundos? | SnapUGC, 33.453 vídeos | fechado: 84,5% só com imagem e som, 87% lendo os itens. Uso em `codigo/quem_fica/nota_abertura.py` |
| 2. Estouro | este vídeo passa de 10 vezes o costume do canal? | TikTok Creator and Video Engagement 1M, 606.916 vídeos de 4.035 canais | em busca |
| 3. Inscrito | este vídeo rende mais seguidor por view que o resto do canal? | KuaiRand (Kuaishou), 4,4 milhões de vídeos com as seguidas medidas por vídeo; 721 mil escolhidos | em busca |

## Como a prova é feita
- **Mesa:** 1 vídeo que deu certo e 5 comuns do mesmo canal e da mesma época. O modelo tem de apontar o certo. Acerto = de quantos comuns ele ganha (sorte = 50%).
- Canais divididos em 5 partes. As partes 0 a 3 servem para procurar; a **parte 4 está trancada** e abre uma vez só, no fim.
- Só entra o que se sabia antes de postar.

## Erros achados no caminho (e corrigidos)
1. Os 5 comuns eram sorteados em volta do certo, então o certo ficava sempre no meio do tempo da mesa. Conta com curva colava por aí. Agora o sorteio é dentro de blocos fixos.
2. A média da mesa mudava no último algarismo conforme a posição do certo. As árvores leram isso e deram 78%. Agora a soma é feita em ordem e arredondada.
3. No Kuaishou, vídeo mais velho rende mais seguidor por view (aparece para mais gente que ainda não segue). Sem descontar, só a idade dava 67%. Agora a idade é descontada e a mesa é da mesma época.
4. Comparar um vídeo com a média do canal que inclui ele mesmo cola ao contrário. Agora cada um é comparado com os outros.

## Primeira rodada (partes 0 a 3)
| Conta, com tudo | Estouro | Estouro, canal do nosso tamanho | Inscrito |
|---|---|---|---|
| LightGBM | 64,6% | 66,6% | 66,6% |
| LightGBM que ordena | 64,5% | 66,7% | 66,5% |
| XGBoost que ordena | 64,0% | 66,3% | 66,5% |
| LDA | 64,4% | 66,8% | 66,6% |
| Regressão logística (1 entre 6) | 64,0% | 66,2% | 66,2% |
| Regressão linear | 64,0% | 66,0% | 66,2% |
| Núcleo por ondas aleatórias | 63,8% | 66,0% | 66,2% |

Só um grupo por vez, estouro: memória do canal 60,5%, tom da frase 58,0%, assunto 57,5%, estilo do texto 56,7%, tipo de frase 56,6%, hashtags 54,5%, o que está quente fora 53,7%, som 52,2%, hora e dia 52,2%, duração 52,1%.
Só um grupo por vez, inscrito: memória do canal 65,9%, duração 59,0%, tom 54,3%, o que rende nos outros 53,5%.

## Disputa completa no PC (26/12, 12h55): qual conta ganha em cada parte (views)
170 disputas, 16 tipos de conta, em canais que não participaram.

| Parte | Melhor conta | Acerto | Conta reta |
|---|---|---|---|
| Tudo junto | CatBoost que escolhe 1 entre 6 | 64,9% | 63,9% |
| Memória do canal | LightGBM | 60,7% | 60,5% |
| Tom da frase | LightGBM | 58,6% | 58,0% |
| Assunto | Extra Trees | 58,4% | 57,5% |
| Estilo do texto | LDA | 56,9% | 56,7% |
| Tipo de frase | LDA e CatBoost | 56,8% | 56,6% |
| Trama do texto | logística com curvas | 55,9% | 53,2% |
| Hashtags | Extra Trees | 55,1% | 54,5% |
| O que está quente fora | XGBoost | 54,3% | 53,6% |
| Som | LDA | 52,5% | 52,2% |
| Duração | CatBoost | 52,4% | 52,1% |
| Hora e dia | logística | 52,4% | 52,2% |

**Resposta na saída:** treinar para "3x ou mais" acerta 64,6%; para "10x", 63,6%. A melhor combinação (razão, 3x e curtida) dá 64,9%.

## Disputa completa no PC (26/12, 18h29): qual conta ganha em cada parte (inscrito)
91 disputas, 12.812 mesas de 8.519 canais do Kuaishou, sempre em canais que não participaram.

| Parte | Melhor conta | Acerto | Conta reta |
|---|---|---|---|
| Tudo junto | CatBoost que escolhe 1 entre 6 | **67,8%** | 66,9% |
| Memória do canal | CatBoost | 66,5% | 66,4% |
| Duração | Naive Bayes (empata com LDA e com a reta) | 59,5% | 59,5% |
| Tom da frase | LightGBM | 55,5% | 54,6% |
| O que rende nos outros canais | CatBoost | 55,5% | 54,4% |
| Sentido do texto | CatBoost | 55,2% | 54,4% |
| Tipo de frase | LightGBM | 53,7% | 52,5% |
| Assunto | CatBoost | 53,4% | 52,3% |
| Forma (em pé, som, tipo de envio) | núcleo por ondas aleatórias | 53,1% | 52,9% |
| Estilo do texto | LightGBM | 52,4% | 50,5% |
| Trama do texto | CatBoost | 50,8% | 50,3% |

**Entrada:** memória do canal + duração + o que rende nos outros + sentido já dão 67,2%; as outras seis partes somam meio ponto. **Saída:** treinar só para "este é o campeão da mesa" dá 67,3%; juntar seguir, curtir e baixar dá 67,8%.

**Views com inscrito:** memória do canal pesa mais no inscrito (66,5%) do que nas views (60,7%). Texto pesa mais nas views (tom 58,6% contra 55,5%).

## Real ou sorte (pedido do Lucas, 13h21)
- **Entre contas sozinhas:** a margem da diferença é de ± 0,45 ponto. As de cima estão empatadas.
- **Mistura:** escolhida em metade dos canais e medida na outra metade, +0,60 ± 0,28 ponto, melhor em 24 de 24 tentativas.
- **Respostas embaralhadas:** a melhor de 61 contas chega a 51,3% na metade que escolheu e 49,9% na outra. É o teto da sorte.
- **De novo no PC, com todas as contas:** views, 202 contas: a melhor sozinha ganha 0,08 ± 0,29 (empate) e a mistura ganha **0,57 ± 0,27** (23 de 24). Inscrito, 135 contas: a melhor sozinha ganha 0,15 ± 0,19 (empate) e a mistura ganha **0,35 ± 0,15** (22 de 24). Respostas embaralhadas: 51,6% na metade que escolheu, 49,7% e 50,3% na outra.

## Combinações (ideia do Lucas, 13h19)
- **Cada conjunto na sua melhor ML, conta final por cima:** 64,5% com MLs simples em cada conjunto. Empata com a melhor sozinha. No PC, com as 170 contas: views 64,8% (a melhor sozinha faz 64,9%); inscrito 67,9% com as 3 melhores de cada conjunto (a melhor sozinha faz 67,8%). Empate nos dois.
- **Cada característica no seu melhor neurônio:** piora. Conta reta 64,0% vira 62,1%; LDA 64,4% vira 62,7%; LightGBM 64,6% vira 63,3%. Trocar só onde a curva ganha, ou somar em vez de trocar, também não passa do original (63,9% e 64,1%). Escolher 365 neurônios um por um traz muito falso positivo. No inscrito é igual: LightGBM 67,6% vira 67,2%, LDA 67,2% vira 66,5%.

## Rede que lê a frase inteira (26/12, 14h41)
Lê palavra por palavra o texto da tela e a legenda, treinada nos 498 mil vídeos (`le_frase.py`, versão que soma as palavras com atenção). Sozinha, só com o texto e a duração: **59,9%**, a melhor conta só de texto (antes, 58,6%). Na mistura quase não soma: 5 contas simples juntas dão 65,6%; com a rede, 65,7%.

**Leitura:** com texto, duração e histórico do canal, o teto desta base está perto de 65,7% (**68,2% em canal do nosso tamanho**). Conta nova não abre mais espaço. O que falta está fora dela: a imagem e o som (modelo 1) e a reação depois de postar (régua do 1º dia, em ALGORITMO.md).

## A nota de ideia (`codigo/nota_ideia.py`)
Transforma os padrões conferidos em uma nota que dá para fazer de cabeça: cada padrão multiplica. Prova em canais que não participaram:

| Nota (vezes o costume) | Curto: aconteceu | Longo do nicho: aconteceu |
|---|---|---|
| 0,5 a 0,7 | 0,53 ± 0,05 | 0,59 ± 0,04 |
| 0,7 a 0,85 | 0,73 ± 0,03 | 0,76 ± 0,03 |
| 0,85 a 1 | 0,92 ± 0,03 | 0,91 ± 0,02 |
| 1 a 1,2 | 1,11 ± 0,04 | 1,09 ± 0,02 |
| 1,2 a 1,5 | 1,34 ± 0,06 | 1,42 ± 0,04 |
| 1,5 a 2 | 1,92 ± 0,10 | 1,66 ± 0,09 |
| 2 a 3 | 2,49 ± 0,27 | 1,85 ± 0,30 |

O curto vem do TikTok (canal pequeno) e o longo do YouTube em inglês até 2019 (educação, ciência, animação e entretenimento). Serve para comparar ideias entre si.

## Achados que passaram em canal que não participou da busca
Vezes = chance contra a do próprio canal.

| Receita | Achou | Conferiu em canais novos |
|---|---|---|
| **Até 7 s + mais de 25 palavras na tela + fala de "eu"** (3x ou mais) | 2,4 (73 de 251) | 3,1 ± 0,6 (20 de 56) |
| Perto do centro dos 5 melhores do canal + hashtags que já deram certo e estão quentes (3x ou mais) | 1,9 (293 de 842) | 2,0 ± 0,2 (95 de 294) |
| Parecido com o melhor de todos + perto do centro dos melhores + texto na tela (3x ou mais) | 1,9 (163 de 864) | 2,0 ± 0,3 (46 de 230) |
| Inscrito: bem mais longo que o costume (1,6x) + repete o que já rendeu seguidor | 1,51 (2.919) | 1,46 ± 0,04 (950) |
| Inscrito: curiosidade ou conhecimento + bem mais longo que o costume | 1,42 (944) | 1,44 ± 0,07 (277) |

**Texto longo em vídeo curtíssimo, conferido em outra rede.** Nos Shorts da YTShorts-92K (92.648 vídeos, 340 canais), até 7 s, chance de 10x contra a do canal: sem texto na capa 0,65; pouco texto 0,59; médio 1,01; muito texto 1,63 ± 0,17 (650 vídeos). Em vídeo mais longo que isso, texto a mais não muda nada. No TikTok a escada é a mesma: 0 palavras 0,75; 1 a 7, 1,21; 8 a 14, 1,20; 15 a 25, 1,57; mais de 25, 2,27. No Kuaishou só há o texto da capa e o efeito não ficou claro (1,1 ± 0,15). Palpite do motivo, sem prova: não dá tempo de ler e a pessoa vê de novo.

**Repetir o melhor, conferido no Kuaishou:** 1,37 ± 0,02 (5x) e 1,42 ± 0,03 (10x).

**O que rende seguidor por view, canal contra canal (Kuaishou, mediana por mil views):** desenho e animação 2,4 a 2,7; educação 1,6; história e cultura 1,4; ciência 1,3; comédia 1,1; clipe de filme e novela 1,05. Terminar o vídeo não anda junto com seguir (0,00); salvar anda (0,53), curtir (0,44), mandar (0,34).

## Limites
- É relação, não prova de causa. As bases são de 2022 a 2026, de outros países e línguas.
- A do TikTok é só para estudo (CC BY-NC 4.0). KuaiRand e as legendas são CC BY 4.0.

Programas em `codigo/pc/`; resultados do PC em `resultados/`; receitas completas em `resultados/nuvem/`.

## Fechamento das tarefas do PC novo (terminaram em 27/12, lidas em 28/12)
34 tarefas certas e 1 com erro (`e01_base`, refeita como `f01_base`). Partes 0 a 3; a parte 4 continua trancada.

| Pergunta | Melhor conta sozinha | Mistura | Canal do nosso tamanho | Aponta o campeão entre 6 (sorte 16,7%) |
|---|---|---|---|---|
| Estouro | 64,9% (CatBoost que escolhe 1 entre 6) | **65,5%** | 68,0% | 32,7%; com certeza alta, 44,3% |
| Inscrito | 67,9% (especialistas com conta reta) | 67,9% (empate) | 66,9% | 36,9%; com certeza alta, 59,7% |

- **O que não passou do teto:** 266 ajustes, 481 desenhos de rede evoluídos (64,6%), 15,7 milhões de fórmulas (a melhor escolhida faz 61,8% fora do treino), redes que leem o filme do canal (56,2% sozinhas, 63,8% com o resto) e as que leem a frase (59,9%).
- **Leitura:** com o que se sabe antes de postar, o teto é 65,5% para estourar e 67,9% para inscrito. O que mais pesa é o histórico do canal (quantos dos últimos 50 passaram de 3x o costume). Conta nova não abre mais espaço.
- **Falta, sem data:** o Lucas avisa quando o PC novo estiver livre. Aí, `python prova_final.py --plano` (só partes 0 a 3), guardar o plano no repositório e abrir a parte 4 uma vez com `--abrir`.
