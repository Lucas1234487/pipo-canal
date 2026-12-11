"""Gerador procedural de efeitos e trilha do ShoShortz (numpy puro, 100% original, sem direitos de terceiros).
Uso: python3 sfx_procedural.py <pasta_saida> [seed]"""
import numpy as np, sys, os, wave
SR=48000
def save(path,x):
    x=np.clip(x,-1,1); x=(x*32767).astype(np.int16)
    if x.ndim==1: x=np.stack([x,x],1)
    with wave.open(path,"wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
def t(d): return np.arange(int(SR*d))/SR
def env(n,a=0.005,r=0.1):
    e=np.ones(n); na=max(1,int(a*SR)); e[:na]=np.linspace(0,1,na)
    e*=np.exp(-np.arange(n)/(r*SR)); return e
def lp(x,alpha):  # passa-baixa de 1 polo (alpha pode ser vetor)
    y=np.zeros_like(x); s=0.0; a=np.broadcast_to(alpha,x.shape)
    for i in range(len(x)): s+=a[i]*(x[i]-s); y[i]=s
    return y
def norm(x,peak=0.9): return x/ (np.max(np.abs(x))+1e-9)*peak
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2].isdigit() else 7)

def pop():      # bolha/"plop" de massinha: seno com queda rápida de frequência
    tt=t(0.12); f=900*np.exp(-tt*35)+180
    return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(tt),0.001,0.03))
def whoosh(d=0.45): # ruído filtrado com varredura (transição)
    n=int(SR*d); x=rng.standard_normal(n); s=np.sin(np.linspace(0,np.pi,n))
    y=lp(x,0.02+0.25*s**2)*s**1.5
    st=np.stack([y*np.linspace(1,0.3,n),y*np.linspace(0.3,1,n)],1)  # pan esquerda->direita
    return norm(st,0.8)
def ding(f0=1318.5): # sino/"curiosidade": parciais inarmônicos
    tt=t(1.2); y=sum(a*np.sin(2*np.pi*f0*m*tt)*np.exp(-tt*k) for m,a,k in [(1,1,3),(2.76,.5,5),(5.4,.25,8),(8.93,.12,12)])
    return norm(y*env(len(tt),0.002,10))
def boing():    # mola cômica: vibrato rápido decaindo
    tt=t(0.6); f=220+120*np.sin(2*np.pi*14*tt)*np.exp(-tt*4)
    return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(tt),0.002,0.25))
def riser(d=1.5): # subida de tensão antes da revelação
    tt=t(d); f=200*2**(tt/d*3); y=np.sin(2*np.pi*np.cumsum(f)/SR)*0.4+lp(rng.standard_normal(len(tt)),0.05+0.4*tt/d)*0.6
    return norm(y*(tt/d)**2)
def thump():    # impacto grave (revelação/corte)
    tt=t(0.4); f=110*np.exp(-tt*12)+42
    return norm(np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*env(len(tt),0.001,0.12))
def click():    # tique de UI / texto aparecendo
    tt=t(0.03); return norm(lp(rng.standard_normal(len(tt)),0.5)*env(len(tt),0.0005,0.004)+0.5*np.sin(2*np.pi*2500*tt)*env(len(tt),0.0005,0.006))
def squish():   # amassar massinha
    n=int(SR*0.25); x=rng.standard_normal(n); y=lp(x,np.linspace(0.3,0.02,n))*np.sin(np.linspace(0,np.pi,n))
    return norm(y)
def vinheta():  # assinatura sonora do canal (~1,2 s): pop + arpejo marimba + ding. Sem voz: igual em PT e EN
    out=np.zeros(int(SR*1.3))
    p=pop(); out[:len(p)]+=p*0.7
    for i,f in enumerate([523.25,659.25,783.99]):
        tt=t(0.35); m=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*4*f*tt)*np.exp(-tt*30))*env(len(tt),0.002,0.12)
        s=int(SR*(0.10+i*0.09)); out[s:s+len(tt)]+=m*0.6
    d=ding(1046.5); s=int(SR*0.38); out[s:]+= d[:len(out)-s]*0.5
    return norm(out)

