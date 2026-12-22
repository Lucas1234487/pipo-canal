# Receita de animação do PipoPop (padrão desde 22/12)

Nasceu da cena final v2 (`kit2d/cena_final_v2.py`), que o Lucas aprovou como padrão: "muito fluida a animação, muito bonita", "deu pra ver a transposição dela nas camadas". Este arquivo diz o que essa cena faz de diferente dos vídeos do motor 2D (`kit2d/render2d.py`) e o que toda cena nova tem que fazer.

## O que a cena final faz e os vídeos ainda não fazem
| | Vídeos do motor 2D hoje | Cena final v2 (padrão) |
|---|---|---|
| Corpo | sprite inteiro que desliza ou troca de pose | membros articulados: braço em 2 segmentos (ombro, cotovelo, pulso), pés que pisam em ciclo de passo |
| Movimento | posição de A para B, quase sempre linear | toda mudança com curva de aceleração (`ease_in_out`), chegada com mola curta, nunca parada seca |
| Peso | sem | pisada amassa e estica o corpo (squash e stretch de 2 a 4%), balanço do passo (bob), sombra de contato que acompanha o tamanho |
| Antecipação | sem | antes de toda ação grande o corpo se prepara: incha e treme 0,24 s antes do estouro |
| Continuidade | partes param junto com o corpo | partes que seguem depois do corpo (seda do milho, laço, braço do aceno balançando) |
| Câmera | fixa ou zoom digital no fim | câmera avança com o personagem (push-in de 7%), cenário pintado em profundidade |
| Expressão | troca de rosto por corte | piscada, sobrancelha e boca mudam ao longo do gesto; o rosto acompanha a inclinação (curva do corpo) |
| Transição | corte seco | troca de forma com estouro (clarão, grãos, riscos de velocidade) e fechamento em iris-out no rosto |
| Acabamento | chapado | película: matiz do tema, pretos levantados, vinheta leve, grão, brilho (bloom), poeirinha |
| Camadas | ordem às vezes trocada | ordem explícita: fundo, sombra, cartão, Pipo, título, legenda; grãos do estouro atrás do rosto |
| Quadros | 30 fps com poses que pulam | 30 fps com estado calculado a cada quadro (nada de pose segurada sem querer) |

## Regras para toda cena nova
1. Personagem que anda tem passo (pés alternando) e balanço; personagem parado respira (escala 1 a 2%).
2. Toda entrada, saída e mudança de pose usa curva (ease_in_out, ease_out_back só com exagero de até 1,4).
3. Ação grande = antecipação + ação + acomodação (mola que some em 0,3 s).
4. Pelo menos uma parte segue depois do corpo (cabelo, roupa, cauda, laço, braço).
5. Sombra de contato em tudo que encosta no chão, do tamanho do que está em cima.
6. A câmera se mexe pouco e com curva; nada de zoom seco.
7. Camadas declaradas antes de desenhar (REGRAS §11 e `kit/camadas.py`): o que fica na frente de quê, e nada atravessando nada.
8. Acabamento de película do tema (função `pelicula` de `kit2d/cena_final.py`) quando o estilo do vídeo pedir clima de desenho clássico.

## Onde está o código
- `kit2d/cena_final.py`: braço e pé articulados, curva do corpo e lente no rosto, película, iris-out.
- `kit2d/cena_final_v2.py`: cabeça suave com mola, antecipação e estouro em pipoca, piscadinha da charmosa, cartão do produto, legenda pela pontuação.
- Próximo passo de código (tarefa do Diretor): levar os braços articulados, o passo e a mola para os humanos e a Pipo do `render2d.py`, um por vez, com o vídeo antes e depois para o Lucas ver.
