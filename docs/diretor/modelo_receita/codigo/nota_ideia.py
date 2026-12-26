"""Nota de uma ideia pelos padroes ja conferidos (PADROES.md). Nao adivinha view: diz quantas vezes a chance do proprio canal a ideia carrega, e o que faltou.
  python nota_ideia.py curto "texto na tela" "legenda #hashtag" 6.6
  python nota_ideia.py longo "Titulo do video" 490 [letras da descricao] [numero de etiquetas]
  python nota_ideia.py lista ideias.json      ([{"tipo":"longo","titulo":...,"dur":...},{"tipo":"curto","tela":...,"legenda":...,"dur":...}])
Os numeros sao os da conferencia em canais novos (ou de canal pequeno, quando ha). Views e inscrito tem notas separadas."""
import re,sys,json,math
P=lambda *x:re.compile('|'.join(x),re.I)
# ---------- curto: TikTok, canal pequeno, efeitos todos juntos (resultados/nuvem/pesos_views_tiktok.json)
CASAL=P(r'\b(namorad[oa]s?|marido|esposa|mulher dele|casal|casamento|ex|crush|ficante|noiv[oa]|c[oô]njuge)\b'); ELE=P(r'\b(ele|ela|eles|elas|dele|dela|deles|delas)\b'); BEBE=P(r'\b(beb[eê]s?|gr[aá]vid[ao]|gravidez|filh[oa]s?|crian[cç]as?|rec[eé]m.nascid)\b'); EU=P(r'\b(eu|meu|minha|meus|minhas|comigo|mim)\b'); PASS=P(r'\b(foi|era|fui|tinha|estava|fiz|disse|ficou|\w{3,}(ei|ou|aram|eram|iram|ava|avam))\b')
def curto(tela='',legenda='',dur=25,resposta=False,foto=False,continua=False,embalo=False):
    w=len(tela.split()); lg=re.sub(r'#\S+',' ',legenda).split(); tudo=tela+' '+legenda; R=[]
    def r(n,ok,v,falta=None): R.append((n,bool(ok),v,falta))
    r('nada escrito',w==0 and not lg,.62); r('texto na tela com mais de 15 palavras',w>15,1.45,'mais de 15 palavras na tela'); r('8 a 14 palavras na tela',8<=w<=14,1.32); r('ate 7 s com mais de 25 palavras (a mais)',dur<=7.05 and w>25,1.88,'ate 7 s com mais de 25 palavras'); r('5 a 7 segundos',4.99<dur<=7.05 and w<=25,1.36); r('15 a 25 s',15<dur<=25,.86); r('menos de 5 s',0<dur<5,.45); r('fala de outra pessoa (ele, ela)',ELE.search(tudo),1.18,'falar de outra pessoa'); r('casal na frase da tela',CASAL.search(tela),1.36); r('bebe, gravidez, filho',BEBE.search(tudo),1.42); r('emoji chorando',any(c in tudo for c in '😭😢'),1.37); r('emoji rindo',any(c in tudo for c in '😂🤣😆'),1.22); r('historinha em 1a pessoa, no passado, com muita palavra',w>15 and EU.search(tela) and PASS.search(tela),1.5,'1a pessoa, no passado'); r('responde um comentario',resposta,1.59,'responder um comentario'); r('foto (carrossel)',foto,1.34); r('continuacao em ate 1 dia de um que bombou',continua,2.14); r('proximo depois de um que bombou',embalo and not continua,1.72)
    I=[('ate 7 s',dur<=7.05,.78,None),('15 s ou menos',7.05<dur<=15,.85,None),('mais de 2 min',dur>120,1.17,None),('pede para seguir, por escrito',re.search(r'\b(segue|siga|inscreva|se inscreve)\b',tudo,re.I),1.15,None)]
    return R,I
