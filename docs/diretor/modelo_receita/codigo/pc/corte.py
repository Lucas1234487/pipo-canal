"""Nota de corte alta com a mistura de hoje (Lucas, 02/01/2027: "Usa a nota de corte alta"). Mede o corte e o que esperar dele, so nas partes 0-3.
A mistura so sabe ordenar videos do MESMO canal, entao a nota de um video e: soma das 7 notas dele menos a media dele com 5 videos comuns do canal (a mesa).
Passa quem tiver nota igual ou maior que o corte. O corte e o dos 12,8 aprovados a cada 100 mesas (2,13% dos videos), a opcao mais exigente do teste do voto.
Nao abre a parte 4. Grava em ~/pipo_ml/estouro/corte_estouro_v2.json. Uso: python corte.py"""
import os,json,warnings; warnings.filterwarnings('ignore')
import numpy as np
import estouro_busca as EB
from estouro_dados import *

FRACAO=12.8/600   # parte dos videos que passa
REAL=1/73         # na faixa de canal nosso, 1 video a cada 73 estoura (ESTOURO.md); nas mesas e 1 a cada 6
PLANO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','resultados',f'prova_plano_{ALVO}.json')

def main():
    P=json.load(open(PLANO,encoding='utf-8')); d=EB.dados(); S=np.zeros((d.ng,Q)); desvio={}
    for n,peso in P['contas'].items():
        f=os.path.join(EB.OOF,f'{n}__tudo'.replace(' ','_').replace('/','_')+'.npy'); f=f if os.path.exists(f) else os.path.join(EB.OOF,n+'.npy')
        M=np.load(f).astype(np.float64).reshape(-1,Q); M=M-M.mean(1,keepdims=True); desvio[n]=float(M.std()); S+=peso*M/M.std()
    escala=float(S.std()); S/=escala; estouro=np.zeros(S.shape,bool); estouro[:,0]=True
    def mede(passa,onde):   # onde = quais mesas contam
        a,e=passa[onde],estouro[onde]; pe=a[e].mean(); pn=a[~e].mean(); passam=pe*REAL+pn*(1-REAL)
        return dict(mesas_6_aprovados=float(a[e].sum()/max(a.sum(),1)),passa_estouro=float(pe),passa_comum=float(pn),vida_real_aprovados=float(pe*REAL/max(passam,1e-12)),ideias_por_aprovada=float(1/max(passam,1e-12)))
    corte=float(np.quantile(S,1-FRACAO))
    # conferencia: o corte tirado de 3 partes e medido na 4a
    cruzado=np.zeros(S.shape,bool); partes=[]
    for k in range(4):
        c=float(np.quantile(S[d.fd!=k],1-FRACAO)); cruzado[d.fd==k]=S[d.fd==k]>=c; partes.append(c)
    todas=np.ones(d.ng,bool); T=mede(cruzado,todas); N=mede(cruzado,d.nossa.astype(bool)); por=[mede(cruzado,d.fd==k)['mesas_6_aprovados'] for k in range(4)]
    print(f'corte: {corte:.3f} (nas 4 partes: '+', '.join(f'{c:.3f}' for c in partes)+')')
    print(f'passam {100*cruzado.mean():.2f}% dos videos')
    for nome,R in(('todos os canais',T),('canal do nosso tamanho',N)):
        print(f"{nome}: nas mesas (1 em 6) estouram {100*R['mesas_6_aprovados']:.1f}% dos aprovados; na vida real (1 em 73) uns {100*R['vida_real_aprovados']:.1f}%; passa 1 ideia a cada {R['ideias_por_aprovada']:.0f}")
    print('por parte, estouro entre os aprovados: '+', '.join(f'{100*x:.1f}%' for x in por))
    json.dump(dict(corte=corte,corte_por_parte=partes,desvio=desvio,escala=escala,pesos=P['contas'],todos=T,nosso_tamanho=N),open(cam(f'corte_{ALVO}_{VER}.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
if __name__=='__main__': main()
