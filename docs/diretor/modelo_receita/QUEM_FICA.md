# O que faz a pessoa ficar no vídeo (25/12/2026)

> **Fechado e arquivado em 26/12/2026.** A versão final aprendeu com 33.453 vídeos e acerta 84,5% só com imagem e som (87% quando também lê os itens do `PADRAO.md`). Para dar nota a um vídeo novo: `codigo/quem_fica/nota_abertura.py`. O arquivo do modelo fica no repo privado (`orion-vida`, ramo `artes-pipopop`, pasta `pipopop-artes/modelos`). Serve para escolher entre duas aberturas; não prevê estouro nem inscrito.

**Resumo:** prever views direto quase não funciona. Prever quem fica nos primeiros 5 segundos funciona bem na base pública. Falta provar nos nossos.

## Por que mirar em quem fica
- YouTube, 62 vídeos nossos: mediana de 53% ficando, nenhum chegou a 70%. Correlação com views: 0,49. As duas são respostas, medidas depois de publicar.
- Nossas views no YouTube são mais "chapadas" que 99,8% dos trechos de 33 vídeos da YTShorts-92K. A base só tem canais escolhidos, então os pequenos que nunca decolaram quase não aparecem nela.
- Assunto parecido em OUTRO canal não diz nada sobre o nosso (correlação perto de zero em todas as faixas de semelhança). No MESMO canal diz: perto de um estouro de 10x, os parecidos rendem uns 25% a mais que os diferentes. Isso aparece antes e depois do estouro, então é o assunto certo para aquele canal, não empurrão do algoritmo.

## Base
SnapUGC (Snapchat, ECCV 2024): milhares de vídeos com três respostas, conforme quem assiste além do começo: segura, neutro, solta. Lemos os 5 primeiros segundos (6 quadros por um modelo de visão pronto, movimento, luz, som, voz e texto na tela). Nenhum vídeo foi guardado.
- Licença: a página do projeto não informa licença. Uso só para aprender. Nada da base entra em vídeo nem em repo público.
- As pastas são separadas por resposta. A primeira leitura pegou quase só vídeos que soltam e deu número torto; foi corrigida.

## Disputa (1.986 vídeos de treino, 746 de teste nunca vistos; acerto = separar segura de solta, sorte = 50%)
| Conta | Acerto | Conta | Acerto |
|---|---|---|---|
| Regressão logística | 80,2% | CNN | 80,1% |
| SVM | 80,1% | MLP ReLU | 79,8% |
| MLP tanh | 80,2% | LightGBM | 79,3% |
| Regressão linear | 79,9% | XGBoost e CatBoost | 79,1% |
| Random Forest | 78,4% | Rede mista (neurônio por característica) | 77,4% |
| LSTM | 76,1% | KNN | 75,7% |
| Transformer pequeno | 75,6% | Naive Bayes | 70,7% |
| MLP gaussiana | 69,7% | Árvore de decisão | 66,8% |
| MLP senoidal | 52,4% | | |

- O reforço não ajudou aqui (MLP ReLU sem reforço: 80,2%). Na YTShorts-92K tinha ajudado.
- 255 combinações de características x 3 contas: o que aparece + som já dá 79,0%; a melhor escolhida na validação deu 80,8%.
- Nos vídeos da base com cara de animação o acerto é o mesmo (80,3%, 169 vídeos).

## A conta simples (1.691 vídeos com o texto da tela lido)
Um ponto para cada: manchete na metade de cima desde o 1º quadro; som forte desde o 1º instante; personagem em cena, não paisagem nem objeto.
| Pontos | Segura | Solta | Vídeos | Só no teste |
|---|---|---|---|---|
| 3 | 55% | 18% | 193 | 48% / 21% (48) |
| 2 | 43% | 25% | 536 | 47% / 20% (147) |
| 1 | 27% | 38% | 652 | 29% / 37% (156) |
| 0 | 16% | 43% | 310 | 10% / 46% (71) |

## Tipos de manchete
| Tipo | Segura | Solta | Vídeos | Só no teste |
|---|---|---|---|---|
| Situação ("quando...", "POV", "aquele...") | 57% | 7% | 100 | 50% / 3% (30) |
| Pergunta | 55% | 15% | 88 | 48% / 17% (29) |
| Fala com você | 54% | 12% | 129 | 46% / 12% (41) |
| Adivinhe, como, por que | 49% | 16% | 63 | 20% / 20% (20), não confirmou |

O pior grupo de começos: paisagem, estátua e pintura antiga (9% segura, 70% solta; teste na mesma direção).

## Nos nossos
- Nota prevista x resultado: fraco no Instagram (0,15 a 0,29), nada no YouTube. 32% dos nossos são "fora da curva" para a base, contra 5% dela mesma.
- Os 4 que menos fizeram pular (03/12 H, 10/12 C, 01/12 H, 21/12 H, de 18,7% a 25,5%) têm manchete de situação ou pergunta e personagem reagindo. Mas vários medianos também têm manchete: ajuda, não garante.
- Os 8 shorts de 27 a 31/12 começam sem manchete de situação: número, palavra solta ou nada. Previsão registrada antes de publicar em `previsao_2026-12-25.json`.

