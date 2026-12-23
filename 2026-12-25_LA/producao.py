"""Eventos de som, capítulos, decupagem por capítulo e mapa de camadas, a partir do timing real. Uso: python3 producao.py"""
import json, math, glob, os
from falas import F, C
T=json.load(open("timing.json")); L=T["lines"]; NF=len(F); FPS=30; NM=[x[1] for x in F]
B=[0.0]+[L[i]["start"]-.12 for i in range(1,NF)]+[math.ceil(T["total"]*FPS)/FPS]; B=[round(round(b*FPS)/FPS,3) for b in B]
TR=2.1; BASE=json.load(open('ritmo_base.json')); RIT=[BASE[n][0]/L[i]['dur'] if n in BASE else 1. for i,n in enumerate(NM)]; FM=[B[i+1]-(TR if i+1<NF and F[i+1][0]!=F[i][0] else 0) for i in range(NF)]
at={F[i][1]:B[i] for i in range(NF)}; fim={n:B[i]+(FM[i]-B[i])*RIT[i] for i,n in enumerate(NM)}
E_="assets/sfx/earshot/"; wh="assets/sfx/air-whoosh/whoosh_1passada.ogg"; w2="assets/sfx/air-whoosh/whoosh2_0.wav"; br=E_+"brilho_cintila.wav"; pl=E_+"plim.wav"; pop="assets/sfx/pop-sounds/pop4.ogg"; th=E_+"carimbo_thump.wav"; ag=E_+"agua_escorrendo.wav"; pv=E_+"pavio_chiado.wav"
fg=[p for p in glob.glob("/home/claude/pipo-canal/assets/sfx/fire-crackling/*") if p.endswith((".ogg",".wav",".mp3",".flac"))]; FOGO="assets/sfx/fire-crackling/"+os.path.basename(fg[0]); fogo=lambda d:[FOGO,0,d,.5]
a=at
S=[[br,.4,.22],[br,a["hero2"]+.3,.18]]+[[pop,a["arte_aura"]+.5+.45*k,.25] for k in range(3)]+[[pl,a["arte_aura"]+1.85,.3],[th,fim["arte_aura"]-1.15,.45],[wh,a["relampago"],.18],[wh,a["relampago"]+1.9,.18],[wh,a["relampago"]+3.9,.18],[br,a["ceu_teaser"]+.3,.2],[br,a["grama_teaser"]+.8,.2]]
S+=[[pop,a["celular"]+.7+.85*k,.28] for k in range(4)]+[[ag,a["barco1"],.10],[ag,a["barco2"],.10],[br,a["barco3"]+.9,.2],[pl,a["barco3"]+2.,.3]]
S+=[[pop,a["farmar"]+.3+.38*(k+1),.22] for k in range(11)]+[[br,a["presenca"]+.4,.18],[pl,a["placar1"]+2.2,.35],[w2,a["placar2"]+1.5,.25],[th,a["placar2"]+2.15,.5],[br,a["praca1"]+1.,.16]]+[[pop,a["praca2"]+x,.3] for x in (1.,1.45,2.17)]+[[br,a["ponte2"]+2.2,.22]]
S+=[[wh,a["arte_helio"],.25],[th,a["arte_helio"]+.45,.3],[br,a["vaso2"]+1.4,.18],[w2,a["carro"]+.2,.2],[fogo(5.),a["cerco1"],.35],[th,a["cerco1"]+2.,.25],[th,a["cerco1"]+3.8,.25],[br,a["colosso1"]+1.,.2],[w2,a["porto"]+2.4,.2],[w2,a["porto"]+2.8,.2],[br,a["colosso3"]+3.6,.18],[["assets/sfx/rain-long-thunder/rain-thunder.ogg",2.,3.6,.6],a["tremor"]+2.4,.5],[th,a["tremor"]+4.45,.8]]
S+=[[wh,a["moeda1"]+.1,.18],[pl,a["moeda1"]+2.6,.25],[br,a["moeda2"]+2.4,.16]]+[[pop,a["moeda4"]+x,.25] for x in (.9,3.,4.3)]+[[pl,a["moeda5"]+.25+.35*k,.22] for k in range(3)]+[[pop,a["moeda5"]+2.95,.4],[br,a["roma1"]+3.8,.16],[fogo(3.6),a["nero1"],.4],[fogo(7.),a["nero2"],.3],[br,a["nero2"]+1.2,.22],[wh,a["nero2"]+3.2,.15],[br,a["const2"]+.6,.16],[br,a["const3"]+.6,.14],[fogo(3.5),a["const4"]+3.,.3]]
S+=[[fogo(6.),a["catac1"],.22],[fogo(6.6),a["catac2"],.2],[br,a["catac2"]+2.2,.22],[br,a["nimbo"]+1.6,.15],[br,a["medalha"]+.3,.15],[wh,a["quadrado1"]+1.8,.15],[pop,a["quadrado2"]+.4,.25],[pop,a["quadrado2"]+1.8,.25],[pl,a["quadrado2"]+3.6,.3],[fogo(6.8),a["vela"]+.7,.28],[w2,a["santo"]+2.7,.14],[br,a["liberdade"]+1.4,.18],[w2,a["brisa"]+.3,.25],[w2,a["brisa"]+4.2,.25],[br,a["cores"]+.3,.18],[pv,a["kirlian"]+1.,.25],[pv,a["kirlian"]+3.6,.18],[th,a["teste"]+4.7,.3],[w2,a["vira"]+3.7,.2]]
S+=[[br,a["halo1"]+.6,.25]]+[]+[[pl,a["quiz2"],.35],[br,a["desvio"]+1.,.15],[pl,a["desvio"]+2.9,.2],[br,a["cristal2"]+1.6,.2],[br,a["cristal2"]+4.4,.2],[br,a["estoc1"]+.6,.16],[w2,a["estoc2"]+1.4,.14],[th,a["arte_halo"]+2.55,.45]]
S+=[[br,a["cell2"]+2.2,.25],[br,a["cell4"]+1.4,.18],[pl,a["gota"]+2.6,.2],[br,a["sombra1"]+2.9,.16],[br,a["sombra2"]+2.6,.16],[br,a["teste2"]+1.8,.18],[pop,a["teste2"]+3.75,.3]]+[[wh,a["final1"]+.1+.9*k,.12] for k in range(3)]+[[br,a["final2"]+.5,.22],[th,a["arte_luz"],.4]]
TIM="assets/som/pipo_tum_pim.wav"
def real(y,x):                                        # tempo da cena -> tempo do vídeo
    k=max((j for j in range(NF) if B[j]<=y+1e-6 and (j+1==NF or y<B[j+1]+(1.5 if False else 0))),default=0); return min(B[k]+(y-B[k])/RIT[k],FM[k]-.05)
