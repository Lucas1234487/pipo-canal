# capitulos.json, decupagem_capNN.json, meta.json, licencas.json e agendado.json a partir de filme.py e roteiro.json
import json,os,hashlib,filme as F
from roteiro_fonte import CAPS
D=F.D; T=F.T; RL=json.load(open(D+'/roteiro.json'))['lines']; N=round(F.FIM*30)/30; TOT=round(N+11,3); J=lambda n,x:json.dump(x,open(f'{D}/{n}','w'),ensure_ascii=False,indent=1)
r3=lambda x:round(x,3); lim=[0]+[c[0] for c in F.CARTAO]+[TOT]
PERG=["Dá pra ganhar da loteria?","Por que um, dois, três, quatro, cinco, seis parece tão errado?","O que o número da sorte faz de verdade?","Existe número atrasado?","Quem achou o furo da loteria?","A regra de hoje tem furo?"]
GANCHO=["Quase todo mundo começa escolhendo.","Teve uma noite em que o número fez diferença, pro lado errado.","Sobra o plano dos pacientes.","Quando os planos acabam, sobra ler o regulamento.","E a regra de hoje, tem furo?","O que você faria, se fosse a sua?"]
REC=[None,"A chance é a mesma; só existem 55 escadinhas.","O número da sorte traz companhia: 433 ganhadores.","A bolinha não lembra da semana passada.","O furo estava na regra, em Paris e na Virgínia.","Com a regra de hoje, não."]
TM=json.load(open(D+'/timing.json')); TM.update(fim_corpo=F.FIM,total=TOT); J('timing.json',TM)   # total inclui a cena final
tit=lambda t:t.split(': ')[-1][:1].upper()+t.split(': ')[-1][1:]
caps=[]; cenas=[(sh['plano'],sh['a'],sh['b']) for sh in F.SH]; ids={}
for c,n in enumerate(CAPS):
    a,b=lim[c],lim[c+1]; cap=dict(n=c,titulo=tit(n),inicio=r3(a),fim=r3(b),pergunta=PERG[c],re_gancho=GANCHO[c],arquivo=f'decupagem_cap{c:02d}.json'); REC[c] and cap.update(recompensa=REC[c]); c==5 and cap.update(final=True); caps.append(cap); tr=[]
    L=[l for l in T if F.CAP[l['i']]==c]
    for k,l in enumerate(L):
        i0=a if k==0 else F.A(l['i']); i1=F.A(L[k+1]['i']) if k+1<len(L) else (N if c==5 else b); pl=[(q,max(x,i0),min(y,i1)) for q,x,y in cenas if x<i1-.05 and y>i0+.05]; q=pl[0][0]; ids[l['i']]=f'C{c}T{k+1}'
        el=[dict(id='fundo',tipo='cenario',escala=2.0,plano='fundo',camada=1,posicao=dict(x=.5,y=.9),estado='mundo de papel'),dict(id=q,tipo='objeto',escala=1.0,plano='frente',camada=2,posicao=dict(x=.5,y=.6),estado='cenário 3D de papel, feito por script (cenas*.py)')]
        t=dict(id=ids[l['i']],inicio=r3(i0),fim=r3(i1),fala=l['text'][:60],fala_idx=l['i'],cena=q,enquadramento='geral',camera=dict(tipo='zoom',de=dict(zoom=1.0,x=.5,y=.5),para=dict(zoom=1.1,x=.5,y=.5)),lugar='sem cenário fixo: maquete de papel isométrica',luz='uma luz forte por cena, papel com fibra, desfoque de miniatura',elementos=el,sfx=[],liga_com='corte seco',foco_espectador=q,shots=[x[0] for x in pl])
        x=RL[l['i']].get('tela'); x and t.update(texto_tela=[dict(texto=dict(pt=x['pt']),em=r3(i0+.3),posicao=dict(x=.2,y=.85))]); tr.append(t)
    if c==5: tr.append(dict(id=f'C5T{len(L)+1}',inicio=r3(N),fim=TOT,fala='cena final do canal: O balão vazio',cena='final_3d',enquadramento='geral',camera=dict(tipo='parada'),lugar='sem cenário fixo: mundo de papel da cena final',luz='sol de papel',elementos=[dict(id='fundo',tipo='cenario',escala=2.0,plano='fundo',camada=1,posicao=dict(x=.5,y=.9),estado='montes de papel'),dict(id='pipo',tipo='personagem',escala=.22,plano='frente',camada=3,posicao=dict(x=.8,y=.95),orientacao='frente',olhar='para a câmera',pose='em pé',acao='aponta o balão',expressao='esperta')],pipo=dict(onde='direita, no chão',reacao='aponta o balão vazio',arco='só aparece aqui',gesto_final='aponta o balão, lugar do próximo vídeo'),sfx=[],liga_com='corte seco do bilhete para o mundo de papel',foco_espectador='balão',shots=['final_3d']))
    J(cap['arquivo'],dict(formato='16:9',pilar='L3',capitulo=c,titulo=cap['titulo'],estilo='papercraft isométrico com luz de cinema',legenda_16x9=dict(fixa='baixo',faixa_y=[.80,.94],regra='etiqueta de papel embaixo à esquerda, uma por vez'),cast=[dict(id='pipo',nome='Pipo',especie='pipo',escala_base=.22,roupa='pipoca de laços rosa, sem acessório',folha_poses='kit2d/poses.py')],trechos=tr))
