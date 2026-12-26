"""Nota de uma ideia pelos padroes ja conferidos (PADROES.md). Diz quantas vezes a chance de passar do costume do canal a ideia carrega, contra um video medio da base.
Prova em canais que nao participaram (calibra_nota.py): curto, nota 1,7 -> aconteceu 1,9; longo de educacao, ciencia e animacao, nota 1,65 -> aconteceu 1,66; inscrito, nota 1,26 -> aconteceu 1,28.
  python nota_ideia.py curto "texto na tela" "legenda #hashtag" 6.6
  python nota_ideia.py longo "Titulo do video" 490 [letras da descricao] [numero de etiquetas]
  python nota_ideia.py lista ideias.json      ([{"tipo":"longo","titulo":...,"dur":...},{"tipo":"curto","tela":...,"legenda":...,"dur":...}])
Views e inscrito tem notas separadas. O curto vem do TikTok e o longo do YouTube em ingles ate 2019: serve para comparar ideias entre si, nao para prometer numero."""
import re,sys,json,math
P=lambda *x:re.compile('|'.join(x),re.I)
CASAL=P(r'\b(namorad[oa]s?|marido|esposa|casal|casamento|ex|crush|ficante|noiv[oa]|c[oô]njuge)\b'); ELE=P(r'\b(ele|ela|eles|elas|dele|dela|deles|delas)\b'); BEBE=P(r'\b(beb[eê]s?|gr[aá]vid[ao]|gravidez|rec[eé]m.nascid\w*)\b')
MEDIO=dict(curto=1.305,longo=1.016)      # quanto vale o video medio da base: a nota e dividida por isso
PCT=dict(curto=[(5,.61),(10,.68),(25,.80),(50,.94),(75,1.13),(90,1.39),(95,1.59),(98,1.89),(99,2.13)],longo=[(5,.61),(10,.69),(25,.83),(50,.98),(75,1.15),(90,1.33),(95,1.46),(98,1.63),(99,1.76)])
def curto(tela='',legenda='',dur=25,resposta=False,foto=False,continua=False,embalo=False,pt=True,costume=25.):
    w=len(tela.split()); lg=re.sub(r'#\S+',' ',legenda).split(); tudo=tela+' '+legenda; R=[]; r=lambda n,ok,v,falta=None:R.append((n,bool(ok),v,falta))
    r('nada escrito',w==0 and not lg,.68); r('texto na tela com mais de 15 palavras',w>15,1.79,'mais de 15 palavras na tela'); r('8 a 14 palavras na tela',8<=w<=14,1.41); r('1 a 7 palavras na tela',1<=w<=7,1.17); r('ate 7 s com mais de 25 palavras (a mais)',dur<=7.05 and w>25,1.87,'ate 7 s com mais de 25 palavras'); r('5 a 7 segundos',4.99<dur<=7.05 and w<=25,1.3); r('15 a 20 s',15<dur<=20,.93); r('menos de 5 s',0<dur<5,.5); r('mais de 90 s em portugues',dur>90 and pt,1.23)
    r('fala de outra pessoa (ele, ela)',ELE.search(tudo),1.19,'falar de outra pessoa'); r('casal na frase da tela',CASAL.search(tela),1.23); r('bebe, gravidez',BEBE.search(tudo),1.23); r('emoji chorando',any(c in tudo for c in '😭😢'),1.22); r('emoji rindo',any(c in tudo for c in '😂🤣😆'),1.15); r('responde um comentario',resposta,1.49,'responder um comentario'); r('foto (carrossel)',foto,1.47); r('continuacao em ate 1 dia de um que bombou',continua,2.14); r('proximo depois de um que bombou',embalo and not continua,1.72)
    k=dur/costume; I=[('ate 7 s',dur<=7.05,.84,None),(f'bem mais longo que o nosso costume ({costume:.0f} s)',k>=1.6,1.29,None),('um pouco mais longo que o costume',1.2<=k<1.6,1.11,None),('mais curto que o costume',k<.7,.85,None),('pede para seguir, por escrito',re.search(r'\b(segue|siga|inscreva|se inscreve)\b',tudo,re.I),1.18,None),('termina com pergunta',tudo.strip().endswith('?'),.93,None)]
    return R,I