S2=[]; dono=[]
S=[[x,real(y,x),g] for x,y,g in S]+[[pop,x[1],.4] for x in L[NM.index("quiz1")]["words"] if x[0].strip(",.") in ("A","B","C")]+[[TIM,FM[i],.42] for i in range(NF-1) if F[i+1][0]!=F[i][0]]+[[pop,at["fecho"]+q,.32] for q in (1.16,1.59,3.25)]+[["assets/sfx/pop-sounds/pop7.ogg",B[-1]-1.02,.55]]
S=[[x,round(y,2),g] for x,y,g in S]
json.dump(dict(formato="16:9",N=round(B[-1]*FPS),fps=30,shots=[],music="assets/musica/a-mystery-travel/mystery_travel.mp3",music_ambiente=True,music_gain=1.5,shot_whoosh=None,sfx=S,som_pipo_longo=True,pipo_fundo_s=[]),open("events.json","w"),indent=1)
# ---------------- decupagem (camada maior = na frente)
def e(i,tp,c,s,x,y,st,pl="frente"): return dict(id=i,tipo=tp,escala=s,plano=pl,camada=c,posicao=dict(x=x,y=y),estado=st)
fu=lambda s="estúdio escuro com fumaça e feixes de luz":e("fundo","cenario",1,2.,.5,.9,s,"fundo"); busto=lambda s:e("busto","objeto",3,1.2,.52,.95,s); pes=lambda s,x=.5,k=3:e("silhueta","objeto",k,1.,x,.85,s)
moe=lambda s:e("moeda","objeto",3,1.3,.5,.95,s); ceu=lambda s:e("ceu","cenario",1,2.,.5,.9,s,"fundo"); halo=lambda s:e("halo","objeto",2,1.1,.5,.75,s,"fundo"); morro=lambda:e("morro","cenario",3,.3,.5,.98,"morro ou chão")
gr=lambda s:[e("grama","cenario",1,2.,.5,.98,"gramado com orvalho"),e("sombra","objeto",2,1.6,.5,.98,s),e("brilho","objeto",3,.6,.5,.45,"luz nas gotas em volta da cabeça da sombra")]
PIPO=lambda ac,x,y:dict(id="pipo",tipo="personagem",escala=.22,plano="frente",camada=6,posicao=dict(x=x,y=y),pose="de pé",expressao="sobrancelha erguida",olhar="câmera",acao=ac)
BUS=dict(hero1="busto de mármore em 3D com coroa de raios, a luz acende",hero2="a câmera gira em volta do busto",recado="busto coroado à direita",ponte1="busto surge do escuro",ponte2="a coroa de raios nasce",nero1="luz de fogo no rosto",nero2="a coroa acende e entra a moeda de Nero",const1="luz fria",const4="o fogo de uma lâmpada ilumina o rosto",santo="disco dourado atrás da cabeça afina e some",roma1="perfil; a coroa aparece")
GRA=dict(grama_teaser="sombra comprida de uma pessoa",cell2="sombra de chapéu e capa",cell3="a sombra abre os braços",cell4="quatro sombras, uma acende de cada vez",sombra2="duas sombras; a luz troca de cabeça",nome="uma sombra à direita",final2="seis sombras, todas acesas")
def els(s):
    if s in BUS:
        x=[fu(),busto(BUS[s])]
        if s=="recado": x.append(pes("rei de capa, de costas, olhando a coroa",.25,4))
        if s in("const1","roma1"): x.append(e("colunas","objeto",2,2.,.1,.98,"colunas romanas","meio"))
        if s=="nero2": x.append(e("moeda_nero","objeto",4,.5,.84,.7,"áureo de Nero (Art Institute of Chicago)"))
        if s=="const4": x.append(e("chama","objeto",4,.4,.77,.62,"chama de lâmpada"))
        if s=="santo": x.append(e("disco","objeto",2,1.,.5,.6,"nimbo dourado"))
        return x
    if s in GRA: return gr(GRA[s])
    if s.startswith("quadrado"): return [e("mosaico","objeto",1,2.,.5,.98,"duas figuras em pastilha: halo redondo e halo quadrado"),e("etiquetas","objeto",2,.2,.5,.7,"SANTO e GENTE VIVA" if s=="quadrado2" else "título")]
    M=dict(
    arte_aura=lambda:[fu(),busto("busto frio como placar de jogo, pontos saltando"),e("arte_aura","objeto",5,2.,.5,.98,"estampa AURA em corte seco, 1,15 s, legível para quem pausar")],
    arte_helio=lambda:[fu("raios amarelos"),e("arte_helio","objeto",2,1.6,.5,.97,"carta HÉLIO entra girando em 3D, com reflexo")],
    arte_halo=lambda:[ceu("céu sem ninguém"),halo("anel de 22 graus"),morro(),e("arte_halo","objeto",5,2.,.5,.98,"estampa HALO em corte seco, 1,05 s, no meio da fala")],
    arte_luz=lambda:[e("arte_luz","objeto",1,2.,.5,.98,"estampa LUZ PRÓPRIA em corte seco depois da grama escura, a fala inteira")],
    relampago=lambda:[fu(),moe("moeda de Ptolomeu, busto em luz de fogo e parede de pastilhas de ouro, 2 s cada")],
    celular=lambda:[fu("estúdio azul"),e("celular","objeto",2,1.2,.63,.98,"feed rolando com moeda, mosaico e artes"),e("pontos","objeto",3,.2,.85,.5,"+100 saltando")],
    farmar=lambda:[fu("estúdio com piso"),e("pilha","objeto",2,.7,.61,.74,"bolas douradas empilhadas, cada uma apoiada nas de baixo"),PIPO("pula e junta uma bola por pulo",.29,.74)],
    presenca=lambda:[fu("sala escura"),e("porta","objeto",2,1.,.5,.8,"porta aberta com luz"),pes("figura atravessa a porta depois da luz")],
    placar1=lambda:[fu("palco com piso"),pes("anda, para e a luz abre")], placar2=lambda:[fu("palco com piso"),e("tapete","objeto",2,.1,.52,.83,"tapete azul-petróleo com listras claras e franja"),pes("tropeça e cai")],
    praca1=lambda:[ceu("noite de praça com varal de luzes"),e("igreja","objeto",2,1.6,.5,.77,"prédios e igreja","fundo"),e("palco","objeto",3,.3,.5,.77,"palco","meio"),pes("pose no palco",.5,4),e("plateia","objeto",5,.9,.5,.98,"plateia de costas")],
    praca2=lambda:[ceu("a praça desfocada"),pes("três jurados erguem as notas",.5,2),e("mesa","objeto",3,.5,.5,.98,"mesa na frente dos jurados"),e("placas","objeto",4,.4,.5,.4,"notas 9, 10 e 8")],
    vaso1=lambda:[fu(),e("pedestal","objeto",2,.3,.65,.98,"pedestal"),e("vaso","objeto",3,1.4,.65,.91,"lécito do Met, c. 500 a.C., apoiado no pedestal")], vaso2=lambda:[e("vaso","objeto",1,3.,.5,.98,"detalhe do disco com raios")],
    carro=lambda:[ceu("Sol enorme"),e("cavalos","objeto",2,.7,.45,.7,"quatro cavalos em 3D"),e("carro","objeto",3,.8,.68,.7,"carro com condutor"),e("nuvens","cenario",4,.6,.5,.98,"nuvens na frente das patas")],
    rodes1=lambda:[ceu("manhã no Egeu"),e("ilha","objeto",2,.4,.4,.56,"ilha com casario","fundo"),e("mar","cenario",3,1.,.5,.98,"água","meio"),e("navios","objeto",4,.3,.3,.72,"três navios a vela e remo")],
    porto=lambda:[ceu("porto"),e("mar","cenario",2,1.,.5,.98,"água","meio"),e("cais","objeto",3,.3,.6,.86,"dois cais que se afastam"),e("estatua","objeto",4,1.6,.5,.77,"hipótese das pernas abertas, transparente e riscada")],
    caido=lambda:[ceu("fim de tarde"),e("bronze","objeto",2,1.2,.57,.86,"cabeça de bronze caída, meio enterrada"),e("areia","cenario",3,.3,.5,.98,"areia na frente da base"),pes("três pessoas pequenas",.3,4)],
    const2=lambda:[fu(),moe("moeda com o Sol coroado e a inscrição SOLI INVICTO COMITI entrando letra a letra")], const3=lambda:[ceu("pôr do sol"),morro(),pes("imperador e Sol andando lado a lado",.5,4)],
    justin=lambda:[e("mosaico","objeto",1,2.,.5,.98,"Justiniano e a corte, cópia do Met; a câmera sobe até o halo")], vela=lambda:[fu("escuro"),e("painel","objeto",2,2.,.5,.98,"São Pedro, painel dourado (Met)"),e("vela","objeto",3,.5,.6,.98,"vela que anda; o ouro acende")],
    liberdade=lambda:[e("desenho","objeto",1,2.,.5,.98,"desenho de Bartholdi (Met) com os raios acesos")], brisa=lambda:[fu("azul"),e("palavra","objeto",2,.8,.5,.6,"AURA feita de poeira que o vento traz e leva")],
    cores=lambda:[fu(),e("cores","objeto",2,1.6,.5,.95,"camadas de luz colorida"),pes("figura de pé")], vira=lambda:[fu(),e("cores","objeto",2,1.6,.5,.95,"as cores se apagam e a câmera sobe até o céu"),pes("figura de pé")],
    kirlian=lambda:[fu(),e("folha","objeto",2,1.3,.62,.95,"folha com descargas elétricas na borda")], teste=lambda:[fu("sala"),e("biombos","objeto",2,1.,.5,.79,"quatro biombos"),pes("pessoa aponta e erra",.4,4)],
    halo1=lambda:[ceu("céu de dia"),halo("anel de 22 graus")], quiz1=lambda:[ceu("céu de dia"),halo("o anel conta o tempo"),e("opcoes","objeto",3,.2,.5,.72,"A gelo, B poeira, C gota de chuva")], cristal2=lambda:[ceu("céu de dia"),halo("faíscas que fecham o círculo")], halo3=lambda:[ceu("céu de dia"),halo("aproxima da borda: vermelho dentro, azul fora")],
    ceu_teaser=lambda:[ceu("céu com véu de nuvem"),halo("anel em volta do Sol"),morro(),pes("uma pessoa parada",.5,4)], halo2=lambda:[ceu("céu com véu de nuvem"),halo("anel em volta do Sol"),morro(),pes("gente de cabeça baixa e uma pessoa que olha para cima",.5,4)],
    desvio=lambda:[fu("azul escuro"),e("prisma","objeto",2,1.1,.47,.78,"cristal em corte"),e("raio","objeto",3,.2,.5,.5,"raio desviado 22 graus, conta com n = 1,31")],
    estoc1=lambda:[ceu("céu de 1535"),halo("dois anéis e quatro sóis falsos"),e("cidade","objeto",3,.6,.5,.84,"telhados e torres")], estoc2=lambda:[fu("sala"),e("quadro","objeto",2,1.2,.5,.78,"a cena vira pintura emoldurada"),pes("quatro pessoas olhando")],
    dois=lambda:[ceu("céu de dia"),halo("dois anéis levemente separados"),morro(),pes("duas pessoas de costas",.5,4)], dois2=lambda:[ceu("céu de dia"),halo("dois anéis; linhas ligam cada pessoa aos seus cristais"),morro(),pes("duas pessoas de costas",.5,4)],
    cell1=lambda:[ceu("nascer do Sol"),e("morros","cenario",2,.4,.5,.9,"morros e grama","meio"),pes("Cellini de chapéu e capa, andando",.55)],
    gota=lambda:[fu("verde desfocado"),e("folha","cenario",2,.4,.5,.98,"folha"),e("gota","objeto",3,.9,.55,.75,"gota apoiada na folha, com a imagem invertida dentro"),e("raios","objeto",4,.4,.5,.7,"luz entra, foca na folha e volta")],
    sombra1=lambda:[ceu("Sol baixo"),e("chao","cenario",2,.5,.5,.98,"grama em corte"),e("raios","objeto",3,.4,.3,.6,"luz vai ao orvalho e volta ao olho"),pes("pessoa de lado; a sombra vai para a esquerda",.57,4)],
    teste2=lambda:[ceu("manhã"),e("grama","cenario",2,1.,.5,.98,"gramado com orvalho"),e("sombra","objeto",3,.4,.3,.8,"sombra da Pipo com brilho"),PIPO("vê o brilho em volta da própria sombra e pula",.59,.64)],
    final1=lambda:[e("trio","objeto",1,1.6,.5,.98,"busto coroado, moeda e medalhão, um por vez")], proximo=lambda:[ceu("noite estrelada com Lua e anel"),morro(),pes("pessoa olhando para cima",.61,4),PIPO("se inclina e olha o céu",.78,.78)], fecho=lambda:[ceu("noite com Lua e anel"),morro(),e("icones","objeto",5,.5,.15,.6,"curte, segue e comenta saltam na palavra"),PIPO("de perto: pulinho a cada pedido, depois pula e pisca",.74,.79)])
    if s in M: return M[s]()
    if s.startswith("barco"): return [ceu("amanhecer no rio"),e("mata","objeto",2,.3,.5,.52,"mata na outra margem","fundo"),e("rio","cenario",3,1.,.5,.98,"água com reflexo","meio"),e("barco","objeto",4,1.,.45,.78,"canoa comprida, remadores em sincronia, figura em silhueta genérica na proa")]
    if s.startswith("cerco"): return [ceu("noite de fogo" if s=="cerco1" else "manhã seguinte"),e("muralha","objeto",2,.9,.8,.8,"muralha de Rodes","meio"),e("torres","objeto",3,1.,.25,.78,"torres de cerco","meio"),pes("soldados",.5,4)]
    if s in("colosso1","colosso2"): return [ceu("Sol nascendo atrás"),e("colosso","objeto",2,2.,.5,.9,"Colosso em bronze 3D, visto de baixo","meio"),e("mar","cenario",3,.5,.5,.98,"mar e neblina cobrindo a base"),e("navios","objeto",4,.2,.3,.86,"navios minúsculos")]
    if s in("colosso3","tremor"): return [ceu("porto"),e("mar","cenario",2,1.,.5,.98,"água","meio"),e("cais","objeto",3,.3,.6,.86,"cais e pedestal"),e("estatua","objeto",4,1.6,.55,.77,"bronze de divindade solar (Met) como dublê do Colosso"+("; quebra nos joelhos e cai no cais" if s=="tremor" else ", de pé no pedestal"))]
    if s.startswith("moeda"): return [fu(),moe(dict(moeda1="moeda gira e para (3D)",moeda2="aproxima da coroa de raios",moeda3="a moeda perde a cor; o filho aponta",moeda4="linhas para coroa, couraça e tridente",moeda5="+1000 três vezes e um balão: forçou")[s])]+([pes("o filho, de capa",.74,4)] if s=="moeda3" else [])
    if s.startswith("desfile"): return [fu(),moe("fileiras de moedas com o mesmo perfil coroado"+(" perdem a cor" if s=="desfile2" else ""))]
    if s.startswith("catac"): return [e("parede","cenario",1,2.,.5,.98,"reboco com rachaduras"),e("afresco","objeto",2,1.6,.5,.98,"figura de túnica"+(" com nimbo surgindo" if s=="catac2" else " sem halo")),e("lampiao","objeto",3,.3,.35,.8,"lâmpada de óleo com chama")]
    if s in("nimbo","buda","medalha"): return [fu(),e("peca","objeto",3,1.5,.64,.98,dict(nimbo="bronze de divindade solar (Met) com disco desenhado atrás",buda="Buda de Gandhara com halo de raios (Met)",medalha="medalhão com Cristo (Met)")[s])]
    if s in("quiz2","cristal1"): return [ceu("acima das nuvens"),e("nuvens","cenario",2,.6,.5,.98,"topo das nuvens","meio"),e("cristais","objeto",3,.4,.2,.7,"cristais caindo em vagas próprias"),e("cristal_principal","objeto",4,.9,.5,.66,"prisma hexagonal girando")]
    raise KeyError(s)
