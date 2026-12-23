import json,os
from roteiro_fonte import L,CAPS,FALA_FB
D=os.path.dirname(os.path.abspath(__file__)); n={}; lines=[]
for i,(c,t,p,tela,(rt,to,vo)) in enumerate(L):
    n[c]=n.get(c,0)+1; d=dict(text=t,pause=p,rate=f'{rt:+d}%',pitch=f'{to:+d}Hz',volume=f'{vo:+d}%',cap=c,trecho=f"C{c}T{n[c]}")
    if i+1<len(L) and L[i+1][0]!=c: d['pause']=round(p+2.2,2)   # cartao de capitulo de 2,4 s
    if tela: d['tela']={'pt':tela[0],**({'sub':tela[1]} if tela[1] else {})}
    lines.append(d)
T='50 milhões de bilhetes. Só um é o seu.'; Q='Dá pra ganhar da loteria?'
r=dict(lang='pt',formato='16:9',tipo_longo='3d',formato_longo='L-ENSAIO',voz='pt-BR-AntonioNeural',rate='+4%',pitch='-3Hz',
 voz_motivo='Antonio com interpretação por frase (rate, pitch, volume); comparação em vozes.mp3',lead=.25,trim=True,
 tema='A matemática da loteria: 1 em 50 milhões, e as duas vezes em que alguém achou o furo',titulo=T,
 hashtags=['#PipoPop','#MegaDaVirada','#Matemática','#Curiosidades','#História'],estilo='papercraft_isometrico',
 estilo_motivo='sábado 3D; favorito nº 1 do Lucas; o assunto é papel, então o mundo é de papel',
 cuidados='sem marca da Caixa nem desenho do volante oficial; sem incentivo a apostar; sorteio é 1º/1/2027 às 11h; pilha de 5 km é conta nossa com folha de 0,1 mm; o líder do grupo de 1992 não é nomeado',
 pauta=dict(tema='Mega da Virada e probabilidade',genero='everyday-things-math',tendencia=dict(fonte='Mega da Virada 2026, prêmio estimado em mais de R$ 1 bilhão (O Tempo 01/12/2026; Folha de Pernambuco 03/12/2026)',sinal='assunto da semana de 26/12; apostas até 31/12 às 22h')),
 contrato_longo=dict(genero='everyday-things-math',tipo='3d',capitulos_ligados=True,short_origem=None,promessa_0_10='uma pilha de 50 milhões de bilhetes mais alta que o Pico da Neblina',loop_grande=Q,
  pipo_trama='surpresa: um corte seco de menos de 1 s, em desenho chapado, depois de "E ganharam de novo"; em nenhum outro lugar além da cena final',narrador='pt-BR-AntonioNeural'),
 pra_quem_manda='quem está organizando o bolão da firma',comentario_fixado='O que você faria se a sua folha fosse a premiada?',palavras_pt=sum(len(l[1].split()) for l in L),fala_fb=FALA_FB,lines=lines)
json.dump(r,open(D+'/roteiro.json','w'),ensure_ascii=False,indent=1)
VIS=["O mar de pilhas; a torre passa a montanha; a folha laranja; a fila; de longe, Paris.","Bandeja de bolinhas; o quarto e a pilha de cartões; a escadinha ao lado da bagunça; o painel de sessenta.","Noite azul, um foco de luz. Uma bolinha por fala. A coluna do nove sobe. Um peão sozinho. Silêncio. 433.","As mesmas seis, duas vezes; a festa e as tiras de papel entre os pares; a esteira de sorteios.","Paris; o jantar à luz de velas; a mesa que enche de bilhetes; corte seco da Pipo; o mercado e as caixas.","Os cem blocos; a torre ao entardecer; a folha que sai; a mesa da família; o bilhete laranja."]
FIO=["Dá pra ganhar DA loteria? Todo mundo começa escolhendo.","Escolher bem não existe. Só que teve uma noite em que o número fez diferença. Pro lado errado.","O número da sorte traz companhia. Sobra esperar.","A bolinha não lembra. Quando os planos acabam, sobra ler o regulamento.","O furo sempre esteve na regra. E a regra de hoje, tem furo?","Não. Volta a pilha do começo, e a pergunta fica com quem assiste."]
m=[f'# {T}','','**Longo 3D, sábado 26/12, 11:00.** Papel, luz de cinema e uma pergunta só: dá pra ganhar da loteria?','Quatro planos entram na fila. Cada um cai, e a queda abre o próximo.','']
for k,t in enumerate(CAPS): m+=[f'## {k+1}. {t}',f'*Na tela: {VIS[k]}*','',' '.join(l[1] for l in L if l[0]==k),'',f'*Fio: {FIO[k]}*','']
m+=['*Depois da última pergunta entra a cena final do canal, com o convite (feita à parte).*']
open(D+'/roteiro_leitura.md','w').write('\n'.join(m))
print(len(L),'falas',r['palavras_pt'],'palavras')
