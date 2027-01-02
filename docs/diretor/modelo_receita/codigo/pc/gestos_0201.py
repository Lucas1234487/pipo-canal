# -*- coding: utf-8 -*-
"""Gestos (02/01): vídeo que pede para a pessoa fazer uma coisa (pausa, print, toca na tela...) vai melhor que os outros do MESMO canal?
Só estudo, na base pública TikTok 1M que já está no PC (CC BY-NC 4.0). Não baixa, não instala, não apaga e não envia nada.

USO:    python gestos_0201.py          (uns minutos; para sozinho aos 15)
SAÍDA:  até 25 linhas na tela, para copiar e colar. Em $HOME/pipo_ml: gestos_0201.md (a mesma coisa e a tabela inteira)
        e gestos_0201_exemplos.md (12 textos por gesto, para conferir no olho).

================ REGRA, ESCRITA ANTES DE RODAR NA BASE REAL (02/01/2027) ================
 1. Canais divididos como sempre: md5(id do autor) % 5. Usa as partes 0 a 3. A parte 4 é a prova trancada: nenhuma conta a usa.
 2. Gesto = o TEXTO (tela ou legenda) manda a pessoa fazer. "Eu pausei", "não pause" e "o print" não contam. Pedido só falado não aparece
    aqui, então parte dos "sem gesto" pode ter gesto: isso encolhe o efeito, não inventa. Vídeo com dois gestos só entra na linha
    "qualquer gesto", para um não levar a fama do outro.
 3. Par: cada vídeo com gesto contra até 20 vídeos sem gesto nenhum do MESMO canal: os 10 mais próximos antes e os 10 mais próximos depois,
    a no máximo 45 dias e com duração até 1,5 vez maior ou menor (metade de cada lado, para canal que cresce não enganar). Precisa de 5 pares ou sai. Desconta tamanho do texto (sem contar o pedido), ter texto na tela e duração.
 4. Seis medidas aos 14 dias: views (média em log); estouro (10 vezes ou mais a mediana dos 20 vídeos anteriores do canal, com mediana de 100
    ou mais); curtida, comentário, envio e salvo por mil views (só vídeo com 1.000 views ou mais, dos dois lados, contra o costume do canal).
 5. Canal com n vídeos do gesto pesa n/(n+7): quem pede sempre não manda sozinho no resultado. Margem: 2.000 reamostragens de canais.
 6. Gente mínima: 60 vídeos em 30 canais, e 5 canais em cada parte. Estouro: 8 ou mais esperados. Menos que isso = "pouca gente", que não é "não funciona".
 7. PASSA só se cumprir tudo: Benjamini-Hochberg a 5% entre TODOS os testes juntos; margem de 95% sem pegar 1,00x; efeito de 5% ou mais;
    mesmo sentido nas 4 partes.
 8. Placebos na mesma conta: 5 sorteios de rótulo falso dentro do canal, e o vídeo sem gesto logo ANTES do que tem gesto.
    Aviso de régua suspeita se: 2 ou mais dos 5 sorteios tiverem algo que passa na regra 7 (por acaso, 1 rodada em 45); ou mais de 12% dos
    testes sorteados fora da margem de 95%; ou o vídeo de antes passar na regra 7 (aí o efeito pode ser da fase do canal, não do pedido).
 9. "Toque duplo" é pedir curtida e "liga o som" é aviso comum: ficam separados e não entram no "qualquer gesto". "Fecha os olhos" também.
=========================================================================================="""
import os, sys, re, glob, math, time, pickle, hashlib, threading, unicodedata, warnings
import numpy as np

warnings.filterwarnings('ignore')
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception: pass

RAIZ = os.environ.get('PIPO_ML') or os.path.join(os.path.expanduser('~'), 'pipo_ml')   # igual aos outros programas
CASA = os.path.join(RAIZ, 'estouro')
NOME = 'gestos_0201'
cam = lambda *p: os.path.join(CASA, *p)
D0 = np.datetime64('2024-06-01')
MED = ('play_count', 'like_count', 'comment_count', 'share_count', 'collect_count')
T0 = time.time(); LIMITE = 15 * 60
JANELA, RAZAO, LADO, MINP = 45 * 86400, math.log(1.5) + 1e-9, 10, 5
MINV, MINC, MINPARTE, MINESP, MINEF, PESO = 60, 30, 5, 8, math.log(1.05), 7
MEDIDAS = ['views', 'estouro', 'curtida', 'comentário', 'envio', 'salvo']
CLASSE = [0, 1, 2, 2, 2, 2]      # quais vídeos valem para cada medida


class Acabou(Exception): pass
def relogio(folga=40):
    if time.time() - T0 > LIMITE - folga: raise Acabou()
def diz(*a): print(time.strftime('%H:%M:%S'), *a, flush=True)
def num(x, d=2): return f'{x:.{d}f}'.replace('.', ',')
def mil(n): return f'{int(n):,}'.replace(',', '.')
def grava_txt(p, t):
    with open(p + '.t', 'w', encoding='utf-8', newline='\n') as f: f.write(t)
    os.replace(p + '.t', p)


