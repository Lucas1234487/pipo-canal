"""Estilos visuais do PipoPop (docs/sistema/10_ESTILOS_VISUAIS.md, plano em orion-video/ESTILOS_LOTE.md).

Uso: cenas.json com "estilo": "<id>" no topo. Sem a chave (ou "pipopop") nada muda: episodios antigos renderizam igual.

CONTRATO de kit2d/estilos/<id>.py (copie papel_recortado.py como exemplo):
  PALETA          lista de cores "#RRGGBB"
  FONTE           (familia, peso) do titulo/rotulos do estilo
  fundo(ctx, t, cena)             desenha o fundo (tela W x H, coordenadas do mundo) LIGADO a cena["lugar"] e a fala
  pos_camada(ctx, t, camada, cena=None)
                  camada "fundo"          = depois do fundo (textura, vinheta, luz)
                  camada "personagem"     = ANTES dos personagens (sombra de contato, mancha de luz no chao). NUNCA desenhe por cima da Pipo:
                                            ela e sempre o mesmo modelo (forma, cor e traco nao mudam).
                  camada "primeiro_plano" = DEPOIS dos personagens (frente do cenario: mesa, grama, borda de papel...), substitui a "frente" da casa
  TRILHA          "procedural:ambiente_<nome>" (kit/sfx_procedural.py AMBIENTES) ou caminho em assets/musica (so CC0 registrado)
  SFX             dict evento -> "procedural:<nome>" ou caminho em assets/sfx. Os eventos viram apelidos de som no cenas.json
  ACESSORIO_PIPO  nome (kit2d/estilos/acessorios.py) usado quando o elemento pipo nao traz "acessorio"
  OBJETOS         (opcional) dict tipo -> fn(ctx, st, t, pal, seed): objetos desenhados do estilo, registrados como tipos de elemento
  BASE_SOMBRA     (opcional) dict tipo -> (y_dos_pes, meia_largura) para a sombra de contato automatica dos OBJETOS
  PREVIA          (opcional) {"lugar", "objeto": {elemento}, "pipo": {...}} usado por previa.gerar_previa
Regras de 08 sec.2: nada flutua, sombra em tudo, fundo ligado ao lugar, objeto reconhecivel, escala coerente.
"""
import importlib, os, sys

_AQUI = os.path.dirname(os.path.abspath(__file__))
IDS_SEM_MODULO = ("pipopop", None, "")
_ok = {}


def carregar(id):
    """Devolve o modulo do estilo (ou None para pipopop / sem estilo). Registra OBJETOS em biblioteca.DESENHOS."""
    if id in IDS_SEM_MODULO:
        return None
    if id in _ok:
        return _ok[id]
    try:
        mod = importlib.import_module(f"estilos.{id}")
    except ModuleNotFoundError as e:
        if e.name == f"estilos.{id}":
            raise SystemExit(f"estilo '{id}' nao existe em kit2d/estilos/. Veja estilos.json (implementado: true)")
        raise
    for k in ("PALETA", "FONTE", "fundo", "pos_camada", "TRILHA", "SFX", "ACESSORIO_PIPO"):
        if not hasattr(mod, k):
            raise SystemExit(f"estilo '{id}': falta {k} (contrato em kit2d/estilos/__init__.py)")
    import biblioteca as B
    for tipo, fn in getattr(mod, "OBJETOS", {}).items():
        B.DESENHOS[tipo] = fn
    _ok[id] = mod
    return mod
