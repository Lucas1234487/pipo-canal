# Como refazer (2026-12-27_LF, versão 2)
roteiro_fonte.py -> gera_roteiro.py -> voz.py (cache por fala) -> edl.py + render.py video [n = refaz só o segmento n; FB=1 = fecho do Facebook] -> som.py -> mix.py pt|fb|en -> monta.sh (2 passes por segmento, retomável) -> gera_meta.py.
Marca nos capítulos: marca_capitulo.py (módulo, uso no topo) + capitulos_marca.py (cores, fundo e aro de cada capítulo). Estampa: estampa.py.
Mídia em /tmp/lf/src pelas URLs de licencas.json. Fontes OFL de github.com/google/fonts: Cormorant Garamond, Lato, Archivo, Space Grotesk, IBM Plex Mono, UnifrakturCook.
upload_fb.mp4 = mesmo corpo, com o fecho sem "curta" (REGRAS 5.2). trilha_fundo.mp3 = som sem voz, para os cortes.
