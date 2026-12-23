import json; from falas import F, FALA
cont={}; L=[]
for i,(cap,sc,t,p,tl,sub,en) in enumerate(F):
    cont[cap]=cont.get(cap,0)+1; p=2.55 if (i+1<len(F) and F[i+1][0]!=cap) else p if i+1==len(F) or sc=='quiz1' else round(p*.8,2); d=dict(text=t,pause=p,cap=cap,trecho=f"C{cap}T{cont[cap]}",cena=sc)
    if FALA.get(sc): d["fala"]=FALA[sc]
    if tl: d["tela"]=dict(pt=tl,**({"sub":sub} if sub else {}))
    L.append(d)
R={"lang":"pt","formato":"16:9","tipo_longo":"animacao","formato_longo":"L-ENSAIO","voz":"pt-BR-AntonioNeural","rate":"+9%","pitch":"-2Hz","voz_motivo":"narrador fixo do canal (LN1)","lead":0.8,"trim":True,
"tema":"Aura: da coroa de raios de Hélio ao meme de farmar aura, passando por moeda, halo de santo, halo de 22 graus e Heiligenschein","titulo":"Aura: de Hélio ao meme","titulo_motivo":"a palavra do meme na frente; a miniatura mostra a coroa de raios",
"hashtags":["#PipoPop","#Aura","#História","#Ciência","#Mitologia"],"estilo":"animacao_seria","estilo_motivo":"luz dramática sobre fundo escuro, busto em 3D, peças de museu CC0 recortadas e céu pintado por código; nada de cara de desenho infantil",
"cuidados":"não dizer que Ptolomeu III foi o primeiro (só 1 fonte); não mostrar nem nomear o menino do barco (menor de idade): silhueta genérica; Justiniano é cópia; aparência do Colosso é suposição; busto 3D é genérico, não é retrato",
"pauta":{"tema":"Aura: de Hélio ao meme (aval 2026-12-25)","genero":"everyday-things-history","tendencia":{"fonte":"Band 21/04/2026 (recorde de buscas por farmar aura); Diário do Nordeste (campeonato de 12/06/2026)","sinal":"gíria do ano no Brasil; pesquisado em 22/12/2026"},"atencao":{"aposta":2,"provado":2,"nome":2,"bar":2,"virada":2}},
"contrato_longo":{"genero":"everyday-things-history","tipo":"animacao","capitulos_ligados":True,"short_origem":None,"promessa_0_10":"antes de ser gíria, aura era uma coroa de luz na cabeça de um deus","loop_grande":"Que aura é essa que aparece de verdade em volta da sua cabeça, e só você vê?","pipo_trama":"no meme ela junta pontos e perde tudo; no fim, vê o brilho em volta da própria sombra na grama; sem fala, sempre pequena","narrador":"pt-BR-AntonioNeural","proximo_longo":"O que mais o céu faz sozinho?"},
"pra_quem_manda":"o amigo que fala de aura o dia inteiro","tela_final":{"pt":"QUE TEMA VOCÊ QUER VER?"},"fecho_pedido":"pedido do Lucas em 22/12: narrador pede curtir, seguir, comentar e sugerir tema no fim (vence F4 e LF2)","comentario_fixado":"Qual desses halos você já viu ao vivo: o do céu ou o da grama?","palavras_pt":sum(len(x[2].split()) for x in F),"lines":L}
json.dump(R,open("roteiro.json","w"),ensure_ascii=False,indent=1)
json.dump({"voice":"en-US-AndrewMultilingualNeural","rate":"+8%","pitch":"+0Hz","titulo_en":"Aura: from Helios to the meme","lines":[x[6] for x in F]},open("roteiro_en.json","w"),ensure_ascii=False,indent=1)
