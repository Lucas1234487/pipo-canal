# Como o Órion aprende com os vídeos da Pipo (02/01/2027)

Pedido do Lucas: "ver os vídeos e dentro da nossa própria avaliação e da avaliação do público, ele aprender o que é melhor. Ele só fazer coisa baseada nisso", cortes dos longos incluídos. Literal em `../pedidos_lucas/2027-01-02_aprender_com_os_videos.md`. Programa: `kit/aprender.py`.

## O que havia antes
- Lições do `orion/` daqui e do orion-vida: lista de erros de trabalho, escrita à mão. Nenhuma lê número de vídeo.
- `dados/metricas.jsonl`: última coleta em 13/12. `avaliacoes_lucas/`: última em 15/12. O que ele disse depois ficou solto nos `agendado.json`.
- `kit/guardrail.py` e `kit/mudanca.py` (a rodada que julga a semana): prontos desde 19/12, sem nenhum relatório nem mudança registrada no repositório.
- Ou seja: as peças existiam, mas nada ligava o resultado de um vídeo à escolha do próximo.

## O ciclo
| Passo | O quê | Quando | Onde fica |
|---|---|---|---|
| 1. Nota do Lucas | o que ele disse, com as palavras dele, e se foi antes de publicar: `aprender.py avaliar` | na hora em que ele fala | `dados/avaliacoes_lucas.jsonl` |
| 2. Números | 1 linha por publicação e rede: `aprender.py importar` | vigia, 10:17 | `dados/publicacoes.csv` |
| 3. Ver o vídeo | quadros de 0 a 5 s do melhor e do pior da leitura, 1 hipótese cada | vigia | `hipoteses.md` |
| 4. Lição | `aprender.py ler` refaz as contas com vídeos de 48 h ou mais | vigia | `LICOES.md`, `dados/licoes_video.json` |
| 5. Escolha | `aprender.py escolher` (ideias) e `aprender.py cortes` (longo), antes de produzir | produção | a ordem e o que arrumar |
| 6. Revisão | hipótese que apareceu em 4 vídeos vira marca nova; lição que caiu sai dos textos | semanal, domingo | `kit/aprender.py` (MARCAS) |

## De onde parte
Os nossos números sozinhos não preveem (o Lucas já tinha dito). Cada marca começa valendo o que 30 mil vídeos públicos mostraram (`../modelo_receita/PADRAO.md`) e anda com os nossos. Com poucos vídeos nossos, fica perto da base.

O alvo é o **pulo nos 3 s no Instagram**, contra a mediana dos 14 reels anteriores, e não as views. Motivo: o mesmo vídeo saiu 2 vezes em 01/01 e fez 1.211 e 249 views, com pulo de 29% e 34%. View tem muita sorte; o pulo se repete. E ele anda junto com o alcance: com pulo abaixo de 27%, 85% dos reels passaram de 800 views; acima de 36%, 8%. É relação, não prova de causa.

## Quando vira lição e quando cai
- **Só a base:** menos de 4 vídeos nossos com ou sem a marca.
- **Indício:** 80% de chance de ser para aquele lado. Serve para desempatar.
- **Lição:** 95%, 8 vídeos com e 8 sem, e confirmada em 4 ou mais vídeos publicados **depois** de virar indício.
- **Caiu:** a chance voltou para baixo de 70% ou mudou de lado. Fica no histórico, com data.
- Um vídeo só nunca muda nada sozinho.

## A nota do Lucas
- "Reprovou" antes de publicar: não sai. Sempre foi assim.
- "Gostou" conta a favor, e nos nossos combina com o público: os 5 que ele gostou e têm número perderam 9 pontos a menos de gente no começo que a régua do dia. Os 5 que ele reprovou também foram normais (−2). São poucos; `LICOES.md` refaz a conta a cada leitura.

- Amostra que ainda não tem pasta na fila entra como `amostra_<nome>`. Quando ganhar pasta e sair igual, registre de novo com o nome da pasta e as mesmas palavras, para a nota encontrar os números. Se a amostra mudou, ele vê de novo e a nota é outra.

## Os cortes
Medidos em 02/01 por `cortes_contra_proprios.py` (20 a 31/12). O YouTube só tem 3 cortes medidos: a última leitura de lá é de 28/12.

| Instagram | Vídeos | Views (mediana) | Pulo |
|---|---|---|---|
| Shorts próprios | 19 | 1.120 | 31,4% |
| Cortes recortados do longo | 6 | 231 | 40,2% |
| Cortes com cena própria em pé | 3 | 1.198 | 25,8% |

Com os 2 de 01/01, os de cena própria ficam em 5, com pulo mediano de 29,2%. No Facebook não há diferença (319 e 286).

**Então o problema não é sair do longo, é o começo:** a imagem deitada recortada e a 1ª fala que só situa ("Virgínia, Estados Unidos, 1992"). Um corte passa quando:
1. a abertura tem cena própria em pé (§4.14 e §4.16 da REGRAS já pediam isso);
2. a 1ª fala já diz o que acontece; lugar e data vêm depois;
3. quem marca o corte grava `abertura`, `topo` e `cena_propria: true|false` em `cortes_candidatos`. Sem o campo, conta como recortado.

Nos 11 cortes já medidos, a trava teria deixado passar 5 (pulo mediano 29%) e mandado arrumar 6 (40%). Ela foi escrita **depois** de ver esses números: a prova é a dos cortes de 02 a 10/01, em `TESTE.md`.

Corte que não passa ganha abertura nova. Se nem assim, não sai.

**Quantos:** 3 por longo novo, todos com cena própria em pé (Lucas, 02/01/2027). Continuam 6 marcados, e saem os 3 melhores (`kit/cortes.py`), nas datas da REGRAS §5.7.
