# decupagens, capitulos, meta, licencas, legenda .srt do longo e pacote dos 3 shorts. python3 gera_meta.py
import sys,json,os,hashlib,subprocess
sys.argv=['x','n']; import render as V
from roteiro_fonte import CENAS,CURTOS,CAPS as C
P=V.WD; F=os.path.dirname(P); R=V.R; L=V.L; RL=V.RL; M='/tmp/ld30/mid/'
cat=json.load(open(M+'cat_t.json')); art=json.load(open(M+'arte_t.json')); nas={h['id']:h for h in json.load(open(M+'nasa.json'))}
def j(o,f,p=P): json.dump(o,open(f'{p}/{f}','w'),ensure_ascii=False,indent=1)
r2=lambda x:round(x,2); sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest() if os.path.exists(p) else None
TIT=R['titulo']; H='2026-12-30T11:00:00-03:00'; TAG=R['hashtags']
MAPA='mapa_linha'; NM='https://www.nasa.gov/nasa-brand-center/images-and-media/'
DC=dict(calendarios='Etiópia real, mapa da África e folhas de calendário: 2026 vira 2019, 12 meses de 30 dias e o mês 13',samoa='mapa do Pacífico com a linha da data saltando sobre Samoa e a folha da sexta, 30 de dezembro, caindo',datas='três lugares no mesmo instante, com relógio e dia da semana, e o globo com as faixas de data')
NOVAS={x['id']:x for x in json.load(open(P+'/anim/midias_novas.json'))}
def idl(k): return MAPA if k[0]=='M' else 'niss071e439624' if k=='FIM' else k
def desc(k):
    if k[0]=='M' and k!='MAPA': return 'mapa do canal com a linha da data (desenho aproximado) sobre imagem da NASA'
    k=idl(k)
    if k[0]=='v': return 'vídeo real: '+', '.join(cat[k[1:]]['tags'].split(', ')[:4])
    return nas[k[1:]]['t'] if k[0]=='n' else f"{art[k]['t']} ({art[k]['autor']})"
