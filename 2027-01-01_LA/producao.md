# Como refazer e como retomar (2027-01-01_LA)
Estado em 25/12/2026: roteiro, lista de acervo e shorts. O longo NÃO foi montado: espera o Lucas aprovar os shorts.

## Ordem
roteiro_fonte.py (única fonte do texto) -> gera_roteiro.py -> voz.py -> curto.py <tapa|palavra|jano> corpo -> som -> final -> gera_meta.py.
- `python3 curto.py tapa tudo` faz corpo, som e final. `audio` troca só o som de um vídeo pronto.
- Temporários em /tmp/la01: voz por linha em cache_voz, tempos em work/timing.json, corpo em <nome>/corpo.mkv. Se o corpo.mkv existe, não renderize de novo: rode `final`.
- Imagens do Jano em /tmp/la01/src: den3.jpg (Art Institute 1920.778, IIIF com 3000 px de largura) e pir_g.jpg (The Met, objeto 365361, imagem original). Páginas em ../2027-01-04_K2/licencas.json.

## Motores
- relevo.py: muralha. Cada peça é um mapa de altura que se move por baixo dos tijolos; luz, sombra e brilho recalculados em todo quadro. Cena em tapa.py.
- papel.py: recortes com altura, sombra e paralaxe. Cenas em palavra.py e jano.py.
- Ver quadros parados: `python3 tapa.py folha 0,0.33,5.3 0.3 3` (sai em /tmp/la01/folha_tapa.jpg).
- Uns 0,35 s por quadro em 2 núcleos; os mapas do começo levam perto de 1 minuto.

## Falta para o longo
1. OK do Lucas nos 3 shorts.
2. Versão 16:9 dos 3 trechos: as cenas são em 9:16. Na muralha a parede já é larga; papel e colagem precisam de fundo mais largo.
3. Acervo: abrir a página de cada item de acervo.md, baixar, gravar licencas.json. Faltam Wesley e um relevo romano de sacrifício.
4. Segunda fonte dos fatos 14, 16 e 17 (fatos.md).
5. Trilha própria do longo, encerramento "balão vazio" tema papel, 3 capas diferentes, faixa EN, capítulos.
6. Duração medida só pela voz: 491 s (8 min 11 s) já com os cartões de capítulo.