ARCO={"farmar":"começa: junta pontos pulando no mesmo lugar","teste2":"descobre que tem um brilho só dela","proximo":"olha o céu","fecho":"fecha: chama para curtir, seguir e sugerir tema"}
LUG="sem cenário fixo: estúdio de luz, céu ou peça de museu em tela cheia"
def trecho(i,tid):
    cap,s,txt,_,tl,sub,_=F[i]; E=els(s); d=dict(id=tid,inicio=B[i],fim=B[i+1],fala=" ".join(txt.split()[:8]),fala_idx=i,cena=s,enquadramento="geral",camera=dict(tipo="zoom",de=dict(zoom=1.,x=.5,y=.5),para=dict(zoom=1.05,x=.5,y=.5)),lugar=LUG,luz="uma fonte forte por cena, fundo escuro ou contraluz, película com grão leve",elementos=E,sfx=[dict(som=(q[0] if isinstance(q[0],str) else q[0][0]),em=q[1]) for q in S if B[i]<=q[1]<B[i+1]],liga_com="fusão curta ou corte seco" if i and F[i-1][0]==cap else "transição de 2,1 s: marca Eco da Pipo na cor do capítulo novo",foco_espectador=E[-1].get("estado") or E[-1].get("acao"),shots=[x.get("estado") or x.get("acao") for x in E])
    if tl: d["texto_tela"]=[dict(texto=dict(pt=tl),em=round(B[i]+.35,2),posicao=dict(x=.2,y=.16),**({"sub":dict(pt=sub)} if sub else {}))]
    if s in ARCO: d["pipo"]=dict(onde="pequena, no chão da cena, fora do assunto",reacao=E[-1]["acao"],arco=ARCO[s])
    if i==NF-1: d["pipo"]["gesto_final"]="pulinho a cada pedido do narrador; depois a assinatura: `pula` + `pisca` com o estouro"; d["sfx"].append(dict(som="estouro",em=round(B[-1]-1.02,2)))
    return d