ini=[0.0]+[a for a,b,c in V.CARDS]; fim=ini[1:]+[V.TOTAL]
PERG=["Como um país pode estar em 2019?","Por que cada povo começa o ano numa data?","Como marinheiros perderam um dia sem errar a conta?","Quem decide por onde passa a linha da data?","Como um país pulou uma sexta-feira?","Como a Terra tem três datas ao mesmo tempo?","Quem decide que dia é hoje?"]
REG=["Então, quem decide que dia é hoje?","Em 1522, dezoito homens descobriram que o dia também é combinado.","Alguém ia ter que riscar uma linha.","Nenhum corte foi tão bem registrado quanto o de um país vizinho.","Essa vizinhança cria o momento mais esquisito do planeta.","Então, quem decide?","E por que a gente faz promessa justo nessa noite?"]
REC=["O calendário etíope conta 7 ou 8 anos a menos e tem 13 meses.","Sol, Lua ou os dois: cada calendário escolheu seu relógio.","Dar a volta ao mundo para o oeste consome um dia.","Nenhum tratado: cada país escolhe a data do seu território.","Samoa cortou o dia 30/12/2011 para negociar com os vizinhos.","Das 7h às 8h de Brasília há três datas nos lugares habitados.","Nós decidimos, por acordo."]
usa={}; caps=[]; gs=sorted({0.0,r2(V.bounds[5]),r2(V.bounds[43]),r2(V.bounds[48]),r2(V.bounds[55]),r2(V.bounds[60])}); CX=[k for k in CENAS]
for c in range(7):
    tr=[]
    for i,l in enumerate(RL):
        if l['cap']!=c: continue
        a=V.bounds[i] if tr or c==0 else ini[c]; b=V.bounds[i+1]
        if i+1<V.N and RL[i+1]['cap']!=c: b=fim[c]
        el=[];ds=[]; ce=next((k for k,(x,y) in CENAS.items() if x<=i<=y),None)
        if ce:
            ds=[DC[ce]]
            for x in NOVAS.values():
                if l['trecho'] in x['trechos']: usa.setdefault(x['id'],[]).append(l['trecho'])
            nasa=l['trecho'] in('C0T2','C0T8','C4T2','C4T3','C4T5','C5T1','C5T5','C5T7')
            if nasa: usa.setdefault(MAPA,[]).append(l['trecho'])
            if ce=='datas' and nasa: el.append(dict(id=MAPA,tipo='midia',arquivo='midia/mapa_linha.jpg',licenca_id=MAPA,recorte='16:9',plano='fundo',camada=1,entra_em=r2(a),sai_em=r2(b),estado=DC[ce],movimento=dict(de=dict(zoom=1.,x=.5,y=.5),para=dict(zoom=1.2,x=.5,y=.5),velocidade='rápida',easing='suave')))
            else: el.append(dict(id='cena_'+ce,tipo='cenario',escala=1.,plano='fundo',camada=1,posicao=dict(x=.5,y=.5),estado=DC[ce]))
        for f0,f1,key,o,ii in V.SHOTS:
            if ii!=i or key in('CARD','CENA'): continue
            k=idl(key); usa.setdefault(k,[]).append(l['trecho']); z=o.get('z',(1,1.05)); f=o.get('f',(.5,.5)); f2=o.get('f2',f); ds.append(desc(key))
            el.append(dict(id=k,tipo='midia',arquivo='midia/'+(k+'.jpg' if key[0] in 'MF' else os.path.basename(V.path(k))),licenca_id=k,recorte='16:9',plano='fundo',camada=len(el)+1,entra_em=r2(f0/30),sai_em=r2(f1/30),estado=ds[-1],movimento=dict(de=dict(zoom=z[0],x=f[0],y=f[1]),para=dict(zoom=z[1],x=f2[0],y=f2[1]),velocidade='lenta',easing='suave')))
        t=dict(id=l['trecho'],inicio=r2(a),fim=r2(b),fala=' '.join(l['text'].split()[:8]),fala_idx=i,enquadramento='geral',camera=dict(tipo='zoom',de=dict(zoom=1.,x=.5,y=.5),para=dict(zoom=1.05,x=.5,y=.5)),lugar='animação própria' if ce else 'sem cenário: vídeo real, gravura ou imagem da NASA em tela cheia',luz='escura, contraste alto, grão leve',elementos=el,sfx=[],liga_com='corte seco' if ce else 'fusão curta',foco_espectador=ds[0],shots=ds)
        if ce: t['cena_grandiosa']=True
        if 'tela' in l: t['texto_tela']=[dict(texto={'pt':l['tela']['pt']},em=r2(next(x[0] for x in V.TELAS if x[2]==l['tela']['pt'])),posicao=dict(x='esquerda',y=.8),tamanho='médio, 1 linha')]
        if i==V.N-1:
            q=i>0; g='na marca do canal: a espiga ecoa, estoura e vira pipoca, enquanto o narrador convida' if q else 'de chapéu de festa ao fundo da luta, comemora o ano que está ganhando'
            el.append(dict(id='pipo',tipo='personagem',escala=.18,plano='frente',camada=9,posicao=dict(x=.9,y=.86),pose='em_pe',expressao='curiosa',olhar='o público' if q else 'a luta',acao=g)); t['pipo']=dict(onde='canto inferior direito, pequena',reacao=g,arco='fecha' if q else 'abre',**({'gesto_final':g} if q else {}))
        tr.append(t)
    f=f'decupagem_cap{c:02d}.json'; j({'formato':'16:9','pilar':'LD','capitulo':c,'titulo':C[c],'legenda_16x9':{'fixa':'baixo','faixa_y':[.9,.97],'regra':'uma linha embaixo, com contorno'},'estilo':'dark: mídia real em tela cheia e três cenas próprias','cast':[dict(id='pipo',nome='Pipo',especie='pipo',escala_base=.18,roupa='chapéu de festa',folha_poses='kit2d/poses.py')],'trechos':tr},f)
    d=dict(n=c,titulo=C[c],inicio=r2(ini[c]),fim=r2(fim[c]),pergunta=PERG[c],re_gancho=REG[c],arquivo=f,recompensa=REC[c]); c==6 and d.update(final=True); caps.append(d)
