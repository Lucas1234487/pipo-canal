# Gravidade x Pressão (o Sol)

Estado: as duas figuras do 1º portão (lâminas e magma) foram recusadas pelo Lucas, "muito genéricos". Conceito novo: o Véu e o Serafim, aprovado pelo Lucas em 24/12 ("BRUTAL, agora sim"). `sol.mp4` (25 s, laço) é o filme, à espera de OK. Nada na fila.

## O filme
1. `filme3d.py` rende as camadas do véu e das mãos (228 EXR, luzes separadas em R, G e B). Roda no Actions, branch `render-sol`, uns 15 a 25 min no lote.
2. `trilha.py PASTA` gera voz, trilha original e `legendas.json`, a partir de `falas.json`.
3. `monta.sh CAMADAS TRABALHO SAIDA.mp4` compõe em 10 pedaços (`filme.py`) e junta; pedaço pronto não é refeito. Espera o som em `/tmp/sol/som/som.wav`. Uns 20 min em 2 núcleos.
Antes, crie `/tmp/sol/prom.npy`: a borda do disco dos 72 quadros AIA 304 em 2048 px, aberta em faixa de 160x4096 (raio de 405 a 505, na escala de 1024 px).

## O Véu e o Serafim
`python3 veu.py pano` (simula o tecido, uns 3 min), depois `python3 veu.py veu 1 28 r/v_veu.exr` (e `serafim`, `pedras`) e `python3 veu_comp.py r veu.jpg`. Raiz: esculturas veladas do século XVIII; Isaías 6 e Ezequiel 1.

## Refazer um quadro
1. Malha: `git clone --depth 1 https://github.com/makehumancommunity/makehuman.git` e `MH=<clone>/makehuman/data`.
2. Dados do Sol em `SOL_DADOS` (`0304.npy`, `0171.npy`, `terra.jpg`), os mesmos de `testes/batalhas/estelar.py`.
3. `python3 cena3d.py 1 g 1 20 r/1_g.exr` (camadas `g`, `p`, `manto`; escala; amostras) e `python3 comp.py 1 r quadro.jpg`.
Precisa de bpy 5.3.1, OpenEXR, OpenCV, SciPy. Em 2 núcleos, 1 a 4 min por camada em 1080x1920.

## Arquivos
- `corpo.py`: malha, esqueleto, IK de braço, mãos, pele. `figuras.py`: lâminas, coroa de anéis, manto, crosta, braços de luz, coroa de fogo.
- `quadros_sol.py`: pose, câmera e luz de cada quadro. `cena3d.py`: render no Cycles. `comp.py`: céu, lente, ondas, choque, letras. `base2d.py`: Sol, céu e Pipo que já estavam aprovados.

## Licenças
- Corpo: malha base, esqueleto e formas do MakeHuman, CC0 1.0 (LICENSE.md, seção C, e LICENSE.ASSETS.md do repositório oficial, commit a8bc2d54, lidos em 24/12/2026). O código do MakeHuman é AGPL e não foi usado.
- Lâminas, anéis, manto, crosta, braços de luz e fogo: geometria nossa, feita por código.
- Sol: NASA/SDO e equipe AIA (304 e 171, 3/10/2024), com crédito na tela.

## Regras das figuras
Originais. Nada de silhueta preenchida por estrelas, manto com capacete, rosto triplo ou gigante de armadura celestial.
Ondas no espaço são só efeito visual: a fala não diz que o Sol as produz de forma perceptível.
