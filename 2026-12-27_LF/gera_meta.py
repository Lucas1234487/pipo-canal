# decupagens, capitulos, meta, licencas, legenda .srt e miniaturas a partir do render.py/edl.py
import sys,json,os,re,hashlib,subprocess
sys.argv=['x','n']; import render as V
P=V.WD; R=V.R; L=V.L; RL=V.RL; C=V.CAPS
cat=json.load(open(V.B+'/cat.json')); art=json.load(open(V.B+'/arte.json'))
j=lambda o,f:json.dump(o,open(f'{P}/{f}','w'),ensure_ascii=False,indent=1)
r2=lambda x:round(x,2)
def desc(k):
    if k=='ESTAMPA': return 'estampa surpresa do canal: calendário de outubro de 1582 pulando do 4 para o 15'
    if k=='FIM': k='vnasa'
    if k=='vnasa': return 'a Terra vista da Estação Espacial'
    if k[0]=='v': return 'vídeo real: '+', '.join(cat[k[1:]]['tags'].split(', ')[:4])
    a=art[k]; return f"{a['t']} ({a['autor']})"
cap_ini=[0.0]+[a for a,b,c in V.CARDS]; cap_fim=cap_ini[1:]+[V.TOTAL]
GRAND={0,3,9,14,33,59,61,75,79,87,95,108,118,121}
gs=[r2(V.SHOTS[k][0]/30) for k in sorted(GRAND)]
PERG=["O que aconteceu na noite de 4 de outubro de 1582?","Por que dezembro, que quer dizer dez, é o mês doze?","O que uma guerra tem a ver com o Ano-Novo?","Como um ano teve 445 dias?","Como onze minutos viram dez dias?","O povo saiu mesmo na rua pedindo os dias de volta?","Quem decidiu que o ano acaba em 31 de dezembro?"]
REG=["Quem escolheu essa meia-noite?","Faltava um empurrão, e ele veio de um muro.","O calendário tinha um defeito pior, e gente poderosa gostava dele.","Sobrou um erro de onze minutos.","O papa não mandava em todo mundo.","Então, quem decidiu?","E a semana, por que tem sete dias?"]
REC=["Dez dias foram apagados por ordem do papa.","O ano romano abria em março.","A posse dos cônsules foi para 1º de janeiro por causa da guerra na Hispânia.","César pagou a dívida num ano de 445 dias.","O calendário juliano errava 11 minutos por ano; em 1582 cortaram dez dias.","Os motins dos onze dias quase com certeza são mito.","Uma soma de decisões políticas; no céu, é uma noite qualquer."]
caps=[]
for c in range(7):
    tr=[]
    for i,l in enumerate(RL):
        if l['cap']!=c: continue
        a=V.bounds[i] if tr or c==0 else cap_ini[c]; b=V.bounds[i+1]
        if i+1<V.N and RL[i+1]['cap']!=c: b=cap_fim[c]
        el=[]; ds=[]
        for k,(f0,f1,key,o,ii) in enumerate(V.SHOTS):
            if ii!=i or key=='CARD': continue
            z=o.get('z',(1,1.05)); f=o.get('f',(.5,.5)); f2=o.get('f2',f); ds.append(desc(key))
            if key=='FIM': key='vnasa'
            el.append(dict(id=key,tipo='midia',arquivo='estampa_cena_1920x1080.png' if key=='ESTAMPA' else 'midia/'+os.path.basename(V.path(key)),licenca_id=key,recorte='2.39:1 dentro do quadro 16:9',plano='fundo',camada=len(el)+1,entra_em=r2(f0/30),sai_em=r2(f1/30),estado=desc(key),movimento=dict(de=dict(zoom=z[0],x=f[0],y=f[1]),para=dict(zoom=z[1],x=f2[0],y=f2[1]),velocidade='lenta',easing='suave')))
        t=dict(id=l['trecho'],inicio=r2(a),fim=r2(b),fala=' '.join(l['text'].split()[:8]),fala_idx=i,enquadramento='geral',camera=dict(tipo='zoom',de=dict(zoom=1.0,x=.5,y=.5),para=dict(zoom=1.05,x=.5,y=.5)),lugar='sem cenário: vídeo real, pintura, gravura ou escultura em tela cheia',luz='tratamento único: sombra fria, luz âmbar, grão leve',elementos=el,sfx=[],liga_com='fusão curta',foco_espectador=ds[0],shots=ds)
        if any(V.SHOTS[k][4]==i for k in GRAND): t['cena_grandiosa']=True
        if 'tela' in l: t['texto_tela']=[dict(texto={'pt':l['tela']['pt']},em=r2(next(x[0] for x in V.TELAS if x[2]==l['tela']['pt'])),posicao=dict(x='esquerda',y=.8),tamanho='médio, serifada, 1 linha')]
        if i in(0,V.N-1):
            fim=i>0; g='na marca do canal: a espiga ecoa, estoura e vira pipoca, enquanto o narrador convida' if fim else 'aparece pequena ao lado da vela e some'
            el.append(dict(id='pipo',tipo='personagem',escala=.18,plano='frente',camada=9,posicao=dict(x=.92,y=.78),pose='em_pe',expressao='curiosa',olhar='o público' if fim else 'a vela',acao=g))
            t['pipo']=dict(onde='canto inferior direito, pequena, fora do assunto',reacao=g,arco='fecha' if fim else 'abre',**({'gesto_final':g} if fim else {}))
        tr.append(t)
    f=f'decupagem_cap{c:02d}.json'
    j({'formato':'16:9','pilar':'LF','capitulo':c,'titulo':C[c],'legenda_16x9':{'fixa':'baixo','faixa_y':[.88,.97],'regra':'uma linha na faixa preta de baixo; nunca sobre a imagem'},'estilo':'curta: mídia real em tela cheia, 2.39:1, um movimento lento por plano','cast':[dict(id='pipo',nome='Pipo',especie='pipo',escala_base=.18,roupa='espiga amarela de sempre',folha_poses='kit2d/poses.py')],'trechos':tr},f)
    d=dict(n=c,titulo=C[c],inicio=r2(cap_ini[c]),fim=r2(cap_fim[c]),pergunta=PERG[c],re_gancho=REG[c],arquivo=f,recompensa=REC[c])
    if c==6: d['final']=True
    caps.append(d)