# ------------------------------------------------------------------ os pedidos (texto em minúsculas, sem acento, sem hashtag)
YO, TH = r"(?:your|ur|the|this)", r"(?:the|this|that|your|ur|my)"
CEL = r"(?:phone|cellphone|device|ipad|mobile|cell)"
GESTOS = [
 ('pausa', ('paus',), dict(
  en=[rf"pause {TH} (?:video|vid|clip|tiktok|screen|frame)", r"pause (?:it|this|here|now|quick|quickly|if|when|whenever|before|anytime|as soon|as needed)\b", r"pause (?:to|and|&|&amp;|2|\+) ?(?:read|see|find|look|check|get|guess|answer|count|solve|think|try|take|screen ?shot|write|watch|comment|spot|zoom|tell)", r"pause (?:at|on) (?:the (?:right|end|last|exact|perfect)|\d)", r"pause for (?:details|recipe|ingredients|info|full|the (?:recipe|list|details|full|ingredients|answer))", r"(?:hit|press|click|tap|smash) (?:the )?pause\b(?! on)", r"(?:try|dare you|trying|have|need|want) to pause\b", r"can (?:you|u|anyone) pause\b"],
  pt=[r"(?:pausa|pause|pausem|pausar) (?:o|esse|este|no) (?:video|momento|frame)", r"(?:pausa|pause|pausem) (?:ai|aqui|agora|quando|antes|na hora|se)\b", r"(?:pausa|pause|pausem) (?:e|pra|para) (?:le|leia|ler|ve|ver|veja|responde|responder|tenta|tentar|conta|contar|olha|olhar|procura|acha|achar|encontra|encontrar|comenta|tira|tirar|adivinha|adivinhar|pensa|pensar|me conta|conseguir)\b", r"(?:da|de|deem|dar) (?:um )?pause\b", r"(?:aperta|aperte|apertem) (?:o )?pause\b", r"(?:tenta|tente|tentem|consegue) pausar"],
  es=[r"(?:pausa|pausen|pausar|pause) (?:el|este) (?:video|momento)", r"pausa(?:lo|le)\b", r"(?:dale|ponle|pon|pongan|ponganle|denle) (?:a la |a )?pausa", r"pausa (?:y|para) (?:lee|leer|mira|mirar|ver|busca|encuentra|encontrar|dime|responde|cuenta|comenta)", r"(?:intenta|intenten|trata de|puedes) pausar"])),
 ('print', ('screen', 'print', 'captur', 'pantallaz'), dict(
  en=[r"(?:take|grab|get|snap)(?: a| your| one)?(?: quick)? screen ?shots?\b(?! of (?:my|me|his|her))", r"screen ?shot (?:this|it|that|to|and|&|the|your|ur|for|now|when|at|if|before|2|or|here)\b", r"(?:try|dare you|want|need|can you|can u)(?: to)? screen ?shot\b"],
  pt=[r"(?:tira|tire|tirem|tirar|bate|bata|faz|faca)(?: um| o| logo| ja| seu)? prints?\b", r"da (?:um |o )?print\b", r"de um print\b", r"(?:printa|printe|printem|printar)\b"],
  es=[r"(?:toma|tomale|tomen|tomenle|haz|hazle|hagan|haganle|saca|sacale|saquen|saquenle)(?: un| una| el)?(?: captura| screenshot| screen| pantallazo)s?\b", r"captura (?:la |esta |tu |de )?pantalla (?:y|para|ahora|si)\b", r"capturalo\b"])),
 ('toca na tela', ('tap', 'touch', 'poke', 'press', 'click', 'boop', 'finger', 'dedo', 'tela', 'pantalla', 'thumb'), dict(
  en=[rf"(?:(?<!double )(?<!double-)tap|touch|poke|press|click|boop)(?: on)?(?: {YO})? ?(?:phone )?(?:screen|display)\b(?! (?:twice|two|2|\d+ times|and hold|to like))", r"(?:tap|touch|poke|press)(?: on)? (?:the|this) (?:\w+ )?(?:circle|dot|square|triangle)\b", r"(?:put|place|keep) (?:your|ur|a) (?:finger|thumb)s? (?:here|on|over|in the|at the)\b", r"(?:put|place) (?:your|ur) (?:hand|palm)s? on (?:the|your|ur|this) (?:screen|phone|circle|dot)", r"follow (?:the|this) (?:\w+ )?\w+ with (?:your|ur) finger"],
  pt=[r"(?:toca|toque|toquem|clica|clique|cliquem|encosta|encoste|aperta|aperte|cutuca|cutuque|bata)(?: \w+){0,2}? (?:na|a|nesta|nessa) tela\b(?! (?:duas|2))", r"(?:coloca|coloque|poe|ponha|bota|bote|encosta|encoste|deixa|deixe|passa|passe)(?: \w+)? (?:o |seu |teu |um )+(?:dedo|polegar) (?:aqui|na|no|em|sobre|nesse|neste)"],
  es=[r"(?:toca|toque|toquen|pulsa|presiona|presionen)(?: \w+)? (?:la|tu|esta) pantalla\b(?! (?:dos|2))", r"(?:pon|ponga|pongan|coloca|pasa)(?: \w+)? (?:tu|el|un) (?:dedo|pulgar) (?:aqui|en|sobre)"])),
 ('segura', ('hold', 'long press', 'long-press', 'segur', 'manten', 'deja', 'pression', 'push'), dict(
  en=[r"(?:press|tap|touch|click|push) (?:and|&|&amp;|n|\+) hold", r"long[- ]press\b", rf"hold(?: down)?(?: on)? {YO} (?:screen|video|right side|left side)", r"hold (?:down )?(?:your|ur|a) (?:finger|thumb)s? (?:on|here|down|over|to)", r"hold (?:down )?to (?:speed|skip|fast|see|save|reveal|2x|pause)\b", r"hold down (?:the )?(?:screen|right|left|side)"],
  pt=[r"(?:aperta|aperte|toca|toque|clica|clique|pressiona|pressione) e segur[ae]", r"(?:segura|segure|segurem|pressiona|pressione)(?: \w+)? (?:na |a |o dedo na |o dedo )(?:tela|aqui)?", r"(?:mantem|mantenha) (?:o dedo|pressionad[oa])"],
  es=[r"(?:manten|mantener|mantenga|mantengan|deja|dejen) (?:pulsad|presionad|apretad)[oa]s?", r"manten(?:gan)? (?:el|tu) dedo"])),
 ('inclina ou vira o celular', ('tilt', 'phone', 'device', 'screen', 'ipad', 'celular', 'telefon', 'movil', 'tela', 'pantalla', 'cabeca', 'cabeza', ' cel'), dict(
  en=[rf"(?:tilt|rotate|flip|shake|spin|twist|wiggle|turn)(?: \w+)? (?:your|ur|the) (?:{CEL}|screen)\b(?! (?:off|on|case|number|into|down|brightness|back on))", r"tilt (?:your|ur) head", rf"(?:your|ur|the) {CEL} (?:sideways|upside down|upside-down)"],
  pt=[r"(?:inclina|incline|inclinem|vira|vire|virem|gira|gire|girem|balanca|balance|chacoalha|chacoalhe|sacode|sacuda|deita|deite|mexe|mexa|rotaciona|rotacione)(?: \w+)? (?:o |a |seu |teu |sua )+(?:celular|telefone|cel|tela|aparelho)\b", r"(?:inclina|incline|deita|deite) (?:a |sua )+cabeca"],
  es=[r"(?:inclina|inclinen|voltea|volteen|gira|giren|agita|agiten|rota|sacude|mueve|muevan)(?: \w+)? (?:tu |el |la |su )+(?:celular|telefono|movil|pantalla|cel)\b", r"inclina (?:la|tu) cabeza", r"(?:dale|denle) (?:la )?vuelta (?:a|al) (?:tu )?(?:celular|telefono|movil)"])),
 ('tampa um olho', (' eye', 'squint', 'olho', 'ojo'), dict(
  en=[r"(?:cover|close|shut)(?: up)? (?:one|1|(?:your|ur) (?:left|right|other)|the other|(?:your |ur )?left|(?:your |ur )?right) eye\b", r"squint (?:your|ur|to|and|at the|at this|at your|a little|a bit|hard)", r"cross (?:your|ur) eyes"],
  pt=[r"(?:tampa|tampe|tampem|fecha|feche|fechem|cubra|cobre) (?:um|1|o) (?:dos )?olhos?(?: esquerdo| direito)?\b", r"(?:aperta|aperte|semicerra|cerre) os olhos"],
  es=[r"(?:tapa|tapate|tapen|cierra|cierren|cubre|cubrete) (?:un|1|el) ojo(?: izquierdo| derecho)?\b", r"(?:entrecierra|entrecierren) los ojos"])),
 ('encara o ponto', ('stare', 'focus', 'look at', 'encar', 'olh', 'foca', 'foque', 'mira', 'miren', 'fija', 'fijen'), dict(
  en=[r"(?:stare|focus|look)(?: \w+)? (?:at|on|in) (?:the|this) (?:\w+ ){0,2}?(?:dot|center|centre|middle|circle|plus sign)\b"],
  pt=[r"(?:encara|encare|encarem|foca|foque|foquem|olha|olhe|olhem|fixa|fixe)(?: \w+){0,2}? (?:no|o|pro|para o|nesse|neste) (?:ponto|pontinho|centro|circulo|x|meio da)\b(?! (?:de|do|final|turistico))"],
  es=[r"(?:mira|miren|fija|fijen|enfoca|enfocate|concentrate)(?: \w+){0,2}? (?:al|el|en el|este) (?:punto|puntito|centro|circulo|medio)\b"])),
 ('volta o vídeo', ('watch', 'replay', 'rewind', 'go back', 'look', 'volt', 'vuelv', 'regres', 'retroced', 'rebobin', 'de novo', 'novamente', 'vezes', 'outra vez', 'otra vez', 'de nuevo', 'veces'), dict(
  en=[r"(?:re-?watch|replay|rewind) (?:it|this|the|to|and|if|that|until)\b", r"go back (?:and|to) (?:watch|look|see|check|count|listen|read|the (?:start|beginning))\b", r"(?:watch|play|look)(?: (?:it|this|that|the video|this video|the vid|closely))? (?:again|twice|back and|(?:\d+|two|three|a few) times|over again|a second time)\b", r"watch (?:it |this )?(?:backwards|in reverse)"],
  pt=[r"(?:volta|volte|voltem|rebobina|rebobine|retorna) (?:o |esse |este )?(?:video|\d+ segundos|uns segundos|no (?:inicio|comeco)|pro (?:inicio|comeco))", r"volt[ae] e (?:assiste|assista|ve|veja|olha|olhe|repara|repare)", r"(?:assiste|assista|assistam|ve|veja|vejam|olha|olhe|ouve|ouca|escuta|escute)(?: o video| esse video| isso)? (?:de novo|novamente|outra vez|(?:duas|2|tres|3) vezes)\b"],
  es=[r"(?:vuelve|vuelvan|vuelva) a (?:verlo|mirarlo|escucharlo|reproducirlo|(?:ver|mirar) (?:el|este) video|mirar bien)\b", r"(?:regresa|regresen|regresale|retrocede|retrocedan|rebobina|devuelve)(?: el| al)? (?:video|inicio|principio|\d+)", r"(?:mira|miralo|mirenlo|velo|veanlo|escuchalo|mira el video|ve el video)(?: \w+)? (?:otra vez|de nuevo|(?:dos|2|tres|3) veces)\b"])),
 ('aproxima ou dá zoom', ('zoom', 'phone', 'screen', 'celular', 'telefon', 'movil', 'tela', 'pantalla', ' cel'), dict(
  en=[r"zoom (?:in|out)\b(?! (?:call|meeting))", rf"(?:bring|move|hold|pull)(?: \w+)? (?:your|ur|the) (?:{CEL}|screen|face) (?:\w+ ){{0,3}}?(?:close|closer|away|far|farther|further|back|near|up|to your|against)\b", rf"(?:put|place|set) (?:your|ur) {CEL} (?:on the (?:floor|table|ground)|flat|against|close|next to|in front|to your)", rf"(?:come|get|move|lean|step|look)(?: in)? (?:closer|back|away|near|close)(?: \w+)? (?:to|from|at) (?:the|your|ur) (?:screen|{CEL})"],
  pt=[r"(?:da|de|deem|dar) (?:um )?zoom\b", r"(?:aproxima|aproxime|aproximem|afasta|afaste|afastem) (?:o |a |seu |teu |sua )*(?:celular|telefone|cel|tela|rosto)\b", r"(?:chega|chegue|vem|venha) (?:mais )?perto da tela", r"(?:coloca|coloque|segura|segure|leva|leve|poe|ponha) (?:o |seu |teu |a |sua )+(?:celular|telefone|cel|rosto|mao) (?:\w+ ){0,2}?(?:perto|longe|na tela|da tela|no chao|na mesa|do rosto|do olho)"],
  es=[r"(?:haz|hazle|hagan|haganle|dale|denle) (?:un )?zoom\b", r"(?:acerca|acercate|acerquen|aleja|alejate|alejen)(?: \w+)?(?: a| de)? (?:el |tu |la |del )*(?:celular|telefono|movil|pantalla|cel)\b"])),
 ('mexe no brilho', ('bright', 'brilho', 'brillo'), dict(
  en=[r"(?:turn|put|crank|set)(?: \w+)? (?:your |ur |the )?(?:(?:screen|phone) )?brightness", r"brightness (?:up|all the way|to (?:full|max|100)|on full|on max)", r"full brightness"],
  pt=[r"(?:aumenta|aumente|aumentem|sobe|suba|coloca|coloque|bota|bote|abaixa|abaixe|diminui|diminua) (?:o |seu |teu )*brilho", r"brilho (?:no maximo|no talo|da tela)"],
  es=[r"(?:sube|subele|suban|subanle|baja|bajale|pon|ponle)(?: \w+)? (?:el |tu |al )*brillo", r"brillo (?:al maximo|a tope)"])),
 # os três de baixo ficam fora do "qualquer gesto"
 ('fecha os olhos', (' eyes', 'olhos', 'ojos'), dict(
  en=[r"(?:close|shut) (?:your|ur) eyes\b(?! to)"], pt=[r"(?:fecha|feche|fechem) (?:os |seus |teus )+olhos\b"], es=[r"(?:cierra|cierren) (?:los|tus|sus) ojos\b"])),
 ('liga o som', ('sound', 'volume', 'volumen', 'mute', 'audio', 'som', 'fone', 'phones', 'earbuds', 'airpods', 'sonido', 'audifono', 'auricular'), dict(
  en=[r"sound (?:on|up)\b(?! (?:this|the|my|tiktok|it|a|here|your|that|his|her|youtube|spotify|repeat|point|loop|all|everything|every))", r"(?:turn|put|switch|have|keep|leave|crank)(?: \w+)? (?:your |ur |the )?(?:sound|volume|audio) (?:on|up|all)\b", r"turn (?:on|up) (?:your |ur |the )?(?:sound|volume|audio)\b", r"volume (?:up|on|all the way)\b", r"unmute\b", r"(?:watch|listen|play|better|best)(?: \w+)? with (?:the |your )?(?:sound|headphones|volume|earphones|audio)\b", r"(?:wear|use|put on|grab|plug in|put in) (?:your |ur |some )?(?:headphones|earphones|earbuds|airpods)\b"],
  pt=[r"(?:liga|ligue|liguem|ativa|ative|ativem|aumenta|aumente|aumentem|sobe|suba) (?:ai )?(?:o |seu |teu )*(?:som|volume|audio)\b(?! (?:dj|do carro|da festa))", r"som (?:ligado|ativado)\b", r"(?:coloca|coloque|usa|use|usem|bota|bote|poe|ponha)(?: o| os| seu| seus| um)? fones?\b", r"(?:ouca|ouve|escuta|escute|assista|assiste|veja)(?: \w+)? (?:com|de) (?:o )?(?:fone|som)\b"],
  es=[r"(?:sube|suban|subele|subanle|suba|activa|activen|prende|enciende|pon|ponle|aumenta)(?: al| el| tu)? (?:volumen|sonido|audio)\b", r"(?:usa|usen|ponte|pon|ponganse)(?: \w+)? (?:audifonos|auriculares)\b", r"(?:mira|miralo|escucha|escuchalo|velo|ver|mejor)(?: \w+)? con (?:sonido|volumen|audifonos|auriculares|audio)\b", r"volumen (?:alto|al maximo|arriba)\b"])),
 ('toque duplo (curtida)', ('double', 'doble', 'duas vezes', 'dois toques', 'duplo', 'twice'), dict(
  en=[r"double[- ]?(?:tap|click)", r"tap (?:the screen |it )?twice"], pt=[r"(?:toca|toque|clica|clique)(?: na tela)? (?:duas|2) vezes", r"(?:da |de )?dois (?:toques|cliques) na tela", r"toque duplo"], es=[r"doble (?:tap|toque|clic|click)", r"toca (?:la pantalla )?(?:dos|2) veces"])),
]
NOMES = [g[0] for g in GESTOS]; NA_TELA = list(range(10)); TODOS = 'qualquer gesto (os 10 primeiros)'
RX = [(pr, [(lg, re.compile(r"(?<![\w'])(?:" + '|'.join(f'(?:{x})' for x in L) + ')')) for lg, L in d.items()]) for _, pr, d in GESTOS]
OUTRO = re.compile(r"(?<![\w'])(?:(?:i|i'?ve|i'?ll|i'?d|we|he|she|they|me|let|don'?t|never|not|without|eu|ele|ela|eles|yo|ella|ellos|nao|nunca|sem|sin)(?: [\w']+){0,2}|(?:when|quando|cuando)(?: [\w']+){1,2}) $")      # alguém conta que fez, ou pede para NÃO fazer
COISA = re.compile(r"(?<![\w'])(?:an?|the|my|her|his|their|this|that|new|o|um|uma|meu|minha|un|una|la|mi|camera|slow|original) $")      # "a screenshot", "o print": coisa, não pedido
AOVIVO = re.compile(r"\b(?:live|lives|en vivo|ao vivo|directo)\b")
LINK = re.compile(r'https?://\S+'); SEMANA = re.compile(r"\b(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday|segunda|terca|quarta|quinta|sexta|sabado|domingo|lunes|martes|miercoles|jueves|viernes)\b")