FAZER=r'\bcomo (se )?(fazer|faz|criar|montar|desenhar|escolher|viver|sobreviver|construir)\b'
def longo(titulo,dur=490,desc=1200,etiquetas=15,mesmo_dia=False,costume=490.):
    t=titulo; w=len(re.findall(r'\w+',t)); R=[]; r=lambda n,ok,v,falta=None:R.append((n,bool(ok),v,falta)); como=re.search(r'\b(como|por ?qu[eê])\b',t,re.I)
    r('"como" ou "por que" no titulo',como,1.17,'"como" ou "por que"'); r('"como fazer"',re.search(FAZER,t,re.I),1.10); r('comparacao (contra)',re.search(r'\b(contra|versus|vs\.?)\b',t,re.I),1.29,'comparacao ("contra")'); r('historia antiga',re.search(r'\b(antig[oa]s?|imp[eé]rio|reis?|rainha|guerra|eg[ií]p\w+|roma|roman[oa]s?|s[eé]culo|medieva\w+|fara[oó]s?|ancestra\w+)\b',t,re.I),1.19); r('fala de alguem (ele, ela)',ELE.search(t),1.16); r('corpo e saude',re.search(r'\b(corpo|c[eé]rebro|cora[cç][aã]o|sono|pele|sangue|dente|olho)\b',t,re.I),1.16); r('"nao" ou "nunca"',re.search(r'\b(n[aã]o|nunca|jamais|ningu[eé]m)\b',t,re.I),1.15,'"nao" ou "nunca"'); r('lista (10 coisas, 9 projetos)',re.search(r'\b(\d+|tr[eê]s|quatro|cinco|seis|sete|oito|nove|dez)\s+(\w+\s+)?(coisas|motivos|fatos|jeitos|formas|sinais|vezes|pessoas|lugares|projetos|erros|segredos|animais|inven[cç][oõ]es|palavras|cidades|casos|hist[oó]rias|perguntas|mentiras|mist[eé]rios)\b',t,re.I),1.14,'lista ("9 coisas")'); r('parenteses',re.search(r'[\(\[]',t),1.14); r('morte, perigo',re.search(r'\b(morr\w+|morte|mat(ou|a|ar)|perig\w+|doen[cç]a)\b',t,re.I),1.10); r('misterio, segredo, verdade',re.search(r'\b(mist[eé]rio|segredo|verdade|assustador\w*|sombri[oa]|escond\w+)\b',t,re.I),1.08); r('dinheiro',re.search(r'\b(dinheiro|milh[oõ]\w+|bilh[oõ]\w+|ric[oa]s?|pre[cç]o|car[oa]s?|barat[oa]s?)\b|R\$',t,re.I),1.06)
    r('titulo de ate 3 palavras',w<=3,.83); r('titulo de 4 a 6 palavras',4<=w<=6,.94); r('titulo de 10 a 13 palavras',10<=w<=13,1.03); r('titulo de 14 palavras ou mais',w>=14,1.08); r('"parte 2", episodio',re.search(r'\b(parte|ep(is[oó]dio)?\.?|cap[ií]tulo)\s*\d+|#\d+',t,re.I),.76); r('data comemorativa',re.search(r'\b(natal|ano.novo|r[eé]veillon|carnaval|p[aá]scoa|halloween|dia d[aeo]s? (m[aã]e|pai|namorad|crian)\w*|anivers[aá]rio)\b',t,re.I),.77); r('"eu", "meu"',re.search(r'\b(eu|meu|minha)\b',t,re.I),.85); r('exclamacao','!' in t,.92); r('interrogacao','?' in t,.95); r('dois pontos',':' in t,.94)
    r('descricao com mais de 1.000 letras',desc>1000,1.23,'descricao com mais de 1.000 letras'); r('descricao de ate 100 letras',desc<=100,.82); r('15 etiquetas ou mais',etiquetas>=15,1.11,'15 etiquetas'); r('sem etiquetas',etiquetas==0,.71); r('outro video no mesmo dia',mesmo_dia,.87)
    for a,b,v in((60,120,.65),(120,180,.78),(180,300,.85),(480,600,1.11),(600,720,1.14),(720,900,1.21),(900,1200,1.27),(1200,1800,1.28),(1800,3600,1.15)): r(f'{a//60} a {b//60} min',a<dur<=b,v)
    return R,[('bem mais longo que o costume',dur>=1.6*costume,1.07,None),('bem mais curto que o costume',dur<.6*costume,.93,None)]
def nota(R,tipo=None): tem=[(n,v) for n,ok,v,_ in R if ok]; return math.exp(sum(math.log(v) for _,v in tem))/MEDIO.get(tipo,1.),tem,[f for _,ok,_,f in R if f and not ok]
def lugar(x,tipo): L=[p for p,v in PCT.get(tipo,[]) if x>=v]; return f', melhor que {L[-1]}% dos videos da base' if L else ', entre os 5% mais fracos da base' if PCT.get(tipo) else ''
def mostra(nome,R,I,tipo):
    x,tem,falta=nota(R,tipo); print(f'\n{nome}\n  views: {x:.2f}x{lugar(x,tipo)}'); [print(f'    {"+" if v>1 else "-"} {n} ({v:.2f})') for n,v in sorted(tem,key=lambda t:-t[1])]; falta and print('    faltou:',', '.join(falta))
    if I: y,te,_=nota(I); print(f'  inscrito por view: {y:.2f}x | inscritos no total: {x*y:.2f}x'); [print(f'    {"+" if v>1 else "-"} {n} ({v:.2f})') for n,v in te]
    return x
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: print(__doc__)
    elif a[0]=='curto': mostra(a[1][:70],*curto(a[1],a[2] if len(a)>2 else '',float(a[3]) if len(a)>3 else 25),'curto')
    elif a[0]=='longo': mostra(a[1],*longo(a[1],float(a[2]) if len(a)>2 else 490,int(a[3]) if len(a)>3 else 1200,int(a[4]) if len(a)>4 else 15),'longo')
    else:
        L=json.load(open(a[1],encoding='utf-8')); O=[]
        for i in L: k={x:y for x,y in i.items() if x not in('tipo','titulo','nome')}; R,I=curto(**k) if i['tipo']=='curto' else longo(i['titulo'],**k); O.append((nota(R,i['tipo'])[0],i.get('nome') or i.get('titulo') or i['tela'][:60],R,I,i['tipo']))
        [mostra(n,R,I,t) for _,n,R,I,t in sorted(O,key=lambda t:-t[0])]