K=[('k1','C0T1','C0T7','short','um país em 2019, em luta que explica a conta','Existe um país que ainda está em 2019.','E dá empate: 365 dias pra cada lado.'),
('k2','C4T1','C4T7','short','a sexta-feira que não existiu em Samoa','Um país inteiro dormiu na quinta e acordou no sábado.','Recebeu o dia mesmo assim.'),
('k3','C5T1','C5T7','short','três datas ao mesmo tempo, todo dia, às 7h de Brasília','Todo dia, a Terra tem três datas ao mesmo tempo.','O Hoje vai ser o Ontem.'),
('k4','C2T3','C2T7','longo','o diário certo e o dia errado, em 1522','O diário dizia quarta-feira. Em terra, era quinta.','Eles viram o Sol nascer uma vez a menos.'),
('k5','C3T4','C3T8','longo','nenhum tratado diz onde fica a linha da data','Nenhuma lei diz onde o dia muda.','Justo a véspera de Ano-Novo.'),
('k6','C3T9','C3T12','longo','Kiribati, o país que vivia em dois dias','Um país vivia hoje de um lado e ontem do outro.','A primeira ilha habitada a entrar em cada ano novo.')]
pos={l['trecho']:i for i,l in enumerate(RL)}; cc=[dict(id=a,de=b,ate=c,revisor=d,por_que=e,abertura=f,fecho=g,duracao_estimada_s=round(L[pos[c]]['start']+L[pos[c]]['dur']-V.bounds[pos[b]],1)) for a,b,c,d,e,f,g in K]; ct=R['contrato_longo']; print([(x['id'],x['duracao_estimada_s']) for x in cc])
j(dict(tipo='dark',genero=ct['genero'],formato='16:9',capitulos_ligados=True,promessa_0_10=ct['promessa_0_10'],loop_grande=ct['loop_grande'],short_origem=None,duracao_estimada_s=r2(V.TOTAL),duracao_s=r2(V.TOTAL),tempos='reais (timing.json)',cenas_grandiosas_s=gs,capitulos=caps,cortes_candidatos=cc),'capitulos.json')
lic=[]
TX='https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-topography-bathymetry'
for k,u in sorted(usa.items()):
    if k in NOVAS:
        x=NOVAS[k]; lic.append(dict(id=k,arquivo=x['arquivo'],onde_usa=', '.join(dict.fromkeys(u)),nota=x['uso'],**{q:x[q] for q in('fonte_url','autor','licenca','licenca_url','credito')},**({'banco':'pixabay','data':'2026-12-24','licenca_texto':''} if x['licenca']=='Pixabay' else {}))); continue
    d=dict(id=k,arquivo='midia/'+(k+'.jpg' if k in(MAPA,'terra_nasa') else os.path.basename(V.path(k))),onde_usa=', '.join(dict.fromkeys(u)))
    if k in(MAPA,'terra_nasa'): d.update(fonte_url=TX,autor='NASA Earth Observatory (Reto Stöckli); desenho por cima do canal',licenca='PD',licenca_url=NM,credito='Blue Marble Next Generation'+('' if k==MAPA else ' e Black Marble 2012 (https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps)')+': NASA Earth Observatory')
    elif k[0]=='v': h=cat[k[1:]]; d.update(fonte_url=h['url'],autor=h['autor'],licenca='Pixabay',licenca_url='https://pixabay.com/service/license-summary/',credito=h['autor']+' / Pixabay',banco='pixabay',data='2026-12-24',licenca_texto='')
    elif k[0]=='n': h=nas[k[1:]]; d.update(fonte_url=h['url'],autor='NASA/'+h['autor'],licenca='PD',licenca_url=NM,credito=f"{h['t']}: NASA/{h['autor']}")
    else:
        a=art[k]; lc,lu,ac={'a':('PD','https://www.artic.edu/image-licensing','Art Institute of Chicago'),'c':('CC0','https://creativecommons.org/publicdomain/zero/1.0/','The Cleveland Museum of Art'),'r':('PD','https://creativecommons.org/publicdomain/mark/1.0/','Rijksmuseum')}[k[0]]; d.update(fonte_url='https://id.rijksmuseum.nl/'+k[1:] if k[0]=='r' else a['url'],autor=a['autor'],licenca=lc,licenca_url=lu,credito=f"{a['t']}, {a['autor']}: {ac}")
    lic.append(d)