K=[('k1','C0T1','C0T5','short','a noite que pulou de quinta, 4, para sexta, 15: gancho e virada em 35 s','Quinta-feira, 4 de outubro de 1582. No dia seguinte, era dia 15.','Esses dias não existiram.'),
('k2','C1T1','C1T6','longo','dezembro quer dizer dez e é o mês doze: todo mundo conhece os nomes e ninguém fez a conta','Dezembro quer dizer dez. Então por que é o mês doze?','Um pedaço do ano sem nome de mês.'),
('k3','C2T1','C2T8','longo','o Ano-Novo em 1º de janeiro nasceu de uma briga por um muro','O ano começa em 1º de janeiro por causa de um muro.','O começo do ano andou por causa da pressa de uma guerra.'),
('k4','C3T5','C3T9','short','o ano de 445 dias','Já existiu um ano com 445 dias.','Imagine esperar o ano novo, e o ano não acabar.'),
('k5','C4T9','C4T12','short','como apagaram dez dias, e a conta com vencimento que ganhou prazo','Um médico descobriu como consertar o tempo. Faltava apagar dez dias.','A semana nem percebeu.'),
('k6','C5T4','C5T8','longo','o motim mais famoso do calendário quase com certeza é mito; o cartaz de Hogarth é a prova na tela','A multidão pedia onze dias de volta. Quase com certeza, isso nunca aconteceu.','Os historiadores procuraram os motins e não acharam.')]
pos={l['trecho']:i for i,l in enumerate(RL)}
cc=[dict(id=a,de=b,ate=c,revisor=d,por_que=e,abertura=f,fecho=g,duracao_estimada_s=round(L[pos[c]]['start']+L[pos[c]]['dur']-V.bounds[pos[b]],1)) for a,b,c,d,e,f,g in K]; print([(x['id'],x['duracao_estimada_s']) for x in cc])
ct=R['contrato_longo']
j(dict(tipo='curta',genero=ct['genero'],formato='16:9',capitulos_ligados=True,promessa_0_10=ct['promessa_0_10'],loop_grande=ct['loop_grande'],short_origem=None,duracao_estimada_s=r2(V.TOTAL),duracao_s=r2(V.TOTAL),tempos='reais (timing.json)',cenas_grandiosas_s=gs,capitulos=caps,cortes_candidatos=cc),'capitulos.json')
# licencas
usa={}
for f0,f1,k,o,i in V.SHOTS:
    if k=='FIM': k='vnasa'
    if k!='CARD': usa.setdefault(k,[]).append(RL[i]['trecho'])