cam={"trechos":{}}; caps=[]; ID={}
PERG=["O que era a aura antes de virar gíria?","Por que todo mundo fala em farmar aura?","Quem foi o primeiro a usar essa luz?","O que acontece quando um rei quer a coroa do Sol?","Como a luz foi parar na cabeça dos santos?","O que é o anel que aparece em volta do Sol?","Que luz é essa em volta da sua cabeça?"]
REC=["","É a ideia de que gente importante solta luz.","A coroa do Colosso dizia: este não é gente comum.","Primeiro os reis usaram os raios; depois bastou andar ao lado do Sol.","Quem estava vivo podia ganhar um halo quadrado.","O anel é gelo, e cada pessoa vê o seu.",""]
RG=["Só você consegue ver.","E ela começou com alguém que soltava mesmo.","Agora imagina um rei olhando para isso.","E os cristãos iam precisar de uma luz só deles.","Aura de verdade existe. Só que não sai de gente.","O seu anel é só seu.","O que mais aparece no céu sem ninguém pedir?"]
CAST=[dict(id="pipo",nome="Pipo",especie="pipo",escala_base=.22,roupa="pipoca de laços rosa, sem acessório",folha_poses="kit2d/poses.py")]
for c in range(7):
    idx=[i for i in range(NF) if F[i][0]==c]; tr=[]
    for k,i in enumerate(idx): t=trecho(i,f"C{c}T{k+1}"); tr.append(t); ID[F[i][1]]=t["id"]; cam["trechos"][t["id"]]=dict(ordem=[x["id"] for x in sorted(t["elementos"],key=lambda x:x["camada"])],apoio={x["id"]:"chão da cena" for x in t["elementos"] if x["id"] in("silhueta","pipo","pilha","vaso","estatua","gota")})
    json.dump(dict(formato="16:9",pilar="LA",capitulo=c,titulo=C[c],legenda_16x9=dict(fixa="baixo",faixa_y=[.88,.97],regra="uma linha centralizada"),legenda_cores=dict(ativa="#FFCC66",base="#F8F2E6",contorno="#0A0A0E"),estilo="animação séria: luz dramática, busto e bronze em 3D, peças de museu CC0, céu por código",cast=CAST,trechos=tr),open(f"decupagem_cap{c:02d}.json","w"),ensure_ascii=False,indent=1)
    d=dict(n=c,titulo=C[c],inicio=B[idx[0]],fim=B[idx[-1]+1],pergunta=PERG[c],re_gancho=RG[c],arquivo=f"decupagem_cap{c:02d}.json")
    if REC[c]: d["recompensa"]=REC[c]
    if c==6: d["final"]=True
    caps.append(d)