I=lambda p:next(l['i'] for l in T if l['text'].startswith(p))
K=[('k1','Cinquenta milhões','Duas vezes','longo','a pilha de 5 km e a pergunta','50 milhões de bilhetes, empilhados.'),('k2','Melhor escolher','Mas a bagunça','short','1 2 3 4 5 6 tem a mesma chance','Um, dois, três, quatro, cinco, seis. Você riu?'),('k3','Filipinas','quatrocentos','longo','433 ganhadores no mesmo sorteio','A noite em que a tabuada do nove saiu.'),('k4','Pense numa festa','E basta um','short','23 pessoas e o mesmo aniversário','Uma festa com 23 pessoas.'),('k5','Só entra quem','E perdeu','longo','Voltaire achou o furo na regra','Um filósofo ganhou da loteria.'),('k6','Virgínia','Aí veio','short','compraram 5,5 milhões de bilhetes e faltou mais de 1 milhão','E se você comprasse todos os bilhetes?')]
cor=[]
for k,a,b,rv,p,ab in K: x,y=I(a),I(b); cor.append(dict(id=k,de=ids[x],ate=ids[y],revisor=rv,por_que=p,abertura=ab,fecho=T[y]['text'][-60:],inicio=r3(T[x]['start']),duracao_estimada_s=round(T[y]['start']+T[y]['dur']-T[x]['start'],1)))
G=[0.0,3.9,r3(T[36]['start']),r3(T[57]['start']),r3(T[72]['start']),r3(T[81]['start']),r3(T[92]['start'])]
J('capitulos.json',dict(tipo='3d',genero='money-business-secrets',formato='16:9',capitulos_ligados=True,promessa_0_10='uma pilha de 50 milhões de bilhetes mais alta que o Pico da Neblina',loop_grande='Dá pra ganhar da loteria?',short_origem=None,duracao_estimada_s=TOT,duracao_s=TOT,tempos='reais (timing.json)',cenas_grandiosas_s=G,capitulos=caps,cortes_candidatos=cor))
ts=[f"{int(c['inicio']//60)}:{int(c['inicio']%60):02d} {c['titulo']}" for c in caps]; tags=['#PipoPop','#MegaDaVirada','#Matemática','#História','#Curiosidades']
fontes='O Tempo; Folha de Pernambuco; Band; NSC Total; InfoMoney; Diário do Grande ABC; IBGE; GMA News; Interaksyon; Inquirer; Philstar; The Irish Times; Scientific American; Smithsonian Magazine; Damn Interesting; Today I Found Out; Bonjour Paris; Roanoke Times (Virginia Tech); WFAE/NPR; Portal N10; BNLData; Pesquisa FAPESP; Nature.'
desc=f"""São 50.063.860 combinações. Empilhadas em papel comum, passam do Pico da Neblina. Na semana da Mega da Virada, este vídeo testa os planos que todo mundo tem: escolher bem, usar o número da sorte, esperar a vez. E conta as duas vezes em que alguém ganhou da loteria sem adivinhar número nenhum: Voltaire, em Paris, e um grupo de investidores na Virgínia.

Capítulos:
{chr(10).join(ts)}

A conta da pilha usa folha de 0,1 mm. O vídeo explica a chance; não é dica de jogo. Loteria é para maiores de 18 anos.

Fontes: {fontes}
A ordem das bolinhas do segundo sorteio da Bulgária é ilustrativa, e os rostos são genéricos. Cenários, animação e trilha originais do PipoPop. Narração com voz de IA.

{' '.join(tags)}"""
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest() if os.path.exists(p) else None
curto="Empilhe todos os bilhetes da Mega da Virada: a torre passa do Pico da Neblina. O seu é uma folha lá no meio.\n\nEscolher bem, número da sorte, esperar a vez: testamos os planos que todo mundo tem. E contamos as duas vezes em que alguém ganhou da loteria só lendo a regra.\n\nO vídeo explica a chance, não é dica de jogo."
J('meta.json',dict(pilar='L3',formato='longo',formato_tela='16:9',tipo='3d',genero='money-business-secrets',estilo='papercraft_isometrico',lang_audio='pt',voz='pt-BR-AntonioNeural',rotatividade='alta',titulo='50 milhões de bilhetes. Só um é o seu.',titulo_en='50 million tickets. Only one is yours.',descricao=desc,descricao_en="Fifty million tickets, stacked, would rise past Brazil's highest peak. We test the plans everyone has for the lottery, and tell the two times somebody beat it by reading the rules. English audio track available. Not betting advice.\n#PipoPop #Lottery #Math #History #Curiosities",
 texto_instagram=curto+'\n\n'+' '.join(tags),texto_facebook=curto+'\n\n'+' '.join(tags[:3]),comentario_fixado='Se a folha premiada fosse a sua, qual seria a primeira coisa que você faria?',hashtags=tags,horario='2026-12-26T11:00:00-03:00',acessorio_pipo=None,
 melhoria_aplicada='Primeiro longo 3D: maquetes de papel com luz de cinema, trilha própria de seis notas, caderno que risca um plano por capítulo; Pipo só na cena final (Lucas, 23/12).',capitulos_timestamps=ts,cenas_grandiosas_s=G,cena_estampa_s=[r3(T[2]['start']+1.5),r3(T[95]['start'])],cena_estampa_nota='o bilhete laranja no meio da pilha e na mesa',miniaturas=dict(a='miniatura_a.jpg'),nota_facebook='cena final na versão sem o pedido de curtir (regra 5.2)',som_pipo_longo=True,duracao_s=TOT,upload_facebook='upload_fb.mp4',cena_final=dict(tema='3d',nome='O balão vazio',dur_s=11),upload_sha256=sha(D+'/upload.mp4'),upload_fb_sha256=sha(D+'/upload_fb.mp4')))
J('licencas.json',[])   # nenhuma midia de terceiros; a fonte Poppins (OFL) esta registrada em mae.md
H='2026-12-26T11:00:00-03:00'; J('agendado.json',dict(youtube=dict(via='pendente_api',horario=H,video='upload.mp4',miniatura='miniatura_a.jpg'),instagram=dict(via='pendente_api',horario=H,video='upload.mp4'),facebook=dict(via='pendente_api',horario=H,video='upload_fb.mp4',obs='API do Órion local; o Lucas ainda não comentou a montagem'),miniatura_youtube=dict(publicada=False,motivo='enviada junto do agendamento; conferir no ar',arquivo='miniatura_a.jpg'),faixa_en=dict(publicada=False,motivo='subir no Studio depois de publicar'),ig_fb=dict(publicado=False,horario=H,motivo='Metricool sem cota; Órion local')))
print(TOT,ts,[(c['id'],c['duracao_estimada_s']) for c in cor])
