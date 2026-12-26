import warnings; warnings.filterwarnings('ignore')
from base import *
import pickle,re,collections
fx,E,b,d=np.load('fx.npy'),np.load('E.npy'),np.load('b20.npy'),np.load('d20.npy'); r=fin/np.maximum(b,1); Dt,ST,HT=pickle.load(open('txt.pkl','rb')); m=np.load('mus.npz'); mus,dono=m['mus'],m['dono']; can=np.searchsorted(ini,np.arange(N),'right')-1
# pares: estouro x normais (r<3) entre os 20 antes e os 20 depois, mesmo canal
I=np.where(E)[0]; rng=np.random.default_rng(0); PR=[]
for i in I:
    a,z=ini[can[i]],ini[can[i]+1]; j=np.r_[np.arange(max(a,i-20),i),np.arange(i+1,min(z,i+21))]; j=j[np.isfinite(r[j])&(r[j]<3)]
    if len(j)>=8: PR.append((i,j))
print('estouros com comparacao',len(PR),'canais',len({can[i] for i,_ in PR}))
U=np.unique(np.concatenate([np.r_[i,j] for i,j in PR])); print('videos envolvidos',len(U)); F={}
def poe(nm,f): x=np.full(N,np.nan,np.float32); x[U]=[f(i) for i in U]; F[nm]=x
LIMPA=re.compile(r'#\S+|@\S+|https?://\S+'); lim=lambda s:re.sub(r'\s+',' ',LIMPA.sub(' ',s.replace('\xa0',' '))).strip()
Lp={i:lim(Dt[i]) for i in U}; Sp={i:re.sub(r'\s+',' ',ST[i].replace('\xa0',' ')).strip() for i in U}
poe('duracao (log)',lambda i:np.log(max(du[i],1))); poe('ate 10 s',lambda i:du[i]<=10); poe('10 a 20 s',lambda i:10<du[i]<=20); poe('20 a 35 s',lambda i:20<du[i]<=35); poe('35 a 60 s',lambda i:35<du[i]<=60); poe('mais de 60 s',lambda i:du[i]>60)
poe('legenda: palavras',lambda i:min(40,len(Lp[i].split()))); poe('legenda vazia',lambda i:not Lp[i]); poe('hashtags',lambda i:len(HT[i])); poe('#fyp e parecidas',lambda i:any(h.startswith(('fyp','foryou','parati','viral')) for h in HT[i])); poe('tem texto na tela',lambda i:bool(Sp[i])); poe('texto na tela: palavras',lambda i:min(40,len(Sp[i].split())) if Sp[i] else np.nan)
SIT=re.compile(r"\bpov\b|\bwhen\b|\bquando\b|\bcuando\b|\bme (trying|when|after|before|if|at)\b|\btrying (to|not)\b|\bthat (one|moment)\b|\btfw\b",re.I); PER=re.compile(r'\?'); VOCE=re.compile(r"\b(you|your|voc[eê]|seu|sua|t[uú]|tu)\b",re.I); PART=re.compile(r"\b(part|parte|pt\.?|ep\.?|episode|day|dia) ?\d+",re.I); NEG=re.compile(r"\b(never|no one|nobody|not|don.?t|can.?t|nunca|ningu[eé]m|n[aã]o|no)\b",re.I); NUM=re.compile(r'^\W*\d'); EU=re.compile(r"\b(i|my|me|eu|meu|minha|yo|mi)\b",re.I); FAM=re.compile(r"\b(mom|mum|mother|dad|father|sister|brother|grandma|husband|wife|boyfriend|girlfriend|bf|gf|friend|friends|kids|son|daughter|m[aã]e|pai|amig[oa]s?|namorad[oa]|marido|esposa)\b",re.I); COMO=re.compile(r"\b(how|why|como|por ?qu[eê])\b",re.I); ESPERA=re.compile(r"\b(wait|watch|until|till|espera|at[eé] o fim|end)\b",re.I)
tudo=lambda i:(Sp[i]+' '+Lp[i]).strip(); tem=lambda i:bool(tudo(i))
for nm,rx in (('situacao (pov, when, me trying)',SIT),('pergunta',PER),('fala com voce',VOCE),('parte N, dia N',PART),('nao, nunca, ninguem',NEG),('comeca com numero',NUM),('eu, meu',EU),('familia, amigo, namoro',FAM),('como, por que',COMO),('espera, ate o fim',ESPERA)): poe(nm,lambda i,rx=rx:bool(rx.search(tudo(i))) if tem(i) else np.nan)
F['situacao na TELA']=np.full(N,np.nan,np.float32); F['situacao na TELA'][U]=[bool(SIT.search(Sp[i])) if Sp[i] else np.nan for i in U]
# som: proprio, popular na base nos 14 dias em volta, repetido do canal
dia=((ct-np.datetime64('2024-06-01'))/np.timedelta64(1,'D')).astype(int); G=collections.defaultdict(list); [G[x].append(k) for k,x in enumerate(mus) if x]; 
def pop(i): x=G.get(mus[i]); return np.log1p(sum(abs(dia[k]-dia[i])<=14 and au[k]!=au[i] for k in x[:4000])) if x else np.nan
poe('som usado por outros (log)',pop); poe('som proprio',lambda i:dono[i]==au[i]); poe('mesmo som de um dos 20 anteriores',lambda i:mus[i]!=0 and mus[i] in mus[max(ini[can[i]],i-20):i])
h=(ct.astype('datetime64[h]').astype(int)%24); [poe(f'hora UTC {a}-{a+5}',lambda i,a=a:a<=h[i]<a+6) for a in(0,6,12,18)]; wd=(ct.astype('datetime64[D]').astype(int)+3)%7; poe('fim de semana',lambda i:wd[i]>=5)
gap=np.full(N,np.nan); gap[1:]=(ct[1:]-ct[:-1])/np.timedelta64(1,'h'); gap[ini[:-1]]=np.nan; poe('horas desde o anterior (log)',lambda i:np.log1p(gap[i]))
R=[]
for nm,x in F.items():
    dc=collections.defaultdict(list); va,vb=[],[]
    for i,j in PR:
        if np.isfinite(x[i]):
            q=x[j]; q=q[np.isfinite(q)]
            if len(q)>=5: dc[can[i]].append(x[i]-q.mean()); va.append(x[i]); vb.append(q.mean())
    c=np.array([np.mean(v) for v in dc.values()])
    if len(c)<80: continue
    R.append((c.mean()/(c.std(ddof=1)/np.sqrt(len(c))),nm,len(va),len(c),np.mean(va),np.mean(vb),c.mean()))
print(f'{"":36s} {"estouros":>8s} {"canais":>6s} {"estouro":>8s} {"normais":>8s}  dif (canais iguais)  t'); [print(f'{nm:36s} {n:8d} {k:6d} {a:8.3f} {bb:8.3f}  {dd:+.3f}   {t:+.1f}') for t,nm,n,k,a,bb,dd in sorted(R,key=lambda z:-z[0])]
pickle.dump((PR,F,U,Lp,Sp),open('pares.pkl','wb'),4)
