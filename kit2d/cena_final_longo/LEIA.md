# Cena final dos longos: "O balão vazio"

11 s, 1920x1080, 30 q/s, som em -14 LUFS. A Pipo é muda. Ela arranca um grão da barriga e ele estoura em coração (curtir). Sai andando e o coração e as letras vão atrás dela (seguir). Abre a boca para falar e o balão sai vazio (comentar). Insiste, incha e estoura, e o estouro abre o balão. O balão, com três milhos quicando, vira o lugar do próximo vídeo; o disco, o da inscrição.

## Qual tema para qual longo
| Longo | Tema | Por quê |
|---|---|---|
| `_L3`, 3D de papel (sábado) | `3d` | mesma câmera ortográfica, mesmos materiais, sol e montes do vídeo; trilha com as seis notas |
| `_LF`, curta cinematográfico (domingo) | `cinema` | 2.39:1, pouca cor, quase silêncio; aceita um quadro do vídeo em `fundo` |
| `_LA`, animação séria (sexta) | `serio` | dourado e escuro; troque `meio`, `luz` e `escuro` pela cor do vídeo |
| `_LD`, dark (quarta) | `cinema` com `fundo`, ou `serio` em paleta fria | não há tema próprio ainda |
| 2D chapado ou papel recortado | `papel` | colagem plana; também é a reserva rápida do `3d` |

## Gerar
```
cd kit2d/cena_final_longo      # dentro do pipo-canal
python3 final_longo.py serio                 # ou cinema, papel, 3d -> final_<tema>.mp4 e final_<tema>_som.wav
python3 final_longo.py serio --fb            # Facebook: sem "curte" na voz nem na tela (vira "AMOU?")
python3 final_longo.py serio --so-som        # refaz só o som do mp4 pronto, sem renderizar a imagem
python3 final_longo.py papel --quadros 0:6:12 --cols 7 --saida /tmp/folha.jpg   # só confere, 12 q/s
```
No código de um vídeo novo:
```python
import sys; sys.path.insert(0, REPO + "/kit2d/cena_final_longo")   # REPO = pasta do pipo-canal
import final_longo as F
F.monta("serio", saida="fecho.mp4", meio="#1F4A7A", luz="#8FD0FF", escuro="#050A12",
        falas=[("Se você gostou, curte.", "+6%", "-3Hz"), ("Segue o PipoPop.", "+6%", "-3Hz"),
               ("E comenta:", "+2%", "-3Hz"), ("Que céu você quer ver por aqui?", "+2%", "-3Hz")])
```
Ou `--muda '{"fundo": "quadro.jpg"}'` na linha de comando. O tempo da animação se ajusta à duração das falas.

## Parâmetros (temas.py)
| Chave | O que faz |
|---|---|
| `escuro`, `meio`, `luz`, `balao`, `clarao` | paleta e luz (o dourado das letras do `serio` é fixo) |
| `fundo` | só no `cinema`: imagem do vídeo no lugar da parede |
| `falas`, `fala_fb`, `voz` | 4 pedaços (texto, rate, pitch). A 1ª termina na palavra do pedido; manter as 4 |
| `palavras`, `palavra_fb` | as três palavras em letras (até 5, 5 e 7 letras) |
| `trilha`, `trilha_ganho`, `trilha_volume` | música própria no lugar da trilha do tema, e o volume |
| `folga_voz` | dB da voz acima do fundo em cada fala (padrão 8,8; o fundo abaixa só enquanto o narrador fala) |
| `intensidade` | 0 a 1: pulos, tremor de câmera, quantidade de pipoca |
| `grao`, `vinheta`, `brilho`, `faixa`, `passo`, `desfoque` | textura; `passo` 2 = animação em dois, como papel de verdade |
| `legendas`, `sai`, `lufs` | legenda queimada (True/False), escurecer no fim (s), volume final |

Fixos em todo tema: o "tum, pim" e o som do estouro.

## Tela final do YouTube
A partir de ~6 s o quadro está assentado; use os últimos 5 s. Áreas em pixels:
| Tema | Vídeo sugerido (16:9) | Inscrição (círculo) |
|---|---|---|
| serio, papel, 3d | centro 690,385, até 752x423 | centro 1545,262, diâmetro 336 |
| cinema | centro 744,416, até 602x338 | centro 1428,318, diâmetro 268 |

As medidas vêm da cena; conferir o encaixe no Studio na primeira vez. `monta()` devolve os tempos (`limpo` = quadro livre).

## Criar um tema novo
O roteiro, os tempos e a atuação não mudam (`atuacao.py`). O tema é um dicionário em `temas.py`:
1. Copie o tema mais próximo, dê um nome e mude cores, `fonte`, `palavras`, `falas`, `legenda` e `intensidade`. Só isso já dá um tema.
2. `letra` escolhe o acabamento de letras, balão, disco e clarão: `ouro` (metal com eco), `luz` (sóbrio) ou `papel` (recorte).
3. Cenário novo: uma função em `cenarios.py` com o nome que está em `cenario`. Recebe o tema e devolve `[(imagem BGR, 1.0)]` do mundo inteiro, com o chão passando em y=905.
4. Som novo: um ramo com o nome que está em `som`, dentro de `mixa()` em `som.py`. Use os instantes de `s.b` (`pim`, `anda`, `ombros`, `pop`, `limpo`) e deixe silêncio entre `ombros` e `forca`.
5. Confira com `--quadros 0:6:12` antes de renderizar. Em 3D, teste 6 a 8 quadros soltos.

## Tema 3d
Blender/Cycles por `bpy` (`mundo3d.py`), sem abrir programa. As poses saem a 15 q/s e a câmera corre a 30. Depois que a câmera para, só a região que mexe é renderizada.
- Cada pose fica em `/tmp/final3d/<código>/`. Se parar no meio, rode de novo o mesmo comando: continua de onde estava. Mudar `mundo3d.py`, `atuacao.py`, `pipo.py` ou o tema troca o código e recomeça.
- Custo: cerca de 17 s de núcleo por pose inteira e 7 s no fim; uns 40 min com um núcleo livre, 60 a 70 min com a máquina dividida.
- `cores3d` troca materiais, em RGB linear: `{"mesa": [0.45, 0.24, 0.13]}` deixa a mesa cor de terra. `sol` são os ângulos da luz; `amostras`, a qualidade.
- `--fb` no `3d` renderiza tudo de novo.

## Encaixar no longo
Os mp4 são h264 1080p30 com AAC 48 kHz. Para juntar, recodificar com os mesmos parâmetros do longo. A mixagem já está pronta: não normalizar a cena sozinha de novo. Passar pelos guardrails normais do canal.

## Arquivos
`pipo.py` boneco · `atuacao.py` tempo e movimento · `cenarios.py` e `temas.py` visual · `som.py` · `voz.py` edge-tts com cache · `letras.py` · `mundo3d.py` · `trilha_seis_notas.py` · `storyboard.py`
Lê do repo, sem escrever: `kit/tts.py`, `kit/pronuncia.py`, `kit2d/biblioteca.py`, `assets/`; e a marca em `marca.png`, nesta pasta. Para rodar em outro lugar: `PIPO_KIT`, `PIPO_KIT2D`, `PIPO_ASSETS`, `PIPO_MARCA`.