def limpa(t):
    """minúsculas, sem acento, sem link, sem hashtag, @fulano vira @. A quebra de linha fica"""
    if not t: return ''
    t = LINK.sub(' ', t)
    if not t.isascii(): t = ''.join(x for x in unicodedata.normalize('NFKD', t.replace('’', "'").replace('‘', "'")) if not unicodedata.combining(x))
    t = re.sub(r'@[\w.]+', '@', re.sub(r'#\S+', ' ', t)); return re.sub(r'[ \t\r\f\v]+', ' ', t.lower()).strip()


def pedidos(t):
    """{gesto: (início, fim, língua)} dos pedidos feitos neste texto já limpo"""
    R = {}; u = t.replace('\n', ' ')      # mesmo tamanho: o pedido pode atravessar a linha, quem fala não
    for j, (pr, L) in enumerate(RX):
        if not any(p in u for p in pr): continue
        for lg, rx in L:
            for m in rx.finditer(u):
                a = t[max(0, m.start() - 45):m.start()]
                if OUTRO.search(a) or COISA.search(a): continue
                R[j] = (m.start(), m.end(), lg); break
            if j in R: break
    if 2 in R and AOVIVO.search(u): del R[2]      # "toca na tela" em ao vivo é pedir curtida
    return R


# ------------------------------------------------------------------ leitura da base (mesmos arquivos e mesmo jeito do laboratorio_0201.py)
PRECISA = ['chave.npz', 'seg_dia.npz', 'alvo.npz', *[m + '.npy' for m in MED]]