lic=[]
for k,u in sorted(usa.items()):
    if k=='ESTAMPA':
        lic.append(dict(id=k,arquivo='estampa_cena_1920x1080.png',onde_usa=u[0],fonte_url='https://id.rijksmuseum.nl/200419748',autor='PipoPop (arte própria sobre gravura de Anton Eisenhoit)',licenca='PD',licenca_url='https://creativecommons.org/publicdomain/mark/1.0/',credito='Base: Portret van paus Gregorius XIII, Anton Eisenhoit: Rijksmuseum. Fontes Archivo, Space Grotesk, IBM Plex Mono e UnifrakturCook (OFL)')); continue
    d=dict(id=k,arquivo='midia/'+os.path.basename(V.path(k)),onde_usa=', '.join(dict.fromkeys(u)))
    if k=='vnasa': d.update(fonte_url='https://images.nasa.gov/details/jsc2021m000138_4K_Earth_Views_Extended_Cut_for_Earth_Day_%202021_210422-4KMP4',autor='NASA/JSC',licenca='PD',licenca_url='https://www.nasa.gov/nasa-brand-center/images-and-media/',credito='4K Earth Views: NASA/JSC')
    elif k[0]=='v': h=cat[k[1:]]; d.update(fonte_url=h['url'],autor=h['autor'],licenca='Pixabay',licenca_url='https://pixabay.com/service/license-summary/',credito=h['autor']+' / Pixabay',banco='pixabay',data='2026-12-22',licenca_texto='')
    else:
        a=art[k]; lc,lu,ac={'a':('PD','https://www.artic.edu/image-licensing','Art Institute of Chicago'),'c':('CC0','https://creativecommons.org/publicdomain/zero/1.0/','The Cleveland Museum of Art'),'r':('PD','https://creativecommons.org/publicdomain/mark/1.0/','Rijksmuseum')}[k[0]]
        d.update(fonte_url='https://id.rijksmuseum.nl/'+k[1:] if k[0]=='r' else a['url'],autor=a['autor'],licenca=lc,licenca_url=lu,credito=f"{a['t']}, {a['autor']}: {ac}")
    lic.append(d)