def trilha(bpm=96,compassos=16,tom=0,clima="leve"):
    """Loop instrumental simples: acordes (pad), baixo, bumbo/caixa/chimbal e melodia pentatônica aleatória.
    clima='leve' (maior, alegre) ou 'serio' (menor, tenso).
    clima='ambiente_<nome>' (ver AMBIENTES): musica ambiente SEM bateria; 'compassos' vira a duracao: compassos*4*(60/bpm) s."""
    if clima.startswith("ambiente"):
        return ambiente(clima[9:] or "leve", compassos*4*60/bpm if compassos*4*60/bpm>=8 else 32.0)
    beat=60/bpm; bar=4*beat; n=int(SR*bar*compassos); out=np.zeros(n)
    base=261.63*2**(tom/12)
    prog=[[0,4,7],[9,12,16],[5,9,12],[7,11,14]] if clima=="leve" else [[0,3,7],[8,12,15],[3,7,10],[10,14,17]]
    escala=[0,2,4,7,9] if clima=="leve" else [0,3,5,7,10]
    for b in range(compassos):
        ch=prog[b%4]; s=int(SR*b*bar); tt=t(bar)
        pad=sum(np.sin(2*np.pi*base*2**(k/12)*tt)+0.3*np.sin(2*np.pi*2*base*2**(k/12)*tt) for k in ch)
        out[s:s+len(tt)]+=pad*0.05*np.minimum(1,tt/0.3)*np.minimum(1,(bar-tt)/0.3)
        fb=base/2*2**(ch[0]/12)
        for q in range(4):  # baixo em semínimas
            s2=s+int(SR*q*beat); tb=t(beat*0.9); out[s2:s2+len(tb)]+=np.tanh(2*np.sin(2*np.pi*fb*tb))*env(len(tb),0.005,0.25)*0.12
        for q in range(8):  # bateria em colcheias
            s2=s+int(SR*q*beat/2)
            if q in (0,4) or (q==6 and b%2): k=thump()[:int(SR*0.3)]*0.35; out[s2:s2+len(k)]+=k[:n-s2]
            if q in (2,6): sn=lp(rng.standard_normal(int(SR*0.15)),0.6)*env(int(SR*0.15),0.001,0.04)*0.12; out[s2:s2+len(sn)]+=sn[:n-s2]
            hh=np.diff(rng.standard_normal(int(SR*0.04)+1))*env(int(SR*0.04),0.0005,0.01)*0.05; out[s2:s2+len(hh)]+=hh[:n-s2]
            if rng.random()<0.45:  # melodia
                f=base*2*2**(escala[rng.integers(5)]/12); tm=t(beat/2*0.95)
                out[s2:s2+len(tm)]+=(np.sin(2*np.pi*f*tm)+0.2*np.sin(2*np.pi*3*f*tm))*env(len(tm),0.003,0.08)*0.07
    return norm(np.tanh(out*1.5),0.8)


# ---------------- MUSICA AMBIENTE (estilos visuais, 05/12): sem bateria, so pad + textura, loop sem emenda
def _fft_banda(x, lo, hi):
    """Filtro passa-banda por FFT (periodico: a emenda do loop some)."""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= ((f >= lo) & (f <= hi)) * 1.0
    return np.fft.irfft(X, len(x))
