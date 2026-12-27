"""Nota de qualidade dos nossos shorts (YouTube): 100 = media do canal, 120 = rende 20% mais inscrito por view.
Pesos e pontos de virada medidos em 377 mil videos do Kuaishou (laboratorio_qualidade.py), com as taxas do nosso canal.
nota = 100 * curtida^0,42 * segura^0,30 * tamanho^0,21 * envio^0,13 * comentario^0,04 * inscrito^0,66   (cada um dividido pela media do canal e puxado para ela quando ha pouca view)
Uso, na raiz do repositorio: python3 docs/diretor/modelo_receita/codigo/nota_qualidade.py [--lista]"""
import json,sys,re,glob,datetime as dt,numpy as np
from scipy.stats import rankdata
PESO=dict(curtida=.42,segura=.30,tamanho=.21,envio=.13,comentario=.04,inscrito=.66); SEM=dict(curtida=.51,segura=.36,tamanho=.25,envio=.17,comentario=.05)
K=dict(curtida=330,comentario=1670,envio=13180,inscrito=2420)          # views em que metade do numero ja e sinal
def le(dias=None,curvas=None):   # sem nada, usa a coleta mais nova
    dias=dias or sorted(glob.glob('dados/yt_dias_*.json'))[-1]; curvas=curvas or sorted(glob.glob('dados/yt_curvas_*.json'))[-1]
    d,cu=json.load(open(dias)),json.load(open(curvas)); R=[]
    for k,v in d.items():
        if v['duracao_s']>180 or v['publicado'][:10]<'2026-11-21' or not v['dias']: continue
        s=np.array([[float(x or 0) for x in r[1:6]] for r in v['dias']]).sum(0); c=cu.get(k) or {}; t=c.get('total') or {}; q=dt.datetime.fromisoformat(v['publicado'].replace('Z','+00:00'))-dt.timedelta(hours=3)
        R.append(dict(id=k,t=v['titulo'],q=q,d=float(v['duracao_s']),v=s[0],curtida=s[1],envio=s[2],comentario=s[3],inscrito=s[4],pct=t.get('averageViewPercentage') or np.nan,pasta=c.get('pasta') or ''))
    return sorted(R,key=lambda r:r['q'])
def notas(R):
    v=np.array([r['v'] for r in R]); d=np.array([r['d'] for r in R]); p=np.array([r['pct'] for r in R]); L={}
    for e in K: x=np.array([r[e] for r in R]); m=x.sum()/v.sum(); L[e]=np.log((x+K[e]*m)/(v+K[e])/m)
    s=np.log(np.clip(p,5,None)/100*d); ok=np.isfinite(s)&(v>=300); a=np.polyfit(np.log(d[ok]),s[ok],1); L['segura']=np.where(ok,s-np.polyval(a,np.log(d)),0.); L['tamanho']=np.log(d/np.exp(np.log(d[ok]).mean()))
    f=lambda W: 100*np.exp(sum(w*L[k] for k,w in W.items())); n,m=f(PESO),f(SEM); g=v>=300; return n/np.exp(np.log(n[g]).mean())*100,m/np.exp(np.log(m[g]).mean())*100,L