j(lic,'licencas.json'); print(len(lic),'midias')
# legenda
def ts(x): return f"{int(x//3600):02d}:{int(x//60)%60:02d}:{int(x)%60:02d},{int(x*1000)%1000:03d}"
open(P+'/legenda_pt.srt','w').write('\n'.join(f"{n}\n{ts(a)} --> {ts(b)}\n{t}\n" for n,(a,b,t) in enumerate(V.LEG,1)))
mm=lambda x:f"{int(x)//60}:{int(x)%60:02d}"
tsl=[f"{mm(c['inicio'])} {c['titulo']}" for c in caps]
aut=sorted({cat[k[1:]]['autor'] for k in usa if k[0]=='v' and k!='vnasa'},key=str.lower)
obras='; '.join(f"{art[k]['t']} ({art[k]['autor'].split(' (')[0].replace('prentmaker: ','').replace('draftsman ','')})" for k in ('a80830',))
desc_=("Em 4 de outubro de 1582, milhões de pessoas foram dormir numa quinta-feira e acordaram na sexta, dia 15. Dez dias foram apagados do calendário. E não foi a primeira vez que alguém mexeu no tempo: a data em que o mundo comemora o Ano-Novo nasceu da pressa de uma guerra, na Hispânia, em 153 antes de Cristo.\n\nCapítulos:\n"+'\n'.join(tsl)+
"\n\nFontes: texto da bula Inter gravissimas (bsswebsite.me.uk) e Library of Congress; Universidade de Chicago (LacusCurtius e Encyclopaedia Romana); US Naval Observatory; EBSCO; Ordem do Carmo; New Advent; Herodote.net; National Geographic Brasil; History.com; History Today; Robert Poole, Give us our eleven days (Universidade de Cumbria); timeanddate.com; Universidade Estadual de Michigan (Seventeen Moments); Biblioteca Presidencial da Rússia; IFLScience; Wikipedia. O ano de 445 dias aparece como 446 em algumas contagens. O calendário de dez meses é tradição romana, discutida por historiadores.\n"
"Obras em domínio público ou CC0: Art Institute of Chicago (Hogarth, Batoni, medalha de Gregório XIII, moeda de Jano), The Cleveland Museum of Art (Piranesi, Mino da Fiesole, livros de horas, bustos romanos) e Rijksmuseum (retratos de Teresa de Ávila, Carlos IX e Gregório XIII; o Neva no inverno). Terra vista do espaço: NASA/JSC. A NASA não patrocina nem endossa este vídeo.\nVídeos: Pixabay ("+', '.join(aut)+"). As cenas filmadas são ilustrativas. Trilha original do canal. Narração com voz de IA.\n\n#PipoPop #História #Calendário #AnoNovo #Curiosidades")
up=P+'/upload.mp4'; sha=hashlib.sha256(open(up,'rb').read()).hexdigest() if os.path.exists(up) else None
mv=json.load(open(P+'/meta.json')).get('miniaturas'); ES=next(q for q in V.SHOTS if q[2]=='ESTAMPA'); ufb=P+'/upload_fb.mp4'
card=sum(b-a for a,b,c in V.CARDS)
j(dict(pilar='LF',formato='longo',formato_tela='16:9',tipo='curta',genero=ct['genero'],estilo='curta_midia_real',lang_audio='pt',voz='pt-BR-AntonioNeural',rotatividade='alta',titulo=R['titulo'],descricao=desc_,comentario_fixado=R['comentario_fixado'],hashtags=R['hashtags'],horario='2026-12-27T11:00:00-03:00',acessorio_pipo=None,
 melhoria_aplicada='V2: narração mais rápida, marca da Pipo nos capítulos, estampa surpresa e encerramento falado. Primeiro curta cinematográfico. Responde ao "parece desenho": só vídeo real, pintura, gravura e escultura, 2.39:1, tratamento de cor único com grão, trilha original com silêncio nas viradas, legenda fora da imagem.',
 capitulos_timestamps=tsl,cenas_grandiosas_s=gs,cena_estampa_s=r2(ES[0]/30+.5),cena_estampa_nota='corte seco de 1,8 s; a estampa fica na tela de %.2f a %.2f s'%(ES[0]/30,ES[1]/30),estampa=dict(nome='OUTUBRO 1582 TOUR',cena='estampa_cena_1920x1080.png',costas='estampa_costas_4500x5400.png'),pipo_na_estampa='detalhe',encerramento=dict(inicio_s=r2(V.SHOTS[-1][0]/30),fala=RL[-1]['text'],fala_fb=R['fala_fb'],motivo='pedido do Lucas em 22/12: narrador convida a curtir, seguir, comentar e sugerir tema'),upload_facebook='upload_fb.mp4',upload_fb_sha256=hashlib.sha256(open(ufb,'rb').read()).hexdigest() if os.path.exists(ufb) else None,tela_final=R['tela_final'],
 chamada_cortes=dict(dur_s=3,chamada='siga',fala='Siga o PipoPop pra ver a história por trás do comum.',tela='Siga o PipoPop',fala_fb='Siga o PipoPop pra ver a história por trás do comum.'),
 miniaturas=mv,
 e_musica=dict(yt='trilha original feita por código (som.py), sem material de terceiros'),duracao_estimada_s=r2(V.TOTAL),duracao_s=r2(V.TOTAL),cobertura_imagem_real=round(1-card/V.TOTAL,2),cobertura_nota='O resto são os 6 cartões de capítulo. A cobertura soma vídeo filmado e reproduções de obras e documentos.',upload_sha256=sha,som_pipo_longo=False),'meta.json')
V.T['total']=V.TOTAL; json.dump(V.T,open(P+'/timing.json','w'),ensure_ascii=False)
j(dict(formato='16:9',N=int(V.TOTAL*30),shots=[],music='trilha_fundo.mp3',music_nota='mixagem pronta por som.py (nao usar compose.py)',shot_whoosh=None,sfx=[],som_pipo_longo=False),'events.json')
print(len(desc_),V.TOTAL,tsl)