# nome: (tom em semitons sobre o do central, progressao de acordes, textura, brilho 0-1)
AMBIENTES = {
    "leve": (0, [[0, 4, 7, 11], [9, 12, 16], [5, 9, 12, 16], [7, 11, 14]], "sala", 0.5),
    "papel": (2, [[0, 4, 7, 14], [5, 9, 12], [9, 12, 16], [7, 11, 14]], "papel", 0.8),
    "investigacao": (-4, [[0, 3, 7, 10], [8, 12, 15], [5, 8, 12], [7, 10, 14]], "sala", 0.25),
    "aventura": (-2, [[0, 4, 7, 12], [7, 11, 14], [9, 12, 16], [5, 9, 12]], "mar", 0.45),
    "misterio": (-5, [[0, 3, 7], [3, 7, 10], [8, 12, 15], [7, 10, 14]], "vento", 0.2),
    "vhs": (-9, [[0, 3, 6], [0, 3, 7], [1, 4, 8], [0, 3, 6]], "chiado", 0.1),
    "giz": (0, [[0, 7, 12], [5, 12, 16], [7, 14, 19], [3, 10, 15]], "papel", 0.5),
    "popup": (4, [[0, 4, 7, 12], [4, 7, 11, 16], [5, 9, 12, 16], [7, 11, 14, 19]], "papel", 0.9),
    "sombras": (-7, [[0, 3, 7], [5, 8, 12], [3, 7, 10], [7, 10, 14]], "vento", 0.2),
    "quadrinho": (3, [[0, 4, 7, 11], [5, 9, 12], [7, 11, 14], [0, 4, 7]], "sala", 0.6),
    "aquarela": (5, [[0, 4, 7, 11, 14], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]], "sala", 0.85),
    "grego": (-3, [[0, 7, 12], [2, 9, 14], [3, 10, 15], [0, 7, 12]], "vento", 0.35),
    "lofi": (-1, [[0, 4, 7, 11], [5, 9, 12, 16], [2, 5, 9, 12], [7, 11, 14, 17]], "chiado", 0.4),
    "espaco": (-8, [[0, 7, 14], [3, 10, 17], [5, 12, 19], [7, 14, 21]], "vento", 0.7),
    "maquete": (1, [[0, 4, 7, 11], [4, 7, 11, 14], [5, 9, 12, 16], [7, 11, 14]], "sala", 0.6),
    "neon": (-6, [[0, 3, 7, 10], [5, 8, 12, 15], [3, 7, 10], [8, 12, 15]], "chiado", 0.5),
    "caderno": (2, [[0, 4, 7, 11], [9, 12, 16], [5, 9, 12], [7, 11, 14]], "papel", 0.6),
    "infografico": (0, [[0, 4, 7, 9], [5, 9, 12, 14], [7, 11, 14, 16], [0, 4, 7, 9]], "papel", 0.55),
    "8bit": (3, [[0, 4, 7], [5, 9, 12], [7, 11, 14], [0, 4, 7]], "sala", 0.9),
    "massinha": (1, [[0, 4, 7, 11], [9, 12, 16], [5, 9, 12], [7, 11, 14]], "sala", 0.55),
}
def ambiente(nome="leve", d=32.0, seed=11):
    """Cama de musica ambiente SEM bateria: pad que respira (4 acordes que se fundem), drone grave e uma textura do lugar.
    Loop sem emenda de d segundos. Para criar um clima novo, acrescente uma linha em AMBIENTES."""
    tom, prog, tex, brilho = AMBIENTES.get(nome, AMBIENTES["leve"])
    r = np.random.default_rng(seed + sum(map(ord, nome)))
    n = int(SR * d); L = d / len(prog); out = np.zeros(n)
    base = 130.81 * 2 ** (tom / 12)
    q = lambda f: max(1, round(f * d)) / d          # frequencia com ciclos inteiros no loop
    seg = t(2 * L)
    jan = np.sin(np.pi * seg / (2 * L)) ** 2          # janelas sobrepostas somam 1 (fusao entre acordes)
    for i, ch in enumerate(prog):
        x = np.zeros(len(seg))
        for k, semi in enumerate(ch):
            f = base * 2 ** (semi / 12) * (2 if k % 2 else 1)
            for dt in (-0.0035, 0.0, 0.0035):            # coro: 3 vozes levemente desafinadas
                ff = f * (1 + dt)
                x += np.sin(2 * np.pi * ff * seg + r.uniform(0, 6.28) + 0.4 * np.sin(2 * np.pi * (0.13 + 0.05 * k) * seg))
                x += brilho * 0.25 * np.sin(2 * np.pi * 2 * ff * seg) + brilho * 0.08 * np.sin(2 * np.pi * 3 * ff * seg)
        x *= jan / (len(ch) * 3)
        s = int(SR * i * L); idx = (np.arange(len(seg)) + s) % n
        np.add.at(out, idx, x)
    dr = np.sin(2 * np.pi * q(base / 2) * t(d)) * (0.5 + 0.2 * np.sin(2 * np.pi * (1 / d) * t(d)))   # drone grave que respira
    out = out / (np.abs(out).max() + 1e-9) * 0.75 + dr * 0.22
    tx = np.zeros(n); tt = t(d)
    if tex == "mar":
        sw = 0.55 + 0.45 * np.sin(2 * np.pi * (3 / d) * tt)
        tx = _fft_banda(r.standard_normal(n), 60, 900) * sw
        tx += 0.5 * _fft_banda(r.standard_normal(n), 1500, 5000) * np.maximum(0, np.sin(2 * np.pi * (3 / d) * tt - 0.8)) ** 3   # espuma
        for c in range(4):                                # madeira rangendo ao longe
            s = int(SR * (3 + c * d / 4.2 + r.uniform(0, 1.5))); m = int(SR * 0.7); u = np.arange(m) / SR
            cr = np.sin(2 * np.pi * np.cumsum(95 + 40 * np.sin(2 * np.pi * 5 * u) + 60 * u) / SR) * np.sin(np.pi * u / 0.7)
            tx[s:s + m] += cr[:max(0, min(m, n - s))] * 0.18 if s + m <= n else 0
    elif tex == "papel":
        for c in range(int(d * 1.2)):                      # farfalhar esparso
            s = r.integers(0, n - 4000); m = int(SR * r.uniform(0.04, 0.12)); b = _fft_banda(r.standard_normal(m), 1500, 7000) * np.hanning(m)
            tx[s:s + m] += b * r.uniform(0.05, 0.2)
    elif tex == "chiado":
        tx = _fft_banda(r.standard_normal(n), 2500, 9000) * 0.5 + np.sin(2 * np.pi * q(60) * tt) * 0.15
    elif tex == "vento":
        tx = _fft_banda(r.standard_normal(n), 120, 700) * (0.5 + 0.5 * np.sin(2 * np.pi * (2 / d) * tt + 1))
    else:                                                  # "sala": ar de ambiente
        tx = _fft_banda(r.standard_normal(n), 80, 400) * 0.6
    tx = tx / (np.abs(tx).max() + 1e-9)
    return norm(np.tanh(out + tx * 0.18), 0.8)
