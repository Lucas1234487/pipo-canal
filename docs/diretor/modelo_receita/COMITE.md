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
Regra em `../ecossistema/REGRAS.md` §14. O número do corte e o que esperar dele saem de `codigo/pc/corte.py` (partes 0 a 3, ainda não rodado).

Estimativa feita a partir da tabela acima (49,2% nos 2,13% do topo), trocando a proporção das mesas (1 em 6) pela real (1 em 73): passa perto de 1 ideia em cada 75, e uns 6% das aprovadas estourariam, contra 1,4% sem filtro. Provavelmente menos que isso, porque as mesas não têm vídeos entre 3 e 10 vezes o costume. Nada disso foi testado nos nossos vídeos.
