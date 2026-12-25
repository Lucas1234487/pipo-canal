import json
from roteiro_fonte import *
n={};lines=[]
for c,tp,pt,p,en,img,tela in L:
    n[c]=n.get(c,0)+1; d=dict(text=pt,pause=p,cap=c,trecho=f"C{c}T{n[c]}",tipo=tp,imagem=img)
    if isinstance(tela,tuple): d['tela']={'pt':tela[0],**({'sub':tela[1]} if tela[1] else {})}
    lines.append(d)
for a,b in zip(lines,lines[1:]):
    if b['cap']!=a['cap'] and a['cap']: a['pause']=round(a['pause']+2.2,2)   # cartão de capítulo
r=dict(lang='pt',formato='16:9',tipo_longo='animacao',formato_longo='L-ENSAIO',voz='pt-BR-AntonioNeural',rate='+4%',pitch='-3Hz',voz_motivo='narrador fixo do canal',lead=.12,trim=True,
 tema='promessa de Ano-Novo, da Babilônia ao estudo sueco',titulo=TIT,hashtags=['#PipoPop','#AnoNovo','#História','#Curiosidades','#Janeiro'],
 estilo='misto_acervo',estilo_motivo='decisão do Lucas em 25/12: animação própria só nos 3 trechos que viram short; o resto é imagem e vídeo de acervo',
 cuidados='rei: "um texto babilônico manda", dois tapas, lágrima no segundo, há dúvida se acontecia; Jano: caras iguais, ligação com o mês é tradicional; estudo sueco: disseram que cumpriram, sem causa; babilônios e emprestado: "contam que"',
 contrato_longo=dict(genero='everyday-things-history',tipo='animacao',capitulos_ligados=True,short_origem=None,promessa_0_10='um texto manda dar um tapa no rei',loop_grande='Por que a gente promete justo nessa noite?',pipo_trama='ao fundo dos 3 trechos animados, cada um com história própria; sem fala',narrador='pt-BR-AntonioNeural',proximo_longo='longo de sábado, 02/01/2027'),
 pra_quem_manda='quem fez promessa ontem à noite e já está com medo de fevereiro',comentario_fixado='Qual palavra você vai trocar na sua promessa?',palavras_pt=sum(len(l[2].split()) for l in L),fala_fb=FALA_FB,lines=lines)
json.dump(r,open(P+'/roteiro.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(voice='en-US-AndrewMultilingualNeural',rate='+10%',pitch='-2Hz',lines=[l[4] for l in L]),open(P+'/roteiro_en.json','w'),ensure_ascii=False,indent=1)
m=[f'# {TIT}','','Longo de sexta, 01/01/2027, 11h. Um fio só: por que a gente promete justo nessa noite?','','**[SHORT]** = animação própria. **[ACERVO]** = imagem ou vídeo de licença livre (lista em `acervo.md`).','']
for k,t in enumerate(CAPS):
    m+=[f'## {k}. {t}','']
    for l in lines:
        if l['cap']==k: m+=[f"- **[{'ACERVO' if l['tipo']=='acervo' else 'SHORT '+l['tipo'][6:]}]** {l['trecho']} {l['text']}"+(f" _(imagem: {l['imagem']})_" if l['tipo']=='acervo' else '')]
    m+=['']
open(P+'/roteiro_leitura.md','w').write('\n'.join(m)+'\n'); print(r['palavras_pt'],'palavras',CENAS)