def tesoura():
    """Tesoura cortando papel: duas mordidas curtas de ruido de banda (2-9 kHz) com estalo."""
    out = np.zeros(int(SR * 0.32))
    for s, g in ((0.0, 1.0), (0.13, 0.8)):
        m = int(SR * 0.11); b = _fft_banda(rng.standard_normal(m), 2000, 9000) * np.hanning(m) ** 0.6
        i = int(SR * s); out[i:i + m] += b * g
    return norm(np.tanh(2.2 * out), 0.8)
def alfinete():
    """Alfinete espetado na cortica: toc seco e curto."""
    tt = t(0.09); body = np.sin(2 * np.pi * np.cumsum(420 * np.exp(-tt * 40) + 150) / SR) * env(len(tt), 0.0003, 0.02)
    st = _fft_banda(rng.standard_normal(len(tt)), 1200, 6000) * env(len(tt), 0.0002, 0.006)
    return norm(np.tanh(2 * (body + 0.6 * st)), 0.85)
def rangido(d=0.8):
    """Madeira de navio rangendo: glissando grave com vibrato de atrito."""
    tt = t(d); f = 90 + 45 * np.sin(2 * np.pi * 4.5 * tt) + 70 * tt / d
    y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.4 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.6
    return norm(np.tanh(1.5 * y) * np.sin(np.pi * tt / d) ** 0.8 * (0.7 + 0.3 * np.sin(2 * np.pi * 17 * tt)), 0.7)
def ondas(d=2.0):
    """Onda quebrando de leve (mar ao fundo)."""
    n = int(SR * d); tt = t(d); sw = np.sin(np.pi * tt / d) ** 2
    return norm(_fft_banda(rng.standard_normal(n), 100, 1800) * sw, 0.7)

def zumbido(d=2.0,f0=470,subida=0.0,vibr=6.0):
    """Zumbido de pernilongo (ep020): ~470 Hz com harmonicos, vibrato rapido, tremolo de asa e um fio de ruido; subida>0 aproxima (tom e volume sobem)."""
    tt=t(d); f=f0*(1+subida*tt/d)+22*np.sin(2*np.pi*vibr*tt)+7*np.sin(2*np.pi*23*tt)
    ph=2*np.pi*np.cumsum(f)/SR
    y=np.sin(ph)+0.55*np.sin(2*ph)+0.35*np.sin(3*ph)+0.2*np.sin(4*ph)
    y*=0.75+0.25*np.sin(2*np.pi*(f0/2.9)*tt)
    y+=0.08*lp(rng.standard_normal(len(tt)),0.35)
    e=np.minimum(1,tt/0.12)*np.minimum(1,(d-tt)/0.25)
    if subida>0: e*=0.45+0.55*tt/d
    return norm(np.tanh(1.6*y)*e,0.85)