# ---------- longo: YouTube, canais de educacao, ciencia e animacao (resultados/nuvem/padroes_longo_por_nicho.json)
def longo(titulo,dur=490,desc=1200,etiquetas=15):
    t=titulo; w=len(re.findall(r'\w+',t)); R=[]; r=lambda n,ok,v,falta=None:R.append((n,bool(ok),v,falta))
    r('"como fazer" no titulo',re.search(r'\bcomo (fazer|criar|montar|desenhar|escolher|viver|sobreviver)\b',t,re.I),1.45); r('"como" ou "por que" no titulo',re.search(r'\b(como|por ?qu[eê])\b',t,re.I) and not re.search(r'\bcomo (fazer|criar|montar|desenhar|escolher|viver|sobreviver)\b',t,re.I),1.32,'"como" ou "por que"'); r('lista (10 coisas, 9 projetos)',re.search(r'\b(\d+|tr[eê]s|cinco|sete|dez)\s+(\w+\s+)?(coisas|motivos|fatos|jeitos|formas|sinais|vezes|pessoas|lugares|projetos|dias|erros|segredos|animais|inven[cç][oõ]es|palavras|cidades|casos|hist[oó]rias|segundos|anos)\b',t,re.I),1.49,'numero de coisas (lista)'); r('o mais, o maior, o pior',re.search(r'\b(mais|maior|menor|pior|melhor|primeir[oa]|[uú]ltim[oa]|[uú]nic[oa])\b',t,re.I),1.26,'"o mais, o maior, o pior"'); r('comparacao (contra)',re.search(r'\b(contra|versus|vs\.?)\b',t,re.I),1.33); r('"nao" ou "nunca"',re.search(r'\b(n[aã]o|nunca|jamais|ningu[eé]m)\b',t,re.I),1.28,'"nao" ou "nunca"'); r('historia antiga',re.search(r'\b(antig[oa]|imp[eé]rio|rei|rainha|guerra|eg[ií]p\w+|roma|romano|s[eé]culo|medieval|fara[oó])\b',t,re.I),1.34)
    r('titulo de ate 3 palavras',w<=3,.72); r('titulo de 4 a 6 palavras',4<=w<=6,.88); r('titulo com 10 palavras ou mais',w>=10,1.1); r('"parte 2", episodio',re.search(r'\b(parte|ep(is[oó]dio)?\.?|cap[ií]tulo)\s*\d+|#\d+',t,re.I),.67); r('data comemorativa',re.search(r'\b(natal|ano.novo|r[eé]veillon|carnaval|p[aá]scoa|halloween|dia d[aeo]s? (m[aã]e|pai|namorad|crian)\w*|anivers[aá]rio)\b',t,re.I),.6); r('"eu", "meu"',re.search(r'\b(eu|meu|minha)\b',t,re.I),.8); r('exclamacao',  '!' in t,.85); r('hashtag no titulo','#' in t,.62); r('dois pontos no titulo',':' in t,.84); r('descricao com mais de 1.000 letras',desc>1000,1.37,'descricao com mais de 1.000 letras'); r('descricao de ate 100 letras',desc<=100,.6); r('15 etiquetas ou mais',etiquetas>=15,1.18,'15 etiquetas'); r('sem etiquetas',etiquetas==0,.6)
    for a,b,v in((60,120,.61),(120,180,.82),(180,300,.84),(300,480,1.),(480,600,1.18),(600,720,1.14),(720,900,1.19),(900,1200,1.3),(1200,1800,1.42),(1800,3600,1.1)): r(f'{a//60} a {b//60} min',a<dur<=b,v)
    return R,[]
def nota(R): tem=[(n,v) for n,ok,v,_ in R if ok]; x=math.exp(.7*sum(math.log(v) for _,v in tem)); return x,tem,[f for _,ok,_,f in R if f and not ok]      # 0,7: os efeitos somam menos do que a conta de cabeca, porque andam juntos
def mostra(nome,R,I):
    x,tem,falta=nota(R); print(f'\n{nome}\n  views: {x:.2f}x o costume'); [print(f'    {"+" if v>1 else "-"} {n} ({v:.2f})') for n,v in sorted(tem,key=lambda t:-t[1])]; falta and print('    faltou:',', '.join(falta))
    if I: y,te,_=nota(I); print(f'  inscrito por view: {y:.2f}x'); [print(f'    {"+" if v>1 else "-"} {n} ({v:.2f})') for n,v in te]
    return x
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: print(__doc__)
    elif a[0]=='curto': mostra(a[1][:70],*curto(a[1],a[2] if len(a)>2 else '',float(a[3]) if len(a)>3 else 25))
    elif a[0]=='longo': mostra(a[1],*longo(a[1],float(a[2]) if len(a)>2 else 490,int(a[3]) if len(a)>3 else 1200,int(a[4]) if len(a)>4 else 15))
    else:
        L=json.load(open(a[1],encoding='utf-8')); O=[]
        for i in L: k={x:y for x,y in i.items() if x not in('tipo','titulo','nome')}; R,I=curto(**k) if i['tipo']=='curto' else longo(i['titulo'],**k); O.append((nota(R)[0],i.get('nome') or i.get('titulo') or i['tela'][:60],R,I))
        [mostra(n,R,I) for _,n,R,I in sorted(O,key=lambda t:-t[0])]