if __name__=='__main__':
    R=le(); n,m,L=notas(R); v=np.array([r['v'] for r in R]); ins=np.array([r['inscrito'] for r in R]); g=v>=300; N=g.sum(); rng=np.random.default_rng(0); print(len(R),'shorts,',N,'com 300 views ou mais,',int(ins.sum()),'inscritos')
    en=np.array(['2026-12-07'<=str(r['q'])[:10]<='2026-12-17' for r in R]); ep=np.digitize(np.arange(len(R)),[len(R)//4,len(R)//2,3*len(R)//4])
    def junto(x,y,b,k=4000):
        a,s=rankdata(x),rankdata(y)
        for q in np.unique(b): i=b==q; a[i]-=a[i].mean(); s[i]-=s[i].mean()
        c=(a*s).sum()/np.sqrt((a*a).sum()*(s*s).sum()); w=0
        for _ in range(k):
            z=s.copy()
            for q in np.unique(b): i=np.where(b==q)[0]; z[i]=s[rng.permutation(i)]
            w+=(a*z).sum()>=(a*s).sum()-1e-9
        return c,100*w/k
    taxa=ins/v*1000
    print('\nPROVA: a nota SEM olhar inscrito (pesos do Kuaishou) acha quem trouxe inscrito aqui?'); print('  junto com inscrito por mil views: %.2f (sorte %.1f%%) | descontando a epoca %.2f (%.1f%%)'%(*junto(m[g],taxa[g],ep[g]*0),*junto(m[g],taxa[g],ep[g])))
    o=np.argsort(-m[g]); q=np.where(g)[0][o]; t=N//3
    for nome,i in (('terco de cima',q[:t]),('terco do meio',q[t:-t]),('terco de baixo',q[-t:])): print(f'  {nome:<15} nota {m[i].mean():.0f} | {ins[i].sum():.0f} inscritos em {v[i].sum():.0f} views = {1000*ins[i].sum()/v[i].sum():.2f} por mil ({len(i)} videos)')
    print('\nNOTA COMPLETA'); o=[i for i in np.argsort(-n) if g[i]]; linha=lambda i: f"  {n[i]:4.0f}  {R[i]['t'][:52]:<53}{R[i]['q']:%d/%m} {R[i]['d']:3.0f}s {v[i]:5.0f} views, {R[i]['curtida']:2.0f} curtidas, {ins[i]:.0f} insc"
    [print(linha(i)) for i in (o if '--lista' in sys.argv else o[:12])]; print('  ...') if '--lista' not in sys.argv else None; [print(linha(i)) for i in o[-8:]] if '--lista' not in sys.argv else None
    T={'dia a dia explicado':r'sorvete d|panetone demora|areia queima|Pernilongo|cheiro da pr|música nova|escuta seu nome|Uva-passa|tickle|sugar rush|apagou na ceia|fruta do panetone|Pisca-pisca|boato de 1919|cranberries|poeira','céu':r'Natal do espaço|Oxigênio|NASA waits|one color|shooting star|Terra perto|Lua gigante|Superlua','bicho':r'Asteroide|ossinho|pombo|Dinossauro|olho fosse|vikings|Schr|cat.s tower|Extinto|Reindeer','história e lenda':r'virava ouro|Navio fant|radioativo|esquecem o nome|envelheceu 10|dialed|despachar|casa dela foi|pedra|cachorro puxou|11 days|álibis|nervous','dinheiro':r'dobro|aguenta|13º|print do pre|filha|carrinho n|multiplied|aluguel|caixinha|Ano que vem|feed comeu','Natal e família':r'Amigo sec|pickle|Hot Chr|Secret Santa|petals|cheating|torta|regifts|árvore sai|Papai|elf|Rojão|bola da|replies|GTA'}
    print('\nPOR GRUPO (nota media e margem de 1 desvio)'); ln=np.log(n)
    def grupo(nome,z):
        z=z&g
        if z.sum()>=4: print(f'  {nome:<22}{np.exp(ln[z].mean()):4.0f}  de {np.exp(ln[z].mean()-ln[z].std(ddof=1)/z.sum()**.5):.0f} a {np.exp(ln[z].mean()+ln[z].std(ddof=1)/z.sum()**.5):.0f}   {z.sum()} videos')
    d=np.array([r['d'] for r in R]); [grupo(a,np.array([bool(re.search(b,r['t'])) for r in R])) for a,b in T.items()]; grupo('em portugues',~en); grupo('em ingles',en); grupo('ate 28 s',d<29); grupo('29 a 37 s',(d>=29)&(d<=37)); grupo('mais de 37 s',d>37); [grupo('epoca %d'%(k+1),ep==k) for k in range(4)]
