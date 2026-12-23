import json,os
from roteiro_fonte import L,CAPS,P,FALA_FB
tr=[];n={}
for l in L: n[l[0]]=n.get(l[0],0)+1; tr.append(f"C{l[0]}T{n[l[0]]}")
FECHO="E a semana, por que tem sete dias?"
lines=[]
for t,(c,pt,p,en,tela) in zip(tr,L):
    d=dict(text=pt,pause=p,cap=c,trecho=t)
    if tela: d['tela']={'pt':tela[0],**({'sub':tela[1]} if tela[1] else {})}
    lines.append(d)
# pausa extra antes de cada cartao de capitulo (cartao de 3,6 s)
for i in range(len(lines)-1):
    if lines[i+1]['cap']!=lines[i]['cap']: lines[i]['pause']=round(lines[i]['pause']+3.6,2)
r=dict(lang='pt',formato='16:9',tipo_longo='curta',formato_longo='L-ENSAIO',voz='pt-BR-AntonioNeural',rate='+4%',pitch='-3Hz',
 voz_motivo='narrador fixo do canal; v2 (Lucas, 22/12): um pouco mais rápido e fluido',lead=1.2,trim=True,
 tema='O calendário: quem decidiu que o ano acaba em 31 de dezembro',titulo='Os 10 dias que nunca existiram',
 hashtags=['#PipoPop','#História','#Calendário','#AnoNovo','#Curiosidades'],estilo='curta_midia_real',
 estilo_motivo='grade de 19/12, domingo curta: mídia real em tela cheia com tratamento de cinema',
 cuidados='4/10 a 15/10 só nos países que adotaram; César não é imperador; motins são mito; dez meses de Rômulo é tradição',
 pauta=dict(tema='O calendário e os 10 dias de 1582',genero='everyday-things-history',tendencia=dict(fonte='meme "2026 vai ser meu ano" (quenty.com.br, 01/12/2026, via Diretor)',sinal='semana da virada do ano'),atencao=dict(aposta=2,provado=1,nome=2,bar=2,virada=2)),
 contrato_longo=dict(genero='everyday-things-history',tipo='curta',capitulos_ligados=True,short_origem=None,
  promessa_0_10='uma quinta-feira, 4 de outubro de 1582, seguida da sexta-feira 15',loop_grande='Quem decidiu que o ano acaba no dia 31 de dezembro?',
  pipo_trama='assinatura discreta: no começo olha a vela, no fim olha a Terra e estoura em pipoca dentro da marca; sem fala; no meio, só a marca nos cartões de capítulo',narrador='pt-BR-AntonioNeural',proximo_longo='E a semana, por que tem sete dias?'),
 pra_quem_manda='quem já escreveu que este vai ser o ano dele',tela_final={'pt':FECHO},
 comentario_fixado='Se você pudesse apagar dez dias do calendário deste ano, quais seriam?',palavras_pt=sum(len(l[1].split()) for l in L),fala_fb=FALA_FB,lines=lines)
json.dump(r,open(P+'/roteiro.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(voice='en-US-AndrewMultilingualNeural',rate='+10%',pitch='-2Hz',lines=[l[3] for l in L]),open(P+'/roteiro_en.json','w'),ensure_ascii=False,indent=1)
V=["Uma vela no escuro. Ela apaga e a tela fica preta. Amanhece sobre os telhados. Retrato de Teresa de Ávila. Estrelas girando, fogos ao longe.",
"Ruínas romanas ao sol baixo, campo florindo, neve e névoa no inverno sem nome. O rosto duplo de Jano.",
"Planalto da Espanha, pedra sobre pedra, legiões em gravura, nuvens de tempestade correndo.",
"Mármore de sacerdotes e de Júlio César, o Nilo ao entardecer, um inverno que não acaba.",
"Café soltando fumaça, engrenagens, igrejas com raios de luz, manuscritos, a assinatura da bula.",
"Neve na Suécia, névoa inglesa, a cena de Hogarth com a câmera descendo até o cartaz no chão, São Petersburgo.",
"Noite, multidão, fogos. Silêncio. A Terra vista do espaço com o Sol nascendo na borda."]
m=["# Os 10 dias que nunca existiram","","**Curta cinematográfico, domingo 27/12, 11:00.** O papa apagou dez dias do calendário em 1582, e quase ninguém percebeu que isso já tinha acontecido antes, de outros jeitos.","Do Senado romano à meia-noite do Ano-Novo: quem decidiu que o ano acaba no dia 31 de dezembro?",""]
for k,t in enumerate(CAPS):
    m+=[f"## {k}. {t}",f"*Na tela: {V[k]}*","",' '.join(l[1] for l in L if l[0]==k),""]
m+=["*Fecho: a pergunta aparece na tela e é falada; depois a marca da Pipo, com o convite para curtir, seguir e sugerir tema.*"]
open(P+'/roteiro_leitura.md','w').write('\n'.join(m)+'\n')
