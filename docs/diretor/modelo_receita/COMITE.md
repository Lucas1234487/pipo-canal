# Voto de vários modelos e nota de corte (02/01/2027)

Pedido do Lucas: aprovar um vídeo só quando X modelos diferentes concordam. Depois do resultado: "Usa a nota de corte alta" (`../pedidos_lucas/2027-01-02_nota_de_corte.md`).

## O voto não ganhou da mistura
`codigo/pc/comite.py`, rodado no PC dele em 02/01, partes 0 a 3: 7.411 mesas de 6 vídeos (1 estourou; no chute, 16,7%). A mistura de hoje acerta 65,9% entre dois vídeos.

Comparação justa: o voto aprova N vídeos e a mistura aprova os N de maior nota.

| Comitê e jeito de aprovar | Aprovados por 100 mesas | Estoura entre os aprovados: voto | mistura |
|---|---|---|---|
| os 7, 1º lugar, 2 votos | 154,7 | 28,8% | 28,9% |
| os 7, 1º lugar, 4 votos | 81,9 | 34,5% | 35,0% |
| os 7, 1º lugar, 7 votos | 12,8 | 42,5% | 49,2% |
| um por assunto (11), 1º lugar, 5 votos | 36,2 | 33,3% | 42,6% |

- Em nenhuma das linhas o voto ganhou (no máximo empatou). A parte 4 não foi olhada de novo.
- Os 7 erram juntos: quando um erra o 1º lugar, outro também erra em 84% das vezes (por acaso seriam 70%), e os 7 erram ao mesmo tempo em 40% das mesas (por acaso, 8%).
- Um modelo por assunto erra de forma mais independente (80% contra 78%), mas cada um sozinho é fraco (52% a 61%).
- Imagem e som não entraram: não achei base pública com o vídeo e o resultado dele no canal.

## Nota de corte
Regra em `../ecossistema/REGRAS.md` §14. Medida com `codigo/pc/corte.py` no PC dele em 02/01 (partes 0 a 3; o corte tirado de 3 partes e medido na 4ª). Corte: **2,319** (entre 2,303 e 2,351 nas 4 partes). Passam 2,15% dos vídeos.

| | Estoura nas mesas (1 em 6) | Na proporção real (1 em 73) | Passa 1 ideia a cada |
|---|---|---|---|
| Todos os canais | 49,4% | uns 6,4% | 73 |
| Canal do nosso tamanho | 53,1% | uns 7,3% | 84 |

Por parte: 47,7%, 48,6%, 51,4% e 49,7%. A proporção real é uma conta a partir das mesas, e as mesas não têm vídeos entre 3 e 10 vezes o costume, então o número de verdade tende a ser menor.

Nos nossos vídeos (`dados/tabela_videos.csv`, até 01/01), nenhum chegou a estouro (10 vezes o costume e 10 mil views). Então testar a nota neles não mostra se ela acha estouro; só se ela põe na frente os que tiveram mais views.