CT=[("k1","colosso1","tremor","longo","história fechada: venda das máquinas, estátua de 33 m e a queda","Uma cidade vendeu armas para fazer um deus de bronze.","Quebrou nos joelhos."),
("k2","moeda1","moeda5","longo","a moeda real do rei morto com três deuses no retrato","Este rei ganhou a coroa do Sol depois de morto.","Hoje alguém ia dizer: forçou."),
("k3","quadrado1","vela","short","o halo quadrado é o fato que ninguém conhece, com o selo de verificado","Existia um halo só para quem estava vivo.","A chama anda, e o halo acende."),
("k4","quiz1","halo3","short","quiz ABC com resposta e a conta dos 22 graus","Às vezes o Sol ganha um anel. De que ele é feito?","O vermelho fica na borda de dentro."),
("k5","barco1","placar2","short","o meme explicado em cenas rápidas","De onde saiu esse negócio de farmar aura?","Tropeçou no tapete? Perdeu tudo."),
("k6","nero1","const3","longo","Nero não quis esperar e Constantino foi mais esperto","Dois imperadores quiseram a coroa do Sol. Um foi mais esperto.","Bastava andar com ele.")]
grand=[0.0]+[round(a[x]+y,2) for x,y in (("ceu_teaser",0),("colosso1",0),("nero2",0),("catac2",2),("vira",4.5),("halo1",0),("cristal2",0),("cell4",1))]
json.dump(dict(tipo="animacao",genero="everyday-things-history",formato="16:9",capitulos_ligados=True,promessa_0_10="antes de ser gíria, aura era uma coroa de luz na cabeça de um deus",loop_grande="Que aura é essa que aparece de verdade em volta da sua cabeça, e só você vê?",short_origem=None,duracao_estimada_s=B[-1],duracao_s=B[-1],cenas_grandiosas_s=grand,capitulos=caps,cortes_candidatos=[dict(id=i,de=ID[x],ate=ID[y],revisor=r,por_que=p,abertura=ab,fecho=fe,duracao_estimada_s=round(fim[y]-a[x],1)) for i,x,y,r,p,ab,fe in CT],tempos="reais (timing.json)"),open("capitulos.json","w"),ensure_ascii=False,indent=1)
json.dump(cam,open("camadas_produtor.json","w"),ensure_ascii=False,indent=1)
print(B[-1],grand,[(x[0],round(fim[x[2]]-a[x[1]],1)) for x in CT],[(c["titulo"],c["inicio"]) for c in caps],{k:round(a[k],1) for k in("arte_aura","arte_helio","arte_halo","arte_luz")})
