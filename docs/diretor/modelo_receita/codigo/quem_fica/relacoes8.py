# o que e DITO nos primeiros segundos: que tipo de fala segura; ler a frase da tela ou dizer outra coisa; ritmo; quando comeca de verdade
import warnings,re,pickle,json,glob; warnings.filterwarnings('ignore'); s=open('/tmp/ml/run/frases2.py').read().split("for n_ in M0:\n    a,b=M0[n_][i0]")[0]; exec(s)
v0=np.load('/tmp/ml/v0.npy'); p1=np.load('/tmp/ml/snap/pc1.npz'); 
vb_=np.load('/tmp/ml/vb.npy'); D={}
for a in glob.glob('/tmp/ml/falas/f*.jsonl'):
    for l in open(a):
        try: d=json.loads(l); D[('0' if '/f0' in a else '1')+d['v']]=d
        except Exception: pass
def le_(q,V):
    R=[]
    for x in V:
        d=D.get(q+str(x)); 
        if d is None: R.append(None); continue
        t=re.sub(r'\s+',' ',d.get('t') or '').strip(); p=re.findall(r"[a-zà-ÿ']+",t.lower()); W=d.get('w') or []; bom=len(p)>=3 and len(set(p))/len(p)>.45 and (d.get('lg') or -9)>-1.15 and (d.get('ns') or 0)<.65; R.append((t if bom else '',len(p) if bom else 0,W[0][0] if bom and W else 9.,sum(1 for w in W if w[0]<3)/3 if bom else 0.,d.get('l'),bom))
    return R
