# Gravidade x Pressão (o Sol)

Estado em 24/12/2026: portão com 4 quadros-chave (cenas 1, 2, 4 e 7). Falta aprovar para animar. Nada na fila.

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