def zumbido_duo(d=2.6):
    """Dueto: dois zumbidos (macho ~620 Hz, femea ~430 Hz) que se aproximam ate o mesmo tom (convergencia harmonica)."""
    tt=t(d); k=np.clip(tt/(d*0.8),0,1)**1.5
    fm=620+(520-620)*k; ff=430+(520-430)*k
    def v(f,ph0): 
        ph=2*np.pi*np.cumsum(f+14*np.sin(2*np.pi*6*tt+ph0))/SR
        return np.sin(ph)+0.5*np.sin(2*ph)+0.3*np.sin(3*ph)
    y=(v(fm,0)+v(ff,1.7))*np.minimum(1,tt/0.1)*np.minimum(1,(d-tt)/0.3)
    return norm(np.tanh(1.2*y),0.85)
def tapa():
    """Tapa na orelha: estalo de ruido (800-4000 Hz) + corpo medio (260 Hz) com queda rapida."""
    tt=t(0.28); n=rng.standard_normal(len(tt)); b=lp(n,0.55)-lp(n,0.06)
    body=np.sin(2*np.pi*np.cumsum(260*np.exp(-tt*18)+120)/SR)
    return norm(np.tanh(2.5*(b*env(len(tt),0.0004,0.035)*1.6+body*env(len(tt),0.0004,0.08))),0.9)
def folha():
    """Folha de calendário virando: ruido de papel (1-6 kHz) com subida e queda + estalo da dobradica."""
    tt=t(0.42); n=rng.standard_normal(len(tt)); b=lp(n,0.6)-lp(n,0.07)
    e=np.sin(np.pi*np.minimum(1,tt/0.42))**1.4*np.exp(-tt*2.2)
    tick=lp(rng.standard_normal(len(tt)),0.5)*env(len(tt),0.0003,0.02)*(tt>0.02)
    return norm(np.tanh(2.2*(b*e*1.4+tick*0.9)),0.85)
def riscar():
    """Caneta riscando no papel: ruido de banda (1-5 kHz) modulado em 3 vai-e-vens, ~0,5 s."""
    tt=t(0.5); n=rng.standard_normal(len(tt)); b=lp(n,0.5)-lp(n,0.08)
    m=0.55+0.45*np.abs(np.sin(2*np.pi*3.2*tt)); e=np.minimum(1,tt/0.03)*np.minimum(1,(0.5-tt)/0.06)
    return norm(np.tanh(2.0*b*m*e*1.8),0.8)
def tum():
    """Tenis pesado pousando na madeira: tum com corpo em 150-400 Hz + estalo seco."""
    tt=t(0.35); n=rng.standard_normal(len(tt))
    body=np.sin(2*np.pi*np.cumsum(190*np.exp(-tt*20)+90)/SR)*env(len(tt),0.0005,0.09)
    st=(lp(n,0.5)-lp(n,0.05))*env(len(tt),0.0003,0.02)
    return norm(np.tanh(2.6*(body*1.2+st*0.8)),0.9)
def pagina_pop():
    """Pop duplo e curtinho para balao de mensagem."""
    tt=t(0.16); f=700*np.exp(-tt*28)+260
    return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(tt),0.001,0.04)*1.0,0.8)
