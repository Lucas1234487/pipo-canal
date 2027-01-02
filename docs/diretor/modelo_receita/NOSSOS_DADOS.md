# Nossos dados: tabela, nota de abertura e primeiras horas (01/01/2027)

## Tabela
`dados/tabela_videos.csv`: 1 linha por publicação (vídeo x rede), com formato e números. Refaz com `codigo/tabela_nossos.py`. Campo vazio é número que não existe.

| Número | Instagram | YouTube | Facebook |
|---|---|---|---|
| Pulo em 3 s | 102 publicações | não existe (há "ficou no Shorts" em 67) | não |
| Retenção | 102 | 89 (até 26/12) | tempo médio |
| Envios | 102 | 89 | não |
| Views em 24 h | 20 | 14, mais views do dia da postagem em 89 | 8 |
| Views em 1 h | nunca foram coletadas | idem | idem |

- TikTok: o Metricool não devolveu nenhum vídeo.
- YouTube: o Metricool não devolve vídeos publicados depois de 04/12. Os números até 26/12 vêm de `dados/yt_dias_2026-12-28.json`.
- 9 publicações do Instagram, 11 do Facebook e 6 do YouTube não casaram com uma pasta (antes de 24/11 ou sem legenda). Ficam sem formato.

## Nota de abertura nos nossos
- **Nota grande (`quem_fica_v2`)**, com os vídeos lidos no PC em 01/01 (`codigo/nota_grande_nossos.py`, regras commitadas antes de rodar; notas em `dados/nota_grande_nossos.csv`):

| Reels | Correlação com segurar (pulo) | Chance de ser acaso |
|---|---|---|
| todos (86) | +0,01 | 46% |
| antes de 20/12 (61) | -0,13 | 84% |
| de 20/12 em diante (25) | +0,31 | 7% |

  Terço de nota alta e terço de nota baixa pulam quase igual (30,2% x 30,9%). **Não prevê o pulo.**
- **Ajuste com os nossos** (treino antes de 20/12, teste em 25 reels): com a nota e mais 11 itens, -0,23; com a imagem e o som como o modelo os enxerga, -0,16. Os dois erram mais que chutar a mediana. **Não usar.**
- **Views** (conferência feita depois, fora das regras): a nota acompanha um pouco as views do Instagram (+0,22 descontando data e duração, 2% de acaso, 86 reels). É fraco e não foi testado em vídeos novos.
- Próxima conferência sugerida: 08/02, quando os testes de janeiro terminam e há mais reels.
- **Previsões guardadas em 25/12** (`previsao_2026-12-25.json`): só 3 das 11 têm pulo no Instagram. Nota 82 pulou 20,7%; 31 pulou 27,2%; 28 pulou 58,9%. Ordem certa, mas 3 vídeos não provam nada.
- **Nota treinada só nos nossos, sem o modelo de imagem** (`codigo/nota_nossa.py`, regras commitadas antes de rodar): 61 reels de treino, 25 de teste (a partir de 20/12). No teste, correlação de ordem -0,15 (esperado positivo) e erro de 7,66 pontos contra 7,54 chutando a mediana. **Não prevê. Não usar.**
- O que ela não vê: a frase na tela, o personagem e o assunto. O resultado não descarta esses itens.

## Regra das primeiras horas
Ler no 1º dia (24 h), em cada rede, contra a mediana dos 14 vídeos anteriores daquela rede.
1. **Acima de 3x** (já no calendário de janeiro): continuação ou variação em até 24 h.
2. **1,5x ou mais e pelo menos 1 envio** (aprovado em 01/01): continuação no dia seguinte, só na vaga de reserva, sem tirar braço de teste.

No histórico, a regra 2 nunca disparou: YouTube, 4 de 84 passaram de 1,5x e nenhum tinha envio; Instagram, 3 de 9 com 24 h e nenhum com envio. Envio é raro (10 de 102 reels). Rever depois de 5 disparos: comparar a continuação com os vizinhos.

## Como passar a coletar 1 h e 24 h
Rotina às 13:10 e às 19:10 (1 h depois das vagas de 12:07 e 18:03; a mesma rodada lê a de 24 h da véspera). Lê o Metricool e grava com `python3 kit/dados.py metrica <pasta> <rede> 1h|24h '<json>'`. Não testado: não sabemos se o Metricool atualiza em 1 h. O YouTube precisa de outra fonte (Studio).