j(lic,'licencas.json'); print(len(lic),'midias')
ts=lambda x:f"{int(x//3600):02d}:{int(x//60)%60:02d}:{int(x)%60:02d},{int(x*1000)%1000:03d}"; open(P+'/legenda_pt.srt','w').write('\n'.join(f"{n}\n{ts(a)} --> {ts(b)}\n{t}\n" for n,(a,b,t) in enumerate(V.LEG,1)))
tsl=[f"{int(c['inicio'])//60}:{int(c['inicio'])%60:02d} {c['titulo']}" for c in caps]; aut=sorted({NOVAS[k]['autor'] if k in NOVAS else cat[k[1:]]['autor'] for k in usa if k[0]=='v' or k in NOVAS and NOVAS[k]['licenca']=='Pixabay'},key=str.lower)
FT="Fontes: timeanddate.com; U.S. Naval Observatory; Library of Congress; R. H. van Gent (Universidade de Utrecht); National Geographic; EarthSky; NPR; Arab News; Daily Sabah; Smithsonian Magazine; Al Jazeera; IFLScience; K24; CNN via Yahoo; Universidade do Colorado; Universidade Elon; Wikipedia."
FT=FT.replace('CNN via Yahoo','Yahoo News')
de=("Existe um país que ainda está em 2019: é a Etiópia, e ninguém lá está atrasado. O calendário é que é outro. Samoa dormiu na quinta e acordou no sábado. E, todo dia, às 7h de Brasília, a Terra tem três datas ao mesmo tempo. Afinal, quem decide que dia é hoje?\n\nCapítulos:\n"+'\n'.join(tsl)+"\n\n"+FT+"\nA janela das três datas conta só lugares habitados. O traçado da linha da data nos mapas é aproximado. Algumas cenas são ilustrativas: a foto usada para Kiritimati é de outra ilha de Kiribati (Tabuaeran), e as fotos noturnas de Kiribati, Samoa e Samoa Americana foram tiradas de dia e escurecidas.\nContém luzes piscando.\n"
"Imagens: NASA (a NASA não patrocina nem endossa este vídeo); Art Institute of Chicago, Rijksmuseum e The Cleveland Museum of Art (domínio público ou CC0). Mapas: Natural Earth. Bandeiras: Wikimedia Commons (domínio público).\nFotos e vídeos: Pixabay ("+', '.join(aut)+").\nTrilha original e animação do canal.\n\n"+' '.join(TAG))
rest=sum(b-a for a,b,c in V.CARDS)+sum(V.bounds[b+1]-V.bounds[a] for a,b in CENAS.values())
j(dict(pilar='LD',formato='longo',formato_tela='16:9',tipo='dark',genero=ct['genero'],estilo='dark_midia_real',lang_audio='pt',voz='pt-BR-AntonioNeural',rotatividade='alta',titulo=TIT,descricao=de,comentario_fixado=R['comentario_fixado'],hashtags=TAG,horario=H,acessorio_pipo='chapéu de festa',
 melhoria_aplicada='Shorts primeiro: o longo foi montado em volta de 3 ganchos aprovados e abre com o 2019 no 1º segundo. Os três trechos centrais foram refeitos com lugar real, bandeira, mapa e folhas de calendário, depois que o Lucas viu as cenas antigas e não gostou.',
 capitulos_timestamps=tsl,cenas_grandiosas_s=gs,cena_estampa_s=26.8,cena_estampa_nota='quadro do golpe do mês 13, na luta dos calendários (só no short); estampa ainda não desenhada',encerramento=dict(inicio_s=r2(V.SHOTS[-1][0]/30),fala=R['lines'][-1]['text'],fala_fb=R['fala_fb'],motivo='REGRAS 4.11'),upload_facebook='upload_fb.mp4',upload_fb_sha256=sha(P+'/upload_fb.mp4'),tela_final=R['tela_final'],
 chamada_cortes=dict(dur_s=3,chamada='curtir',fala=CURTOS['samoa'][1],tela='Curta e siga',fala_fb=CURTOS['samoa'][2]),miniaturas=dict(a='miniatura_a.jpg',b='miniatura_b.jpg',ideia_a='palavra hoje? com a Terra, fundo roxo (escolha do Lucas, 24/12)',ideia_b='palavra 2019?, fundo laranja: só arquivo, não usar'),e_musica=dict(yt='trilha original feita por código (som.py), sem material de terceiros'),duracao_estimada_s=r2(V.TOTAL),duracao_s=r2(V.TOTAL),cobertura_imagem_real=round(1-rest/V.TOTAL,2),cobertura_nota='o resto são os 3 trechos próprios (fotos reais, mapas e folhas de calendário) e os 6 cartões de capítulo',upload_sha256=sha(P+'/upload.mp4'),som_pipo_longo=False,status='pronto para o Lucas ver; não agendado'),'meta.json')