## Segunda rodada (25/12, fim da tarde): 3.081 vídeos, todos com o texto lido
- **Fórmulas inventadas pelo computador:** 17 milhões testadas em seis famílias. Prova (correlação): só somas 0,38; × e ÷ 0,33; tangente, seno e sino 0,41; "se, maior, menor" 0,39; primos e quebrados 0,34; tudo liberado 0,41. Mesmo podendo tudo, a evolução escolheu quase só soma e subtração. Não existe fórmula mágica: cada item soma um pouco.
- **Ajustes:** 379 configurações (núcleos, árvores e redes com doze tipos de neurônio). As melhores de cada tipo param no mesmo lugar: 81% a 82% de acerto na prova; a média das 5 melhores, 82,8% (antes, 80,2%). Neurônio de tangente, de número primo e de parte quebrada ficou abaixo (79% a 80%). O teto agora é a quantidade de vídeos, não a conta.
- **Primos, razão áurea, resto de divisão, letras em número primo:** nada (entre 0,46 e 0,54; sorte = 0,50).
- **O jeito do som** foi a novidade que mais resistiu: começar forte e baixar.
- **258 cenas testadas:** segura conflito, emoção de personagem, meme com legenda, escola, algo prestes a acontecer. Solta cenário sem ninguém, fundo liso, imagem antiga, fogos, vista de cima.
- **Quase gêmeos:** mesmo assunto e visual, resultado oposto. O que muda é a frase na tela e o som.
- A avó: frase com família segura 55% contra 32%, mas em poucos vídeos, e não se sustenta sozinha.

- **Terceira rodada:** curvas legíveis (EBM) acertam 78,0% nos vídeos do PC, contra 73,7% da conta simples de 13 itens. Pares, formas de curva de som, pedaço por pedaço do tempo, assuntos das frases e situações humanas: o que resistiu está em "Relações novas" do `PADRAO.md`. Códigos: relacoes2.py, relacoes3.py, som_novo.py.

- **Quarta rodada (25/12, 20h):** outro jeito de pensar: em vez de prever quem segura, estimar o efeito de cada ação comparando vídeos com o mesmo visual (AIPW, 38 ações, com peso maior para os vídeos parecidos com os nossos). Junto: ordem dos acontecimentos, tom da frase e da imagem, quando a fala entra, som contra movimento, caminho da imagem, cardápio de frases e partitura do som.
  - Mais vídeo da mesma base ajuda pouco: com 300 vídeos o acerto é 79%; com 1.200, 81%; com 3.081, 82%. O gargalo agora é medir coisas novas, não juntar mais do mesmo.
  - Juntando quatro tipos de modelo e metade dos vídeos do PC no treino: 81% na outra metade. Nos 20% de que o modelo mais gosta, 80% seguram; nos 20% de que menos gosta, 7%.
  - Corrigido: o leitor de texto colava palavras. Separadas, a mediana foi de 5 para 8 palavras por frase, e a regra do tamanho caiu.
  - Não deu nada (0,45 a 0,56): tom da frase, frase com tom diferente do da imagem, quanto a imagem muda, se volta para o começo, exclamação, "-ing", superlativo.
  - Códigos: relacoes4.py a relacoes7.py, frases2.py, conta2.py, conta3.py, rever_frase.py.

- **Quinta rodada (25/12, 20h30): o que é dito.** Medida nova: transcrição dos 6 primeiros segundos dos 4.910 vídeos. Ajuda a escrever a primeira fala (ver "A fala" no `PADRAO.md`), mas quase não muda a conta: 81,0% sem a fala, 81,3% com o ritmo dela, 81,2% com o sentido do que é dito. A base já ensinou o que tinha para ensinar.
  - O próximo salto é medir a nossa curva de retenção, segundo a segundo (`docs/diretor/recados/2026-12-26_curvas_retencao.md`).
  - Nossas aberturas: das 184 publicações medidas, nenhuma tem frase de situação ("quando", "POV", "se").
  - Códigos: falas.py, falas_nossas.py, relacoes8.py, relacoes9.py, conta4.py, nossas_frases.py.

- **Sexta rodada (25/12, 21h30): 8.149 vídeos do PC, 6.320 nunca usados.** Prova final do padrão: 8 itens acertam 74,5%, e as 10 receitas ficaram acima da média (ver `PADRAO.md` v1.3).
  - **Corrigido:** eu tinha escrito que mais vídeo quase não melhorava. Melhora: na mesma prova de 1.500 vídeos, 82,3% treinando com 1.000, 83,5% com 3.000, 84,3% com 6.000 e 85,4% com 9.730. Cada vez que a base dobra, sobe perto de 1 ponto.
  - Nos 10% de que o modelo mais gosta, 76% seguram e 7% soltam; nos 10% de que menos gosta, 5% e 83%.
  - **Nos nossos** (só imagem e som): no Instagram a nota acompanha as views (+0,25, 76 vídeos, 3% de chance de ser acaso; terço de nota alta com mediana de 1.282 views, terço de nota baixa com 309), mas o pulo é igual nos três terços. No YouTube vai ao contrário (−0,25, 55 vídeos).
  - Lugar na base, de 0 a 100: escola 87 a 90, manga 70 a 75, reclamação 67 a 74, cutucador 64 a 66; os que saíram, Sol 35, Gelo x Vulcão 28, vírus 28, touro 23. Mediana dos nossos publicados: 64.
  - Códigos: junta_pc.py, final1.py, final2.py, palavras.py, tudo.py, nossos_nota.py.

**O que fez a conta fechar:** (1) prever quem fica em vez de prever views; (2) descrever o vídeo pelo que ele mostra, em 258 cenas, e não por brilho e corte; (3) buscar padrão em vez de nota; (4) conferir em vídeos que não entraram em nenhuma escolha.

Tudo isso virou o `PADRAO.md` e o teste do `CICLO_2026-12-28.md`.

## Próximo
1. Feito em 25/12: 1.829 vídeos lidos no PC confirmaram o padrão (ver `PADRAO.md`). Se vierem mais, serve para afinar.
2. Itens confirmados: som, meme, conflito, para e anda, prestes a acontecer, frase. Receita "Vai dar certo?" não confirmou.
3. Teste com os vídeos novos e, depois, o fluxo de criação.