def confere_base():
    if not os.path.isdir(CASA): raise SystemExit(f'Não achei a pasta da base: {CASA}\nSe ela fica em outro lugar, defina PIPO_ML antes de rodar.')
    falta = [f for f in PRECISA + ['txt.pkl'] if not os.path.exists(cam(f))]
    if not falta: return
    diz('faltam tabelas prontas:', ', '.join(falta)); par = [cam(f + '.parquet') for f in ('videos', 'engagement_daily', 'creator_daily')]
    if not all(os.path.exists(p) and os.path.getsize(p) > 1000 for p in par): raise SystemExit('E a base baixada (parquet) também não está completa. Rode antes a tarefa f01_base da fila.')
    aqui = os.path.dirname(os.path.abspath(__file__))
    for d in [aqui, os.path.join(RAIZ, 'repo', 'docs', 'diretor', 'modelo_receita', 'codigo', 'pc')] + [os.path.dirname(p) for p in glob.glob(os.path.join(RAIZ, '*', 'docs', 'diretor', 'modelo_receita', 'codigo', 'pc', 'estouro_base.py'))]:
        if os.path.exists(os.path.join(d, 'estouro_base.py')):
            diz('refazendo com', os.path.join(d, 'estouro_base.py'), '(uns minutos, só desta vez)'); sys.path.insert(0, d); import estouro_base as E
            E.passo_tabelas(); E.passo_alvo(); E.passo_textos(); return
    raise SystemExit('E não achei o estouro_base.py para refazer. Copie este programa para a pasta codigo/pc do repositório e rode de lá.')