T=dict(V.T); T['total']=V.TOTAL; json.dump(T,open(P+'/timing.json','w'),ensure_ascii=False); j(dict(formato='16:9',N=int(V.TOTAL*30),shots=[],music='trilha original por código (som.py)',music_nota='mixagem pronta por som.py e mix.py (nao usar compose.py)',shot_whoosh=None,sfx=[],som_pipo_longo=False),'events.json')
open(P+'/mae.md','w').write(f"# Documento-mãe: 2026-12-30_LD (quarta, 11:00)\n\n## pauta\n- Título: \"{TIT}\". Tema e 3 ganchos aprovados: docs/diretor/aval/semana_2026-12-30.md.\n- Loop grande: quem decide que dia é hoje?\n- Rotatividade: alta (semana da virada).\n\n## fatos\nfatos.md, 2 fontes por fato central.\n\n## capitulos\n"+' | '.join(f'{c} {t}' for c,t in enumerate(C))+"\n\n## cortes\nk1 2026-12-30_K1 (calendários), k2 2026-12-31_K1 (Samoa), k3 2027-01-01_K1 (três datas).\n\n## arte\nCorpo em vídeo real, NASA e gravura, escuro. Três trechos próprios em anim/cenas.py: Etiópia, Samoa e três datas, com fotos reais, bandeiras, mapas e folhas de papel. Os shorts seguem com as cenas antigas (anim/calendarios.py, samoa.py, datas.py), como teste.\n\n## chamada\nCurta e siga o PipoPop pra mais histórias assim. (Facebook sem \"curta\")\n\n## legenda\nFixado: \"{R['comentario_fixado']}\"\n")
# ---- shorts (só com SHORTS=1; eles ficam como estão)
if not os.environ.get('SHORTS'): print(len(de),V.TOTAL,tsl); sys.exit()
S=dict(calendarios=dict(h='2026-12-30T12:07:00-03:00',tit='O país que ainda está em 2019',tags=['#PipoPop','#Etiópia','#Calendário','#AnoNovo','#Curiosidades'],d='A Etiópia entrou em 2019 em 11 de setembro de 2026. Ninguém lá está atrasado: o calendário é outro. São 12 meses de 30 dias e um mês treze, de 5 ou 6 dias, e a contagem dos anos dá 7 ou 8 a menos que a nossa.',f='Library of Congress; K24; Yahoo News; Wikipedia',c='Você ia querer um mês 13 de cinco dias?',k='k1',tema='A luta dos dois calendários'),
 samoa=dict(h='2026-12-31T12:07:00-03:00',tit='O país que pulou uma sexta-feira',tags=['#PipoPop','#Samoa','#AnoNovo','#Geografia','#Curiosidades'],d='Em 2011, Samoa foi da quinta, 29 de dezembro, direto para o sábado, 31. O país mudou de lado na linha da data para negociar com a Austrália e a Nova Zelândia no mesmo dia. Quem ia trabalhar na sexta recebeu assim mesmo.',f='EarthSky; NPR; Arab News; Daily Sabah',c='Que dia da semana você apagaria?',k='k2',tema='A sexta que não existiu'),
 datas=dict(h='2027-01-01T12:07:00-03:00',tit='A Terra tem três datas ao mesmo tempo',tags=['#PipoPop','#AnoNovo','#Terra','#Geografia','#Curiosidades'],d='Todo dia, das 7h às 8h de Brasília, existem três datas ao mesmo tempo nos lugares habitados: na Samoa Americana ainda é ontem, em Kiritimati já é amanhã e, no resto do planeta, é hoje.',f='timeanddate.com; National Geographic; Wikipedia. Imagens da Terra: NASA, que não patrocina nem endossa este vídeo',c='Onde você queria estar agora: no ontem ou no amanhã?',k='k3',tema='Ontem, Hoje e Amanhã'))
