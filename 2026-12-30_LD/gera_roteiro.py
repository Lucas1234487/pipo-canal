import json
from roteiro_fonte import L,CAPS,P,FALA_FB
n={};lines=[]
for c,pt,p,en,tela in L:
    n[c]=n.get(c,0)+1; d=dict(text=pt,pause=p,cap=c,trecho=f"C{c}T{n[c]}")
    if tela: d['tela']={'pt':tela[0],**({'sub':tela[1]} if tela[1] else {})}
    lines.append(d)
for a,b in zip(lines,lines[1:]):   # espaço do cartão de capítulo
    if b['cap']!=a['cap']: a['pause']=round(a['pause']+(3.2 if a['cap'] else .4),2)
r=dict(lang='pt',formato='16:9',tipo_longo='dark',formato_longo='L-ENSAIO',voz='pt-BR-AntonioNeural',rate='+4%',pitch='-3Hz',voz_motivo='narrador fixo do canal; mesma leitura aprovada no longo de 27/12',lead=.12,trim=True,
 tema='Ano-Novo, calendários e a linha da data',titulo='Por que o mundo não faz Ano-Novo no mesmo dia?',hashtags=['#PipoPop','#AnoNovo','#Curiosidades','#História','#Geografia'],estilo='curta_midia_real',
 estilo_motivo='quarta dark (LD): imagem e vídeo reais em tratamento escuro, com 3 lutas nossas em estilo estampa',
 cuidados='2019 é pelo calendário etíope, sem sugerir atraso; três datas contam só lugares habitados; Kiribati cortou o dia só nas ilhas do leste',
 pauta=dict(tema='Por que o mundo não faz Ano-Novo no mesmo dia',genero='everyday-things-history',tendencia=dict(fonte='semana da virada; tema e ganchos aprovados pelo Lucas (docs/diretor/aval/semana_2026-12-30.md)',sinal='semana da virada do ano'),atencao=dict(aposta=2,provado=1,nome=2,bar=2,virada=2)),
 contrato_longo=dict(genero='everyday-things-history',tipo='dark',capitulos_ligados=True,short_origem=None,promessa_0_10='um país que ainda está em 2019',loop_grande='Quem decide que dia é hoje?',
  pipo_trama='ao fundo das três lutas, tentando comemorar o Ano-Novo dela na hora certa; sem fala',narrador='pt-BR-AntonioNeural',proximo_longo='Por que a gente faz promessa no Ano-Novo?'),
 pra_quem_manda='quem acha que o mundo inteiro vira o ano junto',tela_final={'pt':'E por que a gente faz promessa justo nessa noite?'},
 comentario_fixado='Que dia você apagaria do calendário?',palavras_pt=sum(len(l[1].split()) for l in L),fala_fb=FALA_FB,lines=lines)
json.dump(r,open(P+'/roteiro.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(voice='en-US-AndrewMultilingualNeural',rate='+10%',pitch='-2Hz',lines=[l[3] for l in L]),open(P+'/roteiro_en.json','w'),ensure_ascii=False,indent=1)
m=['# Por que o mundo não faz Ano-Novo no mesmo dia?','','**Longo de quarta, 30/12, 11h.** Um fio só: quem decide que dia é hoje?','']
for k,t in enumerate(CAPS): m+=[f'## {k}. {t}','',' '.join(l[1] for l in L if l[0]==k),'']
open(P+'/roteiro_leitura.md','w').write('\n'.join(m)+'\n')
