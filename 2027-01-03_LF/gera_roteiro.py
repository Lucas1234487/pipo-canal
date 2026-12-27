# roteiro.json, roteiro_en.json e roteiro_leitura.md a partir de roteiro_fonte.py
import json
from roteiro_fonte import *
lines=[]; n={}
for c,i,pt,p,en,tela in L:
    n[c]=n.get(c,0)+1; d=dict(text=pt,pause=p,cap=c,id=i,trecho=f'C{c}T{n[c]}',tipo='animacao'); d.update({'tela':{'pt':tela}} if tela else {}); lines.append(d)
for a,b in zip(lines,lines[1:]):
    if b['cap']!=a['cap']: a['pause']=round(a['pause']+.55,2)      # porta entre vagas
r=dict(lang='pt',formato='16:9',tipo_longo='curta',formato_longo='L-LISTA',voz='pt-BR-AntonioNeural',rate='+7%',pitch='-2Hz',voz_motivo='narrador fixo do canal',lead=.12,trim=True,
 tema='sete empregos estranhos que existiram de verdade, contados como anúncio de vaga',titulo=TIT,hashtags=['#PipoPop','#História','#Curiosidades','#Profissões','#Trabalho'],
 estilo='pipopop',estilo_motivo='o mesmo traço dos shorts que o Lucas aprovou em 25 e 26/12; 3 das 7 vagas reaproveitam os shorts (cutucador, dentista, farejador)',
 cuidados='eremita no bar: "dizem"; 357 dentes num dia: "dizia ele"; Roland: tamanho da terra varia (30, 99 ou 110 acres) e não se sabe ao certo qual rei; ervilha e vara: nem todo despertador esperava o cliente levantar; piada com o ofício, nunca com pobreza ou fé',
 contrato_longo=dict(genero='everyday-things-history',tipo='curta',capitulos_ligados=True,short_origem='2026-12-30_SB, 2027-01-08_SA, 2027-01-10_SA',promessa_0_10='um homem ganhou terra de um rei para pular, assobiar e soltar um pum',loop_grande='Qual dessas sete vagas você aceitaria?',pipo_trama='a Pipo procura emprego: tenta cada vaga e é dispensada, até a última, em que ela estoura pipoca e é contratada',narrador='pt-BR-AntonioNeural',proximo_longo='quarta, 06/01/2027'),
 pra_quem_manda='aquele amigo que reclama do emprego toda segunda',comentario_fixado='Qual vaga você aceitava? Responde só com o número, de 1 a 7. 👇',palavras_pt=sum(len(l[2].split()) for l in L),fala_fb=FALA_FB,lines=lines)
json.dump(r,open(P+'/roteiro.json','w'),ensure_ascii=False,indent=1); json.dump(dict(voice='en-US-AndrewMultilingualNeural',rate='+10%',pitch='-2Hz',lines=[l[4] for l in L]),open(P+'/roteiro_en.json','w'),ensure_ascii=False,indent=1)
m=[f'# {TIT}','','Longo de domingo, 03/01/2027, 11h. Cada capítulo é um anúncio de vaga. A pergunta que segura até o fim: qual você aceitaria?','']
for k,t in enumerate(CAPS): m+=[f'## {t}','']+[f"- {l['text']}"+(f" _(na tela: {l['tela']['pt']})_" if 'tela' in l else '') for l in lines if l['cap']==k]+['']
open(P+'/roteiro_leitura.md','w').write('\n'.join(m)+'\n'); print(r['palavras_pt'],'palavras')