for q,s in S.items():
    pa,fn,fb=CURTOS[q]; O=f'{F}/{pa}'; a,b=CENAS[q]; b=6 if q=='calendarios' else b; IA='Animação original do canal.'; ab=RL[a]['text'].replace('dois mil e dezenove','2019'); dur=None
    if os.path.exists(O+'/upload.mp4'): dur=round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',O+'/upload.mp4'])),1)
    ds=f"Vídeo completo no nosso perfil: {TIT}\n\n{s['d']}\n\nContém luzes piscando.\nFontes: {s['f']}.\n{IA}\n\n{' '.join(s['tags'])}"; cf=dict(dur_s=3,chamada='curtir',fala=fn,tela='Curta e siga',fala_fb=fb,tela_fb='Siga o PipoPop'); tr=[RL[i]['trecho'] for i in range(a,b+1)]
    j(dict(pilar='K1',formato='corte',origem='corte',lang_audio='pt',formato_tela='9:16',estilo='pipopop',estilo_nota=DC[q]+'; ainda sem id no catálogo',voz='pt-BR-AntonioNeural',titulo=s['tit'],descricao=ds,comentario_fixado=s['c'],hashtags=s['tags'],horario=s['h'],horario_yt=s['h'],horario_ig_fb=s['h'],rotatividade='alta',longo_pai='2026-12-30_LD',corte_de='2026-12-30_LD',trechos=tr,related_video=None,related_video_nota='PREENCHER com o id do YouTube do longo de 30/12 quando ele existir; no Facebook, link do longo na 1ª linha e no 1º comentário',acessorio_pipo='chapéu de festa',duracao_s=dur,plano_producao='A: cena própria renderizada em 9:16 (2026-12-30_LD/anim)',cena_final=dict(cf,tema='historia',visual='kit2d/cena_final_v2.py charmosa'),abertura=dict(pt=ab,en=[l for l in json.load(open(P+'/roteiro_en.json'))['lines']][a],dur_s=round(L[a]['dur'],1)),creditos_midia='animação própria; fontes Archivo (OFL)'+('; Terra: NASA Earth Observatory' if q=='datas' else ''),melhoria_aplicada='Clímax no 1º segundo com imagem já em movimento no quadro 0, pausa escura antes da virada e Pipo com história própria ao fundo.',upload_facebook='upload_fb.mp4',upload_hd='upload_hd.mp4',upload_facebook_hd='upload_fb_hd.mp4',upload_hd_nota='mesmo vídeo em 1080x1920, para publicar com mais qualidade; o upload.mp4 segue o limite do kit',youtube=dict(titulo=s['tit'],descricao=ds,comentario_fixado=s['c']),instagram=dict(legenda=f"Toque no reel vinculado e veja o vídeo completo: {TIT}\n\n{s['d'].split('. ')[0]}. {s['c']}\n\n{' '.join(s['tags'])}",comentario_fixado=s['c']),facebook=dict(legenda=f"Vídeo completo na nossa página: {TIT}\n\n{s['d']}\n\n{' '.join(s['tags'])}",comentario_fixado=s['c'],cena_final_fala=fb),e_musica=dict(yt='trilha original do longo e narração',ig='nenhum'),template_titulo='nenhum',status='pronto para o Lucas ver; não agendado'),'meta.json',O)
    j(dict(lang='pt',formato='9:16',corte_de='2026-12-30_LD',corte_id=s['k'],voz='pt-BR-AntonioNeural',titulo=s['tit'],tema=s['d'],hashtags=s['tags'],contrato=dict(genero='myth-busting',modificador='nenhum',pra_quem_manda='quem acha que o mundo inteiro vira o ano junto',pedido_pipo='a Pipo vive a história dela ao fundo e só aparece na frente na cena final',detalhe_rever='o chapéu que a Pipo usa em cada momento'),lines=[dict(text=RL[i]['text'],trecho_longo=RL[i]['trecho']) for i in range(a,b+1)],cena_final=cf,fonte_trecho=dict(longo='2026-12-30_LD',de=tr[0],ate=tr[-1])),'roteiro.json',O)
    j(dict(corte='2026-12-30_LD#'+s['k'],longo='2026-12-30_LD',de=tr[0],ate=tr[-1],inicio_s=r2(V.bounds[a]),fim_s=r2(V.bounds[b+1]),abertura=ab,fecho=next(x[6] for x in K if x[0]==s['k']),redes=None,related_video=None),'corte.json',O)
print(len(de),V.TOTAL,tsl)