class Dados:
    """Só as linhas das partes 0 a 3, em ordem de canal e data"""
    def __init__(s):
        A = np.load(cam('alvo.npz')); fold = A['fold']; s.i = i = np.where((fold >= 0) & (fold < 4))[0]; N = len(fold)
        s.fold = fold[i].astype(np.int8); s.fin = A['fin'][i].astype(np.float64); s.b = A['b'][i].astype(np.float64)
        Z = np.load(cam('chave.npz')); au = Z['au'][i]; ct = Z['ct'][i]; s.du = np.nan_to_num(Z['du'][i].astype(np.float64))
        if len(Z['au']) != N: raise SystemExit('alvo.npz e chave.npz têm tamanhos diferentes: a base foi refeita pela metade.')
        u, s.can = np.unique(au, return_inverse=True); s.nc = len(u); s.seg = ct.astype('datetime64[s]').astype(np.int64); s.ini = np.r_[0, np.where(np.diff(s.can))[0] + 1, len(i)]
        if (np.diff(s.can) < 0).any(): raise SystemExit('A base não está em ordem de canal.')
        s.fc = s.fold[s.ini[:-1]]
        for k in range(0, s.nc, max(1, s.nc // 50)):   # a divisão gravada é mesmo a de sempre?
            if int(hashlib.md5(str(int(u[k])).encode()).hexdigest(), 16) % 5 != s.fc[k]: raise SystemExit('A divisão de canais gravada não é a de sempre. Paro por segurança.')
        diz(f'base: {mil(len(i))} vídeos de {mil(s.nc)} canais (partes 0 a 3; a parte 4 não entra)')
        D, ST, _ = pickle.load(open(cam('txt.pkl'), 'rb'))
        if len(D) != N: raise SystemExit('txt.pkl é de outra base.')
        s.D, s.ST = D[i], ST[i]; del D, ST, _; diz('textos abertos')
    def med(s, nome, dia):
        return np.maximum(np.asarray(np.load(cam(nome + '.npy'), mmap_mode='r')[s.i, dia]), 0).astype(np.float64)


# ------------------------------------------------------------------ contas
def p_t(t, gl):
    """p dos dois lados de um t com gl graus de liberdade (aproximação de Wallace)"""
    if not np.isfinite(t): return 1.
    gl = max(gl, 1); return math.erfc((8 * gl + 1) / (8 * gl + 3) * math.sqrt(gl * math.log1p(t * t / gl)) / math.sqrt(2))


def bh(ps):
    ps = np.asarray(ps, float); o = np.argsort(ps); q = ps[o] * len(ps) / np.arange(1, len(ps) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]; r = np.empty_like(q); r[o] = np.minimum(q, 1); return r


def dentro(M, c, nc):
    """tira a média do canal de cada coluna"""
    n = np.maximum(np.bincount(c, minlength=nc), 1); return np.column_stack([M[:, j] - (np.bincount(c, M[:, j], minlength=nc) / n)[c] for j in range(M.shape[1])])


class Conta:
    def __init__(s, d, Y, X, livre):
        """Y: 6 medidas (NaN = não vale). X: o que se desconta. livre: vídeos sem gesto nenhum, os que servem de par"""
        s.d, s.Y, s.X, s.ldu = d, Y, X, np.log(d.du + 1); s.ok = [livre & np.isfinite(Y[:, CLASSE.index(k)]) for k in range(3)]
        s.B = np.zeros((4, 6, X.shape[1]))      # quanto cada medida muda com o tamanho do texto etc., só entre vídeos sem gesto, parte por parte
        for f in range(4):
            for j in range(6):
                q = np.where(s.ok[CLASSE[j]] & (d.fold == f))[0]
                if len(q) < 200: continue
                x = dentro(X[q], d.can[q], d.nc); y = dentro(Y[q, j:j + 1], d.can[q], d.nc)[:, 0]; s.B[f, j] = np.linalg.solve(x.T @ x + 1e-6 * len(q) * np.eye(x.shape[1]), x.T @ y)
        s.guarda = {}
    def pares(s, ix, nome=''):
        """o que cada vídeo de ix teria feito se fosse como os pares dele"""
        d = s.d; E = np.full((len(ix), 6), np.nan); t = time.time()
        for k in range(3):
            J = [j for j in range(6) if CLASSE[j] == k]; ant = -1
            for a, i in enumerate(ix):
                if a % 2000 == 0:
                    relogio()
                    if time.time() - t > 20: diz(f'   {nome}: medida {k + 1} de 3, vídeo {mil(a)} de {mil(len(ix))}'); t = time.time()
                if not np.isfinite(s.Y[i, J[0]]): continue
                c = d.can[i]
                if c != ant: w = d.ini[c] + np.where(s.ok[k][d.ini[c]:d.ini[c + 1]])[0]; tw = d.seg[w]; lw = s.ldu[w]; ant = c
                x, z = np.searchsorted(tw, (d.seg[i] - JANELA, d.seg[i] + JANELA + 1))
                m = np.where((np.abs(lw[x:z] - s.ldu[i]) <= RAZAO) & (w[x:z] != i))[0] + x
                if len(m) < MINP: continue
                h = np.searchsorted(w[m], i); m = m[max(h - LADO, 0):h + LADO]      # os 10 de antes e os 10 de depois
                p = w[m]; E[a, J] = s.Y[p][:, J].mean(0) + s.B[d.fold[i], J] @ (s.X[i] - s.X[p].mean(0))
        return E
    def mede(s, ix, E, j, rng=None):
        """um teste: gesto x medida. Devolve efeito em log, p, margem e sentido por parte"""
        d = s.d; y, e = s.Y[ix, j], E[:, j]; k = np.isfinite(y) & np.isfinite(e); ix, y, e = ix[k], y[k], e[k]; c = d.can[ix]; u, v = np.unique(c, return_inverse=True); G = len(u); R = dict(n=len(ix), canais=G, ok=False, porque='pouca gente')
        if len(ix) < MINV or G < MINC: return R
        f = d.fc[u]
        if min(np.bincount(f, minlength=4)) < MINPARTE: return R
        n = np.bincount(v); W = n / (n + PESO); o = np.bincount(v, y) / n; q = np.bincount(v, e) / n; razao = j > 0      # views: diferença de logs; o resto: observado / esperado
        if j == 1:
            R['vistos'], R['esperados'] = float(y.sum()), float(e.sum())
            if e.sum() < MINESP: R['porque'] = 'poucos estouros'; return R
        def ef(w):
            if not razao: return (w @ (o - q)) / w.sum(-1)
            return np.log(np.maximum(w @ o, 1e-9) / np.maximum(w @ q, 1e-9))
        b = float(ef(W)); dd = o - q; m = (W @ dd) / W.sum(); ep = math.sqrt((W * W * (dd - m) ** 2).sum()) / W.sum() * math.sqrt(G / (G - 1)); gl = W.sum() ** 2 / (W * W).sum() - 1; R.update(ok=True, b=b, t=m / max(ep, 1e-12), p=p_t(m / max(ep, 1e-12), gl)); R['partes'] = [float(ef(W * (f == x))) for x in range(4)]
        if rng is not None: z = ef(rng.multinomial(G, np.full(G, 1 / G), 2000) * W); R['baixo'], R['alto'] = (float(x) for x in np.percentile(z, (2.5, 97.5)))
        else: R['baixo'], R['alto'] = (b - 1.96 * abs(b / max(abs(R['t']), 1e-9)), b + 1.96 * abs(b / max(abs(R['t']), 1e-9)))
        return R


def julga(T):
    """aplica a regra 7 numa família inteira de testes {(gesto, medida): resultado}"""
    K = [k for k, r in T.items() if r['ok']]
    if not K: return []
    for k, q in zip(K, bh([T[k]['p'] for k in K])):
        r = T[k]; sg = 1 if r['b'] > 0 else -1; r['q'] = float(q); r['mesmo'] = all(x * sg > 0 for x in r['partes'])
        r['passa'] = bool(q < .05 and r['baixo'] * r['alto'] > 0 and abs(r['b']) >= MINEF and r['mesmo'])
    return [k for k in K if T[k]['passa']]


def familia(C, ix, marca, rng=None, nome=''):
    """todos os gestos x todas as medidas. marca: {gesto: posições dentro de ix}"""
    E = C.pares(ix, nome); return {(g, j): C.mede(ix[m], E[m], j, rng) for g, m in marca.items() for j in range(6)}


# ------------------------------------------------------------------ programa
def vezes(r, margem=True):
    if not r['ok']: return r['porque']
    return ('*' if r.get('passa') else '') + num(math.exp(r['b'])) + 'x' + (f" ({num(math.exp(r['baixo']))} a {num(math.exp(r['alto']))})" if margem else '')


def principal():
    confere_base(); d = Dados(); n = len(d.i); rng = np.random.default_rng(207); M = np.zeros((n, len(NOMES)), bool); tam = np.zeros(n); tela = np.zeros(n, bool); natela = np.zeros(n, bool); lg = np.zeros((len(NOMES), 3), int); t = time.time()
    for k in range(n):
        a, b = limpa(d.ST[k] if isinstance(d.ST[k], str) else ''), limpa(d.D[k] if isinstance(d.D[k], str) else ''); tela[k] = bool(a); tam[k] = len(a) + len(b)
        for q, tx in ((0, a), (1, b)):
            if not tx: continue
            R = pedidos(tx)
            for g, (x, z, l) in R.items():
                if not M[k, g]: lg[g, 'en pt es'.split().index(l)] += 1
                M[k, g] = True
            if R: tam[k] -= sum(z - x for x, z, _ in R.values()); natela[k] |= q == 0
        if k % 20000 == 0:
            relogio(120)
            if time.time() - t > 20: diz(f'   lendo textos: {100 * k / n:.0f}%'); t = time.time()
    tam = np.maximum(tam, 0); algum = M.any(1); diz('textos lidos;', mil(algum.sum()), 'com algum pedido')
    # exemplos, um por canal, para conferir no olho
    L = ['# Exemplos sorteados', '', 'Trechos curtos em minúsculas e sem acento, como o programa lê. Só para conferir se o gesto é mesmo um pedido. Não publicar.', '']
    for g, nome in enumerate(NOMES):
        ix = np.where(M[:, g])[0]; ix = ix[rng.permutation(len(ix))]; _, pr = np.unique(d.can[ix], return_index=True); ix = ix[np.sort(pr)][:12]; L += [f'## {nome} ({mil(M[:, g].sum())} vídeos)', '']
        for k in ix:
            for tx in (limpa(d.ST[k] if isinstance(d.ST[k], str) else ''), limpa(d.D[k] if isinstance(d.D[k], str) else '')):
                R = pedidos(tx) if tx else {}
                if g in R: x, z, _ = R[g]; L.append('- ' + re.sub(r'\d{5,}', '#', re.sub(r'\s+', ' ', tx[max(0, x - 40):x] + '[' + tx[x:z] + ']' + tx[z:z + 40]))); break
        L.append('')
    grava_txt(os.path.join(RAIZ, NOME + '_exemplos.md'), '\n'.join(L)); del d.D, d.ST
    # medidas aos 14 dias
    V = d.med('play_count', 14); tem = np.isfinite(d.fin); Y = np.full((n, 6), np.nan); Y[tem, 0] = np.log(np.maximum(d.fin[tem], 0) + 10)
    q = tem & np.isfinite(d.b) & (d.b >= 100); Y[q, 1] = (d.fin[q] >= 10 * d.b[q]).astype(float); q = tem & (V >= 1000); nq = np.bincount(d.can[q], minlength=d.nc)
    for j, m in enumerate(MED[1:], 2):
        tx = np.minimum(d.med(m, 14)[q], V[q]) / V[q]; gl = max(tx.mean(), 1e-9); cm = (np.bincount(d.can[q], tx, minlength=d.nc) + 5 * gl) / (nq + 5); Y[q, j] = np.minimum(tx / cm[d.can[q]], 10)      # 1 = o costume do canal
    X = np.column_stack([np.log(tam + 10)] + [tam > k for k in (20, 40, 60, 80, 110, 150, 220)] + [tela, np.log(d.du + 1)] + [d.du > k for k in (7, 10, 15, 30, 60)]).astype(float); diz('medidas prontas; procurando pares no mesmo canal'); C = Conta(d, Y, X, ~algum)
    ix = np.where(algum)[0]; um = M[ix].sum(1) == 1; marca = {NOMES[g]: np.where(M[ix, g] & um)[0] for g in range(len(NOMES))}; marca[TODOS] = np.where(M[ix][:, NA_TELA].any(1))[0]
    T = familia(C, ix, marca, rng, 'pares'); P = julga(T); nt = sum(r['ok'] for r in T.values()); diz('contas prontas; agora os placebos')
    # placebos
    av = []
    try:
        livre = np.where(~algum)[0]; li = np.searchsorted(livre, d.ini); pl = {}
        for volta in range(6):
            tipo = 'sorteio' if volta else 'antes'; F = {}
            if volta > 1 and time.time() - T0 > .6 * LIMITE: break      # PC lento: fica com menos sorteios
            for g, m in marca.items():
                v = ix[m]
                if len(v) < MINV: continue
                if volta:
                    c, k = np.unique(d.can[v], return_counts=True); r = [rng.choice(livre[li[a]:li[a + 1]], min(b, li[a + 1] - li[a]), replace=False) for a, b in zip(c, k) if li[a + 1] > li[a]]; r = np.concatenate(r) if r else v[:0]
                else:
                    p = np.searchsorted(livre, v) - 1; r = livre[np.maximum(p, 0)]; r = np.unique(r[(p >= 0) & (d.can[r] == d.can[v])])
                F[g] = r
            if not F: break
            uu = np.unique(np.concatenate(list(F.values()))); Q = familia(C, uu, {g: np.searchsorted(uu, r) for g, r in F.items()}, None, 'placebo'); pas = julga(Q); z = [abs(r['t']) > 1.96 for r in Q.values() if r['ok']]; o = pl.setdefault(tipo, [0, 0, 0, 0, []]); o[0] += 1; o[1] += bool(pas); o[2] += sum(z); o[3] += len(z); o[4] += pas; diz(f'   placebo {volta + 1} de 6 pronto')
        o, a = pl.get('sorteio', [0, 0, 0, 1, []]), pl.get('antes', [0, 0, 0, 1, []]); ruim = o[1] >= 2 or (o[3] > 50 and o[2] > .12 * o[3]); fase = a[1] > 0
        av.append(f'Placebos: rótulo sorteado, algo passou em {o[1]} de {o[0]} sorteios e {num(100 * o[2] / max(o[3], 1), 0)}% dos testes fora da margem (o certo é uns 5%); vídeo de antes, {len(a[4])} passaram. ' + ('Testes de menos para aferir a régua.' if o[3] < 20 else 'ATENÇÃO: RÉGUA SUSPEITA.' if ruim else 'Régua limpa.') + (' ATENÇÃO: pode ser a fase do canal, e não o pedido, em ' + ', '.join(f'{g}/{MEDIDAS[j]}' for g, j in a[4][:4]) + '.' if fase else ''))
    except Acabou: av.append('Placebos: não deu tempo. Sem eles, desconfiar do que passou.')
    # saída
    S = [f'GESTOS no TikTok ({mil(n)} vídeos, {mil(d.nc)} canais, partes 0 a 3; parte 4 não entrou na conta). 1,10x = 10% a mais que os pares do mesmo canal.', 'gesto | vídeos/canais comparados | views (margem de 95%) | estouro (margem) | por mil views: curtida, comentário, envio, salvo | * = passou']
    ordem = [TODOS] + NOMES; fraco = []
    for g in ordem:
        r = [T[g, j] for j in range(6)]
        if not r[0]['ok']: fraco.append(f"{g} ({mil(r[0]['n'])}/{r[0]['canais']})"); continue
        S.append(f"{g} | {mil(r[0]['n'])}/{mil(r[0]['canais'])} | {vezes(r[0])} | {vezes(r[1])} | {', '.join(vezes(x, False) for x in r[2:])}")
    if fraco: S.append('Pouca gente, não dá para responder (vídeos/canais): ' + '; '.join(fraco) + '.')
    Pv = sorted(P, key=lambda k: (k[1], T[k]['q']))
    if Pv:
        S.append(f'PASSARAM {len(Pv)} de {nt} testes (acaso com várias perguntas descontado, mesmo sentido nas 4 partes):')
        for k in Pv[:3]: S.append(f"- {k[0]}, {MEDIDAS[k[1]]}: {vezes(T[k]).strip('*')}; partes {', '.join(num(math.exp(x)) for x in T[k]['partes'])}")
        if len(Pv) > 3: S.append('- e mais: ' + '; '.join(f"{g}/{MEDIDAS[j]} {num(math.exp(T[g, j]['b']))}x" for g, j in Pv[3:11]) + (f' e outros {len(Pv) - 11}' if len(Pv) > 11 else ''))
    else: S.append(f'NADA PASSOU em {nt} testes. Não prova que gesto não adianta: só que nenhum efeito foi firme e igual nas 4 partes.')
    w = T[TODOS, 0]; S.append('VEREDITO em views, qualquer gesto: ' + ('pouca gente.' if not w['ok'] else ('VAI MELHOR que os pares.' if w['b'] > 0 else 'VAI PIOR que os pares.') if w['passa'] else f"não provado. Com esta gente só se enxergaria efeito de {num(math.exp(2.8 * abs(w['alto'] - w['baixo']) / 3.92))}x para cima."))
    S += av; S.append(f"Em português: {mil(lg[:10, 1].sum())} pedidos; inglês {mil(lg[:10, 0].sum())}; espanhol {mil(lg[:10, 2].sum())}. Anda junto, não prova causa; pedido só falado não aparece. Tempo: {num((time.time() - T0) / 60, 1)} min."); assert len(S) <= 25
    D = ['', '## Tabela inteira', '', '| gesto | medida | vídeos | canais | efeito (95%) | partes 0 a 3 | p | q | passou |', '|---|---|---|---|---|---|---|---|---|']
    for g in ordem:
        for j in range(6):
            r = T[g, j]; D.append(f"| {g} | {MEDIDAS[j]} | {r['n']} | {r['canais']} | " + (f"{vezes(r).strip('*')} | {', '.join(num(math.exp(x)) for x in r['partes'])} | {r['p']:.4f} | {r['q']:.4f} | {'SIM' if r['passa'] else 'não'} |" if r['ok'] else f"{r['porque']} | | | | |"))
    D += ['', f'Pedidos achados na tela: {mil(natela.sum())} dos {mil(algum.sum())} vídeos com pedido. Por gesto (inglês, português, espanhol): ' + '; '.join(f'{x} {a}, {b}, {c}' for x, (a, b, c) in zip(NOMES, lg)) + '.']
    grava_txt(os.path.join(RAIZ, NOME + '.md'), '\n'.join(S + D) + '\n'); print('\n===== COPIE DAQUI =====\n' + '\n'.join(S) + '\n===== ATÉ AQUI =====', flush=True); return S, T


def main():
    def corta(): print('\nPassou de 15 minutos: parei sem resultado. Feche outros programas e rode de novo.', flush=True); os._exit(3)
    w = threading.Timer(LIMITE, corta); w.daemon = True; w.start()
    if os.name == 'nt':
        try: import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)      # não dormir enquanto roda
        except Exception: pass
    try: principal()
    except Acabou: print('\nPassou do tempo: parei sem resultado. Feche outros programas e rode de novo.', flush=True); sys.exit(3)
    finally: w.cancel()


if __name__ == '__main__': main()
