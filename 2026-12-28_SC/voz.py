# voz do short de Cuba (so o narrador), com cache. python3 voz.py -> /tmp/cuba/timing.json e l*.npy
import sys,os,json,asyncio,hashlib,subprocess,time
import numpy as np
P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path[:0]=[REPO+'/kit']; import tts,pronuncia
B='/tmp/cuba'; SR=48000; A='pt-BR-AntonioNeural'
#      id     voz rate    pitch    antes  texto (antes = silencio antes da fala)
FALAS=[('n0',A,'+8%','-4Hz',.10,'Trump apertou o botão.'),
 ('v1',A,'+10%','-2Hz',.46,'Vó... isso foi trovão?'),
 ('n2',A,'+8%','-3Hz',.36,'Não. Foi bomba.'),
 ('n3',A,'+15%','-2Hz',.40,'Caças americanos atacaram o porto de Havana.'),
 ('n4',A,'+13%','-2Hz',.24,'Só que o escuro, em Cuba, começou muito antes.'),
 ('n5',A,'+16%','-2Hz',.26,'Em cinquenta e nove, a revolução derrubou um ditador... e ficou na cadeira dele.'),
 ('n6',A,'+15%','-2Hz',.24,'Um partido só. Os outros são proibidos. Isso é ditadura.'),
 ('n7',A,'+17%','-2Hz',.24,'Quem vai pra rua reclamar pode acabar preso. Uma ONG já conta mais de mil presos políticos.'),
 ('n8',A,'+15%','-2Hz',.24,'E mais de um milhão de pessoas fez a mala e foi embora.'),
 ('n9',A,'+17%','-2Hz',.24,'Este ano, os Estados Unidos barraram o petróleo, e a luz, que já faltava, some por até vinte horas.'),
 ('n10',A,'+15%','-2Hz',.26,'Trump diz que o alvo eram drones e mísseis. Cuba diz que é mentira.'),
 ('n11',A,'+17%','-2Hz',.24,'Em Miami, os exilados fizeram festa. Em Washington, gente dos dois partidos avisou: sem o Congresso, não pode.'),
 ('n12',A,'+9%','-3Hz',.36,'Dá pra discutir a bomba. A liberdade do povo cubano, não.'),
 ('n13',A,'+12%','-2Hz',.28,'Falar sem medo. Escolher quem manda. Ficar ou ir embora porque quer.'),
 ('n14',A,'+4%','-3Hz',.36,'Tomara que a próxima luz nessa janela... seja só o sol.'),
 ('n15',A,'+6%','-2Hz',.34,'E você? De que lado você está?')]
def edge(t,v,r,p):
    k=f'{B}/voz/'+hashlib.md5((t+v+r+p).encode()).hexdigest()
    if not os.path.exists(k+'.json'):
        for n in range(8):
            try: ws=asyncio.run(tts._edge_um(B+'/voz','tmp',pronuncia.falada(t,'pt'),v,r,p)); break
            except Exception as e: print('espera',type(e).__name__,str(e)[:80],flush=True); time.sleep(4*(n+1))
        else: raise SystemExit('TTS falhou')
        os.replace(B+'/voz/ltmp.mp3',k+'.mp3'); json.dump(pronuncia.volta_palavras(ws,t),open(k+'.json','w'))
    return k,json.load(open(k+'.json'))
def fala(t,v,r,p,maxv=.34):
    k,ws=edge(t,v,r,p); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',k+'.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float); x=x[:int((ws[-1][1]+ws[-1][2]+.16)*SR)]
    e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')); mudo=e<.006; C=[]; i=0; n=len(x)
    while i<n:
        if mudo[i]:
            j=i
            while j<n and mudo[j]: j+=240
            j=min(j,n); d=(j-i)/SR
            if i==0: C.append((0,max(0,j-int(.02*SR))))
            elif j<n and d>maxv: m=(i+j)//2; s=int((d-maxv)*SR/2); C.append((m-s,m+s))
            i=j
        else: i+=240
    o=[];q=0
    for a,b in C+[(n,n)]:
        s=x[q:a].copy(); f=min(240,len(s)//2)
        if f>2: s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
        o.append(s); q=b
    g=lambda t:t-sum(min(b/SR,max(t,a/SR))-a/SR for a,b in C); return np.concatenate(o),[[w,max(0,g(a)),g(a+d)-g(a)] for w,a,d in ws]
if __name__=='__main__':
    t=0; L={}
    for i,v,r,p,ant,tx in FALAS:
        y,ws=fala(tx,v,r,p); t+=ant; np.save(f'{B}/l_{i}.npy',y.astype(np.float32)); L[i]=dict(ini=round(t,3),dur=round(len(y)/SR,3),texto=tx,palavras=[[w,round(t+a,3),round(d,3)] for w,a,d in ws]); t+=len(y)/SR; print(i,L[i]['ini'],round(t,2),tx[:44])
    json.dump(L,open(B+'/timing.json','w'),ensure_ascii=False,indent=1); print('fim das falas',round(t,2))