def batida(bpm=115,compassos=8,tom=-2,semente=11):
    """Cama original no clima das 'montagens' em alta (11/12, E-MUSICA, YouTube): 808 grave e longo, palma no 2 e no 4,
    chimbal em semicolcheia com rolo, cowbell de 2 notas em tom menor e sub acompanhando o bumbo. 100% nossa, sem amostra
    de terceiros. Loop sem emenda de 'compassos' compassos. O cowbell (700-1200 Hz) garante presença no alto-falante do celular."""
    r=np.random.default_rng(semente); beat=60/bpm; bar=4*beat; n=int(SR*bar*compassos); out=np.zeros(n)
    base=261.63*2**(tom/12); esc=[0,3,5,7,10,12]
    def put(a,s,g=1.0):
        s=int(s); e=min(n,s+len(a))
        if s<n: out[s:e]+=a[:e-s]*g
    def k808(f0):
        tt=t(beat*1.6); f=f0*(1+2.5*np.exp(-tt*40))
        return np.tanh(1.15*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-tt*2.6)   # it.2: menos saturação (Gemini: 'frito')
    def clap():
        x=lp(r.standard_normal(int(SR*0.12)),0.5)*env(int(SR*0.12),0.001,0.05)
        return np.diff(np.r_[0,x])*3
    def hat(d=0.03):
        return np.diff(r.standard_normal(int(SR*d)+1))*env(int(SR*d),0.0005,d/3)
    def cow(f):
        tt=t(beat*0.45)   # it.2: seno + 3º harmônico fraco no lugar da onda quadrada ('MIDI caseiro')
        w=np.sin(2*np.pi*f*tt)+0.6*np.sin(2*np.pi*f*1.48*tt)+0.12*np.sin(2*np.pi*3*f*tt)
        return w*env(len(tt),0.002,beat*0.3)
    for b in range(compassos):                    # it.2: pad quente (acorde menor, ataque lento) por baixo
        tt=t(bar); s0=int(SR*b*bar); raiz=base/2*2**(esc[[0,0,3,0,5,3,7,5][b%8]%len(esc)]/12)
        pad=sum(np.sin(2*np.pi*raiz*2**(k/12)*tt+0.3*np.sin(2*np.pi*0.5*tt)) for k in (0,3,7,12))
        put(lp(pad,0.2)*np.minimum(1,tt/0.6)*np.minimum(1,(bar-tt)/0.4),s0,0.05)
    padrao=[0,0,3,0,5,3,7,5]   # graus da escala por compasso (riff de 2 notas por tempo)
    for b in range(compassos):
        s=SR*b*bar; raiz=base/4*2**(esc[padrao[b%8]%len(esc)]/12)
        quebra=(b%8==7)                               # it.3: compasso 8 = quebra (só o 1), contra a repetição mecânica
        for q in ((0,) if quebra else (0,2.5,3)):     # bumbo 808: 1, contratempo do 3 e 4
            put(k808(raiz),s+SR*q*beat,0.55)
            put(np.sin(2*np.pi*raiz/2*t(beat*1.2))*np.exp(-t(beat*1.2)*2.0),s+SR*q*beat,0.30)   # it.3: sub limpo uma oitava abaixo
        for q in (1,3):
            put(clap(),s+SR*q*beat,0.35)
        for q in range(16):                           # chimbal em semicolcheias; rolo em tercina no fim de cada 2 compassos
            put(hat(),s+SR*q*beat/4,0.10 if q%2 else 0.16)
        if b%2: 
            for q in range(6):
                put(hat(0.02),s+SR*(3*beat+q*beat/6),0.12)
        for q in range(8):                            # cowbell em colcheias, 2 notas alternando
            g=esc[(padrao[b%8]+(0 if q%2==0 else (2 if b<compassos//2 else 4)))%len(esc)]   # it.3: riff muda na 2ª metade
            if r.random()<0.85:
                put(cow(base*2*2**(g/12)),s+SR*q*beat/2,0.16)
    return norm(np.tanh(out*1.3),0.85)


if __name__=="__main__" and len(sys.argv)>2 and sys.argv[1]=="--escritorio":
    o=sys.argv[2]; os.makedirs(o,exist_ok=True)
    for nome,f in [("folha",folha),("riscar",riscar),("tum",tum),("msg",pagina_pop)]:
        save(f"{o}/{nome}.wav",f())
    print("ok escritorio"); sys.exit(0)
if __name__=="__main__" and len(sys.argv)>2 and sys.argv[1]=="--pernilongo":
    o=sys.argv[2]; os.makedirs(o,exist_ok=True)
    for nome,f in [("zumbido",lambda:zumbido(2.2)),("zumbido_chega",lambda:zumbido(1.6,470,0.35)),("zumbido_duo",lambda:zumbido_duo(2.6)),("tapa",tapa)]:
        save(f"{o}/{nome}.wav",f())
    print("ok pernilongo"); sys.exit(0)
if __name__=="__main__":
    o=sys.argv[1] if len(sys.argv)>1 else "."; os.makedirs(o,exist_ok=True)
    for nome,f in [("pop",pop),("whoosh",whoosh),("ding",ding),("boing",boing),("riser",riser),("thump",thump),("click",click),("squish",squish),("vinheta",vinheta)]:
        save(f"{o}/{nome}.wav",f())
    save(f"{o}/trilha_leve_96bpm.wav",trilha(96,8,0,"leve"))
    save(f"{o}/trilha_seria_84bpm.wav",trilha(84,8,-3,"serio"))
    print("ok")