D0,D1=le_('0',v0),le_('1',vb_); ok0,ok1=np.array([d is not None for d in D0]),np.array([d is not None for d in D1]); print('com audio lido:',ok0.sum(),ok1.sum(),'| com fala de verdade: %.0f%% %.0f%%'%(np.mean([d[5] for d in D0 if d])*100,np.mean([d[5] for d in D1 if d])*100))
s0_=np.array([d[0].lower().replace('’',"'") if d else '' for d in D0]); s1_=np.array([d[0].lower().replace('’',"'") if d else '' for d in D1]); t00=np.array([d[2] if d else np.nan for d in D0],float); t11=np.array([d[2] if d else np.nan for d in D1],float); rt0=np.array([d[3] if d else np.nan for d in D0],float); rt1=np.array([d[3] if d else np.nan for d in D1],float); f0_,f1_=ok0&(s0_!=''),ok1&(s1_!='')
prt=lambda n_,a,b:print(f'   {n_:44s} {sal(y,a):+4.0f}|{sal(yb,b):+4.0f} (n {a.sum()}/{b.sum()})')
print('QUANDO a 1a palavra sai (medido na fala, nao no volume)'); [prt(n_,f0_&(t00>=a)&(t00<b),f1_&(t11>=a)&(t11<b)) for n_,a,b in(('ate 0,2 s',0,.2),('0,2 a 0,5 s',.2,.5),('0,5 a 1 s',.5,1),('1 a 2 s',1,2),('depois de 2 s',2,8))]; prt('ninguem fala',ok0&~f0_,ok1&~f1_)
print('RITMO: palavras por segundo nos 3 primeiros'); [prt(n_,f0_&(rt0>=a)&(rt0<b),f1_&(rt1>=a)&(rt1<b)) for n_,a,b in(('menos de 1,5',0,1.5),('1,5 a 2,5',1.5,2.5),('2,5 a 3,5',2.5,3.5),('3,5 a 4,5',3.5,4.5),('mais de 4,5',4.5,20))]
pal=lambda t:set(w for w in re.findall(r"[a-z']{3,}",t) if w not in('the','and','for','you','this','that','with','are','was'))
ig0=np.array([len(pal(a)&pal(b))/max(1,min(len(pal(a)),len(pal(b)))) if pal(a) and pal(b) else np.nan for a,b in zip(s0_,t0)]); ig1=np.array([len(pal(a)&pal(b))/max(1,min(len(pal(a)),len(pal(b)))) if pal(a) and pal(b) else np.nan for a,b in zip(s1_,tb)])
print('A VOZ LE A TELA?'); [prt(n_,f0_&F0&(ig0>=a)&(ig0<=b),f1_&Fb&(ig1>=a)&(ig1<=b)) for n_,a,b in(('diz outra coisa',0,.05),('um pouco igual',.06,.45),('le a frase',.46,1))]; prt('le a frase, e e situacao',f0_&F0&(ig0>.45)&(sit(M0)),f1_&Fb&(ig1>.45)&sit(MP)); prt('situacao na tela, voz diz outra coisa',f0_&F0&(ig0<.06)&sit(M0),f1_&Fb&(ig1<.06)&sit(MP)); prt('situacao na tela, ninguem fala',ok0&~f0_&F0&sit(M0),ok1&~f1_&Fb&sit(MP))
R2={'pergunta':r"\?",'cumprimento (oi gente, bem-vindo)':r"^\W*(hey|hi|hello|what's up|good (morning|evening)|welcome|yo)\b",'fala com voce':r"\b(you|your|you're|y'all)\b",'eu / meu':r"\b(i|i'm|my|me|i've|i'll)\b",'ordem (olha, para, vem, espera)':r"^\W*(look|stop|wait|watch|come|go|give|let|don't|get|put|take|check|try|listen)\b",'espanto (nao, meu deus, o que)':r"\b(oh my|no no|what the|oh no|wow|whoa|jesus|holy)\b",'comeca com "so" / "entao"':r"^\W*(so|okay|ok|alright|all right|now|well|and|but)\b",'isto e / este e':r"^\W*(this is|this|that's|these are|here's|here is|there's)\b",'quando / se':r"\b(when|if)\b",'por que / como / o que no comeco':r"^\W*(why|how|what|who|where|did|do|can|is|are|have)\b",'numero':r"\d|\b(one|two|three|four|five|ten|hundred|thousand|million)\b",'nao, nunca, pare':r"\b(not|no|never|don't|can't|won't|stop|didn't|isn't|ain't)\b",'dinheiro':r"[$]|\b(dollars?|money|buy|pay|price|free|bucks)\b",'ele / ela / eles':r"\b(he|she|they|his|her|him)\b",'conversa (pergunta e resposta)':r"\?\W+\w+",'chama alguem (mae, cara, mano)':r"\b(mom|dad|bro|dude|man|baby|sir|boy|girl|guys|bruh)\b",'passado (historia)':r"\b(was|were|had|went|said|told|got|came|did)\b",'voce sabia / adivinha':r"\b(did you know|guess|imagine|have you ever|you know)\b",'amor, coracao (musica)':r"\b(love|heart|baby|tonight|forever|girl)\b",'tem que / precisa':r"\b(have to|need|must|should|gotta|got to)\b"}
ib0,ib1=np.where(f0_)[0],np.where(f1_)[0]; so2=lambda E,F,M:np.column_stack([E,F,sit(M)]).astype(float); X0b,XPb=np.hstack([V0,so2(EV0,F0,M0)]),np.hstack([VP,so2(EVP,Fb,MP)]); out=[]
for n_,p in R2.items():
    a,b=np.array([bool(re.search(p,t)) for t in s0_[ib0]]).astype(float),np.array([bool(re.search(p,t)) for t in s1_[ib1]]).astype(float)
    if min(a.sum(),(1-a).sum())<22 or min(b.sum(),(1-b).sum())<12: out.append((-99,0,n_,0,0,sal(y[ib0],a>0),sal(yb[ib1],b>0),a.sum(),b.sum())); continue
    P_1,P_2=aipw(X0b[ib0],a,y[ib0]-1.),aipw(XPb[ib1],b,yb[ib1]-1.); s_=lambda z:(z.mean()*100,z.std()/len(z)**.5*100); (u,su),(v_,sv_)=s_(P_1),s_(P_2); G,sg=cz(u,su,v_,sv_); out.append((G,sg,n_,u,v_,sal(y[ib0],a>0),sal(yb[ib1],b>0),a.sum(),b.sum()))
out.sort(key=lambda t:-t[0]); print(f'TIPO DE FALA: efeito contra as outras falas, mesmo visual, som e frase (n {len(ib0)}/{len(ib1)}); saldo de quem fala {sal(y[ib0],np.ones(len(ib0),bool)):+.0f}|{sal(yb[ib1],np.ones(len(ib1),bool)):+.0f}'); [print(f'   {n_:44s} {u:+4.0f}|{v_:+4.0f} juntas {G:+5.1f} +-{sg:.1f} {"***" if abs(G)>4*sg else "**" if abs(G)>3*sg else "*" if abs(G)>2*sg else "   "} saldo {s1:+.0f}|{s2:+.0f} n {na:.0f}/{nb_:.0f}' if G>-90 else f'   (poucos) {n_:35s} saldo {s1:+.0f}|{s2:+.0f} n {na:.0f}/{nb_:.0f}') for G,sg,n_,u,v_,s1,s2,na,nb_ in out]
