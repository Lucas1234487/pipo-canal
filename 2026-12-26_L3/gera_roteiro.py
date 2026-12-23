import json,os
from roteiro_fonte import L,CAPS,FALA_FB
D=os.path.dirname(os.path.abspath(__file__)); n={}; lines=[]
for i,(c,t,p,tela) in enumerate(L):
    n[c]=n.get(c,0)+1; d=dict(text=t,pause=p,cap=c,trecho=f"C{c}T{n[c]}")
    if i+1<len(L) and L[i+1][0]!=c: d['pause']=round(p+2.2,2)   # cartao de capitulo de 2,4 s
    if tela: d['tela']={'pt':tela[0],**({'sub':tela[1]} if tela[1] else {})}
    lines.append(d)
T='50 milhões de bilhetes. Só um é o seu.'; Q='Dá pra ganhar da loteria?'
r=dict(lang='pt',formato='16:9',tipo_longo='3d',formato_longo='L-ENSAIO',voz='pt-BR-AntonioNeural',rate='+4%',pitch='-3Hz',
 voz_motivo='mesma voz e mesmo ritmo do longo de 27/12 (tts.acelera soma o +8)',lead=.25,trim=True,
 tema='A matemática da loteria: 1 em 50 milhões, e as duas vezes em que alguém achou o furo',titulo=T,
 hashtags=['#PipoPop','#MegaDaVirada','#Matemática','#Curiosidades','#História'],estilo='papercraft_isometrico',
 estilo_motivo='sábado 3D; favorito nº 1 do Lucas; o assunto é papel, então o mundo é de papel',
 cuidados='sem marca da Caixa nem desenho do volante oficial; sem incentivo a apostar; sorteio é 1º/1/2027 às 11h; pilha de 5 km é conta nossa com folha de 0,1 mm; o líder do grupo de 1992 não é nomeado',
 pauta=dict(tema='Mega da Virada e probabilidade',genero='everyday-things-math',tendencia=dict(fonte='Mega da Virada 2026, prêmio estimado em mais de R$ 1 bilhão (O Tempo 01/12/2026; Folha de Pernambuco 03/12/2026)',sinal='assunto da semana de 26/12; apostas até 31/12 às 22h')),
 contrato_longo=dict(genero='everyday-things-math',tipo='3d',capitulos_ligados=True,short_origem=None,promessa_0_10='uma pilha de 50 milhões de bilhetes mais alta que o Pico da Neblina',loop_grande=Q,
  pipo_trama='assinatura discreta de papel: aparece pequena na fila no capítulo 0 e no fecho; sem fala',narrador='pt-BR-AntonioNeural'),
 pra_quem_manda='quem está organizando o bolão da firma',comentario_fixado='O que você faria se a sua folha fosse a premiada?',palavras_pt=sum(len(l[1].split()) for l in L),fala_fb=FALA_FB,lines=lines)
json.dump(r,open(D+'/roteiro.json','w'),ensure_ascii=False,indent=1)
m=[f'# {T}','','**Longo 3D, sábado 26/12, 11:00.** Papercraft isométrico.','']
for k,t in enumerate(CAPS): m+=[f'## {k+1}. {t}','',' '.join(l[1] for l in L if l[0]==k),'']
open(D+'/roteiro_leitura.md','w').write('\n'.join(m))
print(len(L),'falas',r['palavras_pt'],'palavras')
