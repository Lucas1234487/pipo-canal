# Como refazer (2026-12-27_LF)
roteiro_fonte.py (fala PT, EN, pausas) -> gera_roteiro.py -> kit/tts.py -> edl.py + render.py video -> som.py -> mix.py pt|en -> codificação em 2 passes -> gera_meta.py -> mini.py.
Mídia baixada em /tmp/lf/src pelas URLs de licencas.json (fora do repositório, por tamanho). Fontes: Cormorant Garamond e Lato (OFL, github.com/google/fonts).
Não usar kit/compose.py: a mixagem é própria (silêncios marcados em som.py). trilha_fundo.mp3 = trilha e ambientes sem voz, para os cortes.
