"""Base do modelo 3 (inscrito): KuaiRand (Kuaishou, 2022). Cada video tem quantas pessoas viram, terminaram, seguiram, salvaram, mandaram e comentaram, medidos pela propria plataforma,
mais legenda, texto da capa e assunto. Tudo CC BY 4.0 (Zenodo 10439422 e 18159199). Comparacao sempre dentro do mesmo canal.
Uso pelo estouro_busca.py / estouro_evolui.py com ALVO=seguir (ou enviar, salvar, terminar). TAM=1K (4,4 milhoes de videos) ou 27K (32 milhoes)."""
import tarfile
from estouro_base import *
TAM=os.environ.get('TAM','27K'); PASTA='seguir_'+TAM.lower(); os.makedirs(cam(PASTA),exist_ok=True); k=lambda *n:cam(PASTA,*n); temk=lambda *n:all(os.path.exists(k(x)) for x in n)
Z1='https://zenodo.org/api/records/10439422/files/KuaiRand-%s.tar.gz/content'%TAM; Z2='https://zenodo.org/api/records/18159199/files/kuairand_video_%s.csv/content'
CB=['video_id','author_id','video_type','upload_dt','upload_type','video_duration','server_width','server_height','music_type']; CS=['video_id','counts','show_cnt','play_cnt','play_duration','complete_play_cnt','valid_play_cnt','long_time_play_cnt','short_time_play_cnt','like_cnt','comment_cnt','follow_cnt','share_cnt','download_cnt','collect_cnt','reduce_similar_cnt','report_cnt']
def abre(u,tenta=5):
    for i in range(tenta):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'pesquisa/1.0'}),timeout=120)
        except Exception as e: diz('rede',repr(e)[:80]); time.sleep(10*(i+1))
    raise RuntimeError('sem rede '+u)
UT=['ShortImport','LongImport','Web','Kmovie','LongPicture','ShortCamera','LongCamera','PictureSet','PictureCopy','PhotoCopy','FollowShoot','AiCutVideo','Recreation']; NC=int(os.environ.get('CANAIS','40000')); col=lambda n:CS.index(n)-1
def passo_numeros():
    """le direto da internet, sem guardar o arquivo grande"""
    if temk('id.npy','num.npy','aut.npy','forma.npy'): return
    import pyarrow as pa,pyarrow.csv as pc; t=tarfile.open(fileobj=abre(Z1),mode='r|gz',bufsize=1<<20); ib,au,fo,is_,nu=[],[],[],[],[]; falta=3 if TAM=='27K' else 1; tem_b=False
    for m in t:
        if not(m.isfile() and 'video_features' in m.name): continue
        b='basic' in m.name; c=CB if b else CS; ty={x:(pa.string() if x in('video_type','upload_dt','upload_type') else pa.float64()) for x in c}; diz('lendo',m.name,round(m.size/1e9,1),'GB (demora alguns minutos)')
        for q in pc.open_csv(t.extractfile(m),read_options=pc.ReadOptions(block_size=1<<24),convert_options=pc.ConvertOptions(include_columns=c,column_types=ty)):
            f=lambda x:q.column(x).to_numpy(zero_copy_only=False); i=f('video_id').astype(np.int32)
            if b: ib.append(i); au.append(np.nan_to_num(f('author_id')).astype(np.int32)); u=q.column('upload_type').to_pylist(); dt=q.column('upload_dt').to_pylist(); vt=q.column('video_type').to_pylist(); fo.append(np.column_stack([np.nan_to_num(f('video_duration'))/1000,np.nan_to_num(f('server_width')),np.nan_to_num(f('server_height')),np.nan_to_num(f('music_type')),[UT.index(x) if x in UT else -1 for x in u],[(np.datetime64(x[:10])-np.datetime64('2020-01-01')).astype(int) if x and len(x)>=10 else np.nan for x in dt],[x=='AD' for x in vt]]).astype(np.float32))
            else: n=np.nan_to_num(f('counts')); is_.append(i); nu.append(np.column_stack([n]+[np.nan_to_num(f(x))*n for x in CS[2:]]).astype(np.float32))      # medias por dia viram total
        tem_b|=b; falta-=not b
        if tem_b and falta==0: break
    monta_numeros(*map(np.concatenate,(ib,au,fo,is_,nu)))
def monta_numeros(ib,au,fo,is_,nu): o=np.argsort(ib); o2=np.argsort(is_); ib=ib[o]; p=np.minimum(np.searchsorted(is_[o2],ib),len(is_)-1); ok=is_[o2][p]==ib; num=nu[o2[p]]; num[~ok]=0; np.save(k('id.npy'),ib); np.save(k('num.npy'),num); np.save(k('aut.npy'),au[o]); np.save(k('forma.npy'),fo[o]); diz('numeros prontos',len(ib),'videos, id maior',int(ib.max()))
def passo_escolha():
    """canais com 8 ou mais videos de mil plays ou mais (sem anuncio); parte 4 trancada, pelo mesmo sorteio do outro modelo"""
    if temk('esc.npz'): return
    a,n,f=np.load(k('aut.npy')),np.load(k('num.npy'),mmap_mode='r'),np.load(k('forma.npy')); ok=(a>0)&(np.asarray(n[:,col('play_cnt')])>=1000)&(f[:,6]==0); w=np.where(ok)[0]; u,c=np.unique(a[w],return_counts=True); u=u[(c>=8)&(c<=400)]; h=np.array([int(hashlib.md5(str(int(x)).encode()).hexdigest()[:12],16) for x in u]); o=np.argsort(h//5%1000003,kind='stable')[:NC]; u,h=u[o],h[o]; s=np.argsort(u); u,h=u[s],h[s]; i=np.minimum(np.searchsorted(u,a[w]),len(u)-1); d=u[i]==a[w]; w,i=w[d],i[d]; o=np.lexsort((np.load(k('id.npy'))[w],f[w,5],i)); w,i=w[o],i[o]; np.savez(k('esc.npz'),w=w,can=i,fold=(h%5).astype(np.int8),au=u,ini=np.r_[0,np.where(np.diff(i))[0]+1,len(i)]); diz('canais',len(u),'videos',len(w))
def _corre(nome):   # legenda e assunto: arquivo de 32 milhoes de linhas lido em fluxo, fica so o que interessa
    import pyarrow as pa,pyarrow.csv as pc; ids=np.load(k('id.npy'))[np.load(k('esc.npz'))['w']]; o=np.argsort(ids); so=ids[o]; c=['final_video_id','caption','show_cover_text'] if nome=='captions' else ['final_video_id']+[f'{x}_level_category_{y}' for x in('first','second','third') for y in('id','name','prob')]; ty={x:pa.float64() if x.endswith(('_id','prob')) else pa.string() for x in c}; N=len(ids); C,S=np.full(N,'',object),np.full(N,'',object); K=np.full((N,3),-124,np.int32); Pr=np.zeros((N,3),np.float32); nomes={}; v=0; t0=time.time()
    for q in pc.open_csv(abre(Z2%nome),read_options=pc.ReadOptions(block_size=1<<25),parse_options=pc.ParseOptions(newlines_in_values=True,invalid_row_handler=lambda r:'skip'),convert_options=pc.ConvertOptions(include_columns=c,column_types=ty)):
        i=np.nan_to_num(q.column(0).to_numpy(zero_copy_only=False),nan=-1).astype(np.int64); p=np.minimum(np.searchsorted(so,i),N-1); g=np.where(so[p]==i)[0]; v+=len(i)
        if len(g):
            z=q.take(pa.array(g)); r=o[p[g]]
            if nome=='captions':
                for a,x,y in zip(r,z.column(1).to_pylist(),z.column(2).to_pylist()): C[a]=x or ''; S[a]=y or ''
            else:
                for j in range(3): d=np.nan_to_num(z.column(1+3*j).to_numpy(zero_copy_only=False),nan=-124).astype(int); K[r,j]=d; Pr[r,j]=np.nan_to_num(z.column(3+3*j).to_numpy(zero_copy_only=False)); [nomes.setdefault(f'{j}_{a}',b) for a,b in set(zip(d.tolist(),z.column(2+3*j).to_pylist()))]
        if len(i) and i[0]>so[-1]: break      # o arquivo vem em ordem de id: o resto e da base maior
        if time.time()-t0>120: t0=time.time(); diz(nome,round(v/1e6,1),'milhoes de linhas')
    if nome=='captions': pickle.dump((list(C),list(S)),open(k('leg.pkl'),'wb'),4); diz('legendas',round(float(np.mean([bool(x) for x in C])),3),'com texto na capa',round(float(np.mean([bool(x) for x in S])),3))
    else: np.savez(k('cat.npz'),K=K,Pr=Pr); json.dump(nomes,open(k('cat_nomes.json'),'w',encoding='utf-8'),ensure_ascii=False); diz('assuntos',round(float((K[:,0]>=0).mean()),3))
def passo_legendas():
    falta=[n for n,f in(('captions','leg.pkl'),('categories','cat.npz')) if not temk(f)]
    if len(falta)>1:
        import multiprocessing as mp
        with mp.Pool(2) as p: p.map(_corre,falta)
    elif falta: _corre(falta[0])
PZ={'pede para seguir':'关注|粉我|涨粉|互粉','pede curtida':'点赞|双击|小红心|红心|小心心|赞一下|点个赞','pede comentario':'评论|留言|告诉我|说说你|扣1|打在公屏','pede para salvar':'收藏|码住|保存|存起来','pede para mandar':'转发|分享|艾特|发给|@他|@她|@你','parte N, capitulo':r'第\s*[一二三四五六七八九十百\d]+\s*[集章回部季期天话]|\d+\s*集|上集|下集|未完|连载|大结局|完结|续集|下一集','novelinha, cena':'短剧|剧情|剧场|小剧场|微短剧','como fazer':'怎么|如何|教程|教你|方法|步骤|技巧|做法|教学|攻略','por que':'为什么|为啥|原因|原来','pergunta':r'[?？]|吗|呢','voce':'你|您','eu':'我','ele, ela':'他|她','todo mundo, ninguem':'大家|所有人|每个人|人人|没人|没有人|谁都','nao, nunca':'不要|别|千万|从不|不能|没有|不会|不是|不可','mae, pai, avos':'妈|爸|母亲|父亲|爷爷|奶奶|外婆|姥|父母|婆婆|公公','filho, crianca':'孩子|宝宝|宝贝|儿子|女儿|娃|小朋友|小孩|童年','casal':'老公|老婆|男朋友|女朋友|对象|情侣|恋爱|结婚|媳妇|前任|男友|女友|爱情','amigo':'朋友|闺蜜|兄弟|哥们|姐妹','trabalho':'老板|上班|工作|打工|同事|职场|员工','escola':'老师|学生|学校|考试|作业|同学|上学|高考|学霸|课堂','dinheiro':'钱|块|赚|价格|便宜|贵|省|富|穷','numero':r'\d','segredo, verdade':'秘密|真相|不知道|没人告诉|揭秘|内幕|套路','curiosidade, conhecimento':'知识|科普|涨知识|你知道|知道吗|科学|历史|冷门|常识','historia, lembranca':'故事|经历|那年|当年|回忆|往事','emocao':'感动|泪|哭|心疼|温暖|治愈|暖心|泪目','riso':'搞笑|笑|幽默|段子|沙雕|哈哈|逗','espanto':'震惊|没想到|竟然|居然|惊|离谱|不可思议|厉害|绝了|太.{1,4}了','medo, misterio':'恐怖|吓|害怕|鬼|灵异|悬疑|诡异|恐惧','desafio, teste':'挑战|猜|试试|测试|找出|考考','bicho':'狗|猫|宠物|动物|萌宠|鸟|鱼','comida':'美食|吃|做饭|菜|饭|味道|烧烤|火锅|面','saude, corpo':'健康|减肥|瘦|身体|病|医|皮肤|头发|睡|养生','beleza, roupa':'美妆|化妆|穿搭|口红|发型|衣服|美甲|护肤|裙','musica, danca':'音乐|歌|唱|舞|曲','jogo':'游戏|王者|吃鸡|原神|我的世界|荣耀|手游|和平精英','filme, serie':'电影|影视|电视剧|解说|追剧|综艺','esporte':'篮球|足球|健身|运动|NBA|训练|跑步','carro':'车|驾驶|司机','viagem':'旅游|旅行|风景|打卡|海边|大海','campo':'农村|农民|三农|乡村|赶海|钓鱼|种','data comemorativa':'春节|过年|节日|生日|中秋|国庆|情人节|圣诞|新年','antes e agora':'以前|现在|当年|小时候|从前|后来|年前','virada':'但是|结果|突然|最后|却|反转|竟','o mais, o unico':'最|第一|唯一|史上|顶级','aviso, cuidado':'注意|警惕|小心|千万别|提醒|当心','venda':'小黄车|下单|购买|链接|优惠|包邮|店|价|代理|批发','ao vivo':'直播','desenho animado':'动画|动漫|漫画|二次元|卡通|手绘','tendencia da plataforma':'热门|热点|上热门','responde alguem':'回复|回答','arte, feito a mao':'画|绘画|手工|艺术|书法','sorte, bencao':'祝|平安|好运|福|吉祥','frase de vida':'人生|生活|情感|语录|文案|感悟|正能量','mulher':'女人|女生|女孩|美女|姑娘|小姐姐','homem':'男人|男生|男孩|小伙|大叔|帅哥'}
TZ=('pergunta','voce','eu','numero','como fazer','por que','espanto','curiosidade, conhecimento','segredo, verdade','casal','mae, pai, avos','filho, crianca','riso','emocao','aviso, cuidado','o mais, o unico','virada','nao, nunca','parte N, capitulo','medo, misterio','historia, lembranca','desafio, teste')
NZ=['letras na legenda','letras na capa','tem texto na capa','so capa, sem legenda','sem nada escrito','capa e legenda dizem o mesmo','hashtags','cita alguem (@)','emojis','exclamacoes','interrogacoes','reticencias','digitos','aspas ou colchetes','virgulas','letras diferentes / total','frase da capa curta (ate 6)','frase da capa 7 a 14','frase da capa mais de 14','legenda longa (mais de 40)','comeca com numero','tem letra latina','termina com pergunta','termina com exclamacao']
HZ=re.compile(r'#\s?([^\s#@]+)'); AZ=re.compile(r'@\S+(\(O\d+\))?'); EMZ=re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF]|\\[[^\\]]{1,4}\\]'); HAN=re.compile('[\u4e00-\u9fff]')
def _lote_zh(L):
    cp={a:re.compile(b,re.I) for a,b in PZ.items()}; k1=list(PZ); X=np.zeros((len(L),len(k1)+len(TZ)),np.float16); Y=np.zeros((len(L),len(NZ)),np.float16); LIMPO=[]
    for q,(c,s) in enumerate(L):
        c,s=c or '',s or ''; h=HZ.findall(c); a=re.sub(r'\s+',' ',AZ.sub(' ',HZ.sub(' ',c))).strip(); t=(s+' '+a).strip(); u=t+' '+' '.join(h)
        for j,n in enumerate(k1):
            if cp[n].search(u): X[q,j]=1
        if s:
            for j,n in enumerate(TZ):
                if cp[n].search(s): X[q,len(k1)+j]=1
        ha,hs=set(HAN.findall(a)),set(HAN.findall(s)); z=HAN.findall(t); ns=len(s)
        Y[q]=[min(len(a),200),min(ns,80),bool(s),bool(s) and not a,not t,len(ha&hs)/max(1,min(len(ha),len(hs))) if ha and hs else 0,min(len(h),12),min(c.count('@'),5),min(len(EMZ.findall(c+s)),10),min(t.count('!')+t.count('！'),6),min(t.count('?')+t.count('？'),6),'...' in t or '…' in t or '。。' in t,min(sum(x.isdigit() for x in t),12),bool(re.search('[“”"「【《]',t)),min(t.count('，')+t.count(','),8),len(set(z))/len(z) if z else 0,0<ns<=6,6<ns<=14,ns>14,len(a)>40,bool(re.match(r'\W*\d',t)),bool(re.search('[A-Za-z]{2,}',t)),bool(re.search('[?？]$',t)),bool(re.search('[!！]$',t))]
        LIMPO.append(((s+' . ' if s else '')+a+' '+' '.join(h[:6]))[:200].strip())
    return X,Y,LIMPO
ALVOS=dict(seguir='follow_cnt',enviar='share_cnt',salvar='collect_cnt',comentar='comment_cnt'); SAIDAS=[('seguir','follow_cnt',1000),('salvar','collect_cnt',1000),('enviar','share_cnt',1000),('curtir','like_cnt',300),('comentar','comment_cnt',1000),('baixar','download_cnt',1000),('terminar','complete_play_cnt',100),('fugir logo','short_time_play_cnt',100)]
NMESAS=int(os.environ.get('MESAS','40000')); Qk=6
class Kuai:
    def __init__(s):
        Z=np.load(k('esc.npz')); s.w,s.can,s.fold,s.ini,s.au=Z['w'],Z['can'],Z['fold'],Z['ini'],Z['au']; n=np.load(k('num.npy'),mmap_mode='r'); s.X=np.asarray(n[s.w],np.float64); s.F=np.asarray(np.load(k('forma.npy'),mmap_mode='r')[s.w],np.float32); s.pl=s.X[:,col('play_cnt')]; s.nc=len(s.ini)-1; s.N=len(s.w)
    def idade(s,m):
        """video mais velho aparece para mais gente que ainda nao segue, entao rende mais por view sem ter nada de especial: esta curva desconta isso (dentro do canal)"""
        if not hasattr(s,'_g'): s._g={}
        if m not in s._g:
            x=s.X[:,col(m)]; d=np.nan_to_num(np.nanmax(s.F[:,5])-s.F[:,5]); f=np.digitize(d,[0,2,4,6,8,10,12,14,17,20,24,28,33,40,50,65,85,110,150,250]); g=np.ones(s.N)
            for _ in range(6): r=(np.bincount(s.can,x)/np.maximum(np.bincount(s.can,s.pl*g),1))[s.can]; e=np.bincount(f,x,minlength=25)/np.maximum(np.bincount(f,s.pl*r,minlength=25),1e-9); e[np.bincount(f,minlength=25)<200]=1; g=e[f]
            s._g[m]=g
        return s._g[m]
    def taxa(s,m,K0=2000.):   # quanto se esperava por view em cada video: taxa do resto do canal, ajustada pela idade
        x=s.X[:,col(m)]; h=s.idade(m); v=s.pl*h; g=x.sum()/v.sum(); return x,g,h*(np.bincount(s.can,x)[s.can]-x+g*K0)/(np.bincount(s.can,v)[s.can]-v+K0)
def mesas(alvo):
    """1 video que rendeu o dobro ou mais do que se esperava dele (e longe do acaso, 10 pessoas ou mais) + 5 do mesmo canal que renderam o esperado ou menos, da mesma epoca (30 dias) e com views parecidas"""
    f=f'mesa3_{alvo}_{NMESAS}.npy'
    if temk(f): return np.load(k(f))
    B=Kuai(); x,g,r=B.taxa(ALVOS[alvo]); mu=B.pl*r; pos=(x>=2*mu)&(x>=10)&((x-mu)/np.sqrt(mu+1)>=3); nor=(x<=mu)&(mu>=3); R=np.random.default_rng(0); L=[]; vis=collections.Counter(); fx=np.floor(np.log(B.pl)/np.log(12)+R.random(B.nc)[B.can]).astype(int)*1000+np.floor(np.nan_to_num(B.F[:,5])/30+R.random(B.nc)[B.can]).astype(int)   # faixas fixas de views e de epoca
    for i in R.permutation(np.where(pos)[0]):
        c=B.can[i]
        if vis[c]>=4: continue
        j=np.arange(B.ini[c],B.ini[c+1]); n=len(j); j=j[nor[j]&(fx[j]==fx[i])]
        if len(j)<5 or n<10: continue
        vis[c]+=1; L.append([i,*R.choice(j,5,replace=False)])
        if len(L)>=NMESAS: break
    L=np.array(L); np.save(k(f),L); diz(alvo,'mesas',len(L),'canais',len(vis)); return L
def _tok(L):   # pedacos de 2 letras e hashtags, viram numeros
    o=[]
    for c,s in L: c,s=c or '',s or ''; h=['#'+x.lower() for x in HZ.findall(c)]; a=HAN.findall(AZ.sub(' ',HZ.sub(' ',c))); b=HAN.findall(s); o.append(np.unique(np.array([zlib.crc32(t.encode())&0xFFFFF for t in h+[x+y for x,y in zip(a,a[1:])]+['T'+x+y for x,y in zip(b,b[1:])]],np.int32)) if h or a or b else np.zeros(0,np.int32))
    return o
def passo_comum(nproc=1):
    """o que serve para qualquer alvo: pedacos de texto e sentido de cada video"""
    if not temk('tok.npz'):
        C,S=pickle.load(open(k('leg.pkl'),'rb')); J=[list(zip(C[a:a+20000],S[a:a+20000])) for a in range(0,len(C),20000)]
        if nproc>1:
            import multiprocessing as mp
            with mp.Pool(nproc) as p: O=sum(p.map(_tok,J),[])
        else: O=sum([_tok(j) for j in J],[])
        np.savez(k('tok.npz'),t=np.concatenate(O),n=np.array([len(x) for x in O],np.int32)); diz('pedacos de texto',sum(len(x) for x in O))
    if not temk('E96.npy'):
        import struct; from tokenizers import Tokenizer; C,S=pickle.load(open(k('leg.pkl'),'rb')); T=[]
        for c,s in zip(C,S): h=HZ.findall(c or ''); a=re.sub(r'\s+',' ',AZ.sub(' ',HZ.sub(' ',c or ''))).strip(); T.append((((s or '')+' . ' if s else '')+a+' '+' '.join(h[:6]))[:200].strip())
        P=HF+'minishlab/potion-multilingual-128M/resolve/main/'; baixa(P+'model.safetensors',cam('m2v.safetensors')); baixa(P+'tokenizer.json',cam('m2v_tok.json')); f=open(cam('m2v.safetensors'),'rb'); h=struct.unpack('<Q',f.read(8))[0]; j=json.loads(f.read(h))['embeddings']; f.close(); V=np.memmap(cam('m2v.safetensors'),np.float32,'r',8+h+j['data_offsets'][0],tuple(j['shape'])); t=Tokenizer.from_file(cam('m2v_tok.json')); t.no_padding(); t.enable_truncation(64); n=len(T); X=np.zeros((n,256),np.float32)
        for a in range(0,n,20000): I=[e.ids for e in t.encode_batch(T[a:a+20000],add_special_tokens=False)]; c=np.array([len(i) for i in I]); z=np.concatenate([np.array(i,np.int64) for i in I]) if c.sum() else np.zeros(0,np.int64); uu,iv=np.unique(z,return_inverse=True); M=np.asarray(V[uu]); s=np.zeros((len(I),256),np.float32); np.add.at(s,np.repeat(np.arange(len(I)),c),M[iv]); X[a:a+20000]=s/np.maximum(np.linalg.norm(s,axis=1,keepdims=True),1e-6)
        r=np.random.default_rng(0); q=X[r.choice(n,min(n,80000),replace=False)]; m=q.mean(0); w,v=np.linalg.eigh(np.cov((q-m).T)); v=v[:,::-1][:,:96].astype(np.float32); E=np.zeros((n,96),np.float16)
        for a in range(0,n,50000): z=(X[a:a+50000]-m)@v; E[a:a+50000]=z/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1e-6)
        np.save(k('E96.npy'),E); np.save(k('vazio.npy'),np.array([not x for x in T])); pickle.dump(T,open(k('txt.pkl'),'wb'),4); diz('sentido pronto',E.shape)
def codifica(B,y,peso,T,nT,cod):
    """media do que deu certo por assunto, hashtag ou pedaco de frase, sempre medida em OUTROS canais (as partes 0 a 3 entre si; a 4 so le das outras)"""
    fd=B.fold[B.can]; o=np.zeros((B.N,3),np.float32); dono=np.repeat(np.arange(B.N),nT); S=np.zeros((5,cod)); N=np.zeros((5,cod))
    for f in range(5): q=fd[dono]==f; S[f]=np.bincount(T[q],(y*peso)[dono[q]],minlength=cod); N[f]=np.bincount(T[q],peso[dono[q]],minlength=cod)
    ini=np.r_[0,np.cumsum(nT)]; tem=nT>0; pos=np.minimum(ini[:-1],max(len(T)-1,0))
    for f in range(5):
        u=[a for a in range(4) if a!=f]; e=(S[u].sum(0)/(N[u].sum(0)+30)).astype(np.float32); n=N[u].sum(0); v=e[T]; v[n[T]<15]=0; q=fd==f; so=np.add.reduceat(v,pos)*tem; mx=np.maximum.reduceat(v,pos)*tem; mn=np.minimum.reduceat(v,pos)*tem; o[q]=np.column_stack([so/np.maximum(nT,1),mx,mn])[q]
    return o
NMk=['videos no resto do canal','parecido com o canal (media)','mais parecido de todos','previsao pelos parecidos (fina)','previsao pelos parecidos (media)','previsao pelos parecidos (larga)','resultado do mais parecido','resultado dos 3 mais parecidos','resultado dos 5 mais parecidos','parecido com os 3 melhores - resto','parecido com os 3 piores - resto','quantos bem parecidos','resultado dos bem parecidos','parte do canal no mesmo assunto','resultado do canal nesse assunto','resultado do canal nesse assunto fino','assunto principal do canal','assunto novo para o canal','duracao contra o costume','longe do costume (duracao)','duracao contra os 3 melhores','resultado do canal com duracao parecida','texto na capa como os 3 melhores','resultado do canal com capa igual (com ou sem texto)','quase igual a outro do canal','novidade contra o costume','parecido com o anterior','hashtags do canal que renderam']
CONCK='a funny relatable everyday situation|an embarrassing moment|a complaint about a partner|a mother and child moment|a joke about friends|a workplace annoyance|a school memory|a shocking unexpected twist|a scary mystery|a sad personal story|an inspiring motivational message|a practical tip or tutorial|a recipe|a surprising fact|a historical story|a science explanation|an animal fact|a product recommendation|a before and after transformation|a question to the audience|a challenge or game|a strong opinion|celebrity gossip|a song or music|a dance|a pet doing something cute|a prank|a secret being revealed|a warning|nostalgia about childhood|a romantic message|sarcasm|showing off|a travel moment|a sports highlight|a video game clip|a movie or series scene|a soap opera episode to be continued|a holiday celebration|daily vlog|makeup and beauty|outfit of the day|fitness and gym|cars|small business owner|health and body|money and saving|a parenting struggle|an animated cartoon|a drawing or craft being made|farm and countryside life|a wish of good luck'.split('|')
NTK=['capa e legenda falam do mesmo assunto','1a e 2a metade do texto combinam','pedacos que nao andam juntos (media)','par de pedacos mais distante','par de pedacos mais proximo','ultimo pedaco foge do resto','1o pedaco foge do resto','quanto o sentido anda ao longo do texto','hashtags combinam com o texto']
def _trama_zh(a):
    L,_=a; import struct; from tokenizers import Tokenizer; f=open(cam('m2v.safetensors'),'rb'); h=struct.unpack('<Q',f.read(8))[0]; j=json.loads(f.read(h))['embeddings']; f.close(); V=np.memmap(cam('m2v.safetensors'),np.float32,'r',8+h+j['data_offsets'][0],tuple(j['shape'])); t=Tokenizer.from_file(cam('m2v_tok.json')); t.no_padding(); X=np.full((len(L),len(NTK)),np.nan,np.float32); un=lambda x:x/max(float(np.linalg.norm(x)),1e-6)
    for q,(c,s) in enumerate(L):
        c,s=c or '',s or ''; hh=' '.join(HZ.findall(c)[:8]); a=AZ.sub(' ',HZ.sub(' ',c)).strip(); I=[t.encode(x,add_special_tokens=False).ids[:40] for x in(s,a,hh)]; z=I[0]+I[1]
        if len(z)<2: continue
        E=np.asarray(V[z]); n=np.linalg.norm(E,axis=1); T_=E.sum(0); o=np.where(n>np.median(n)*.5)[0]; o=o if len(o)>1 else np.arange(len(z)); U=E[o]/np.maximum(n[o],1e-6)[:,None]; G=U@U.T; g=G[np.triu_indices(len(o),1)]; m=len(z)//2; ph=[un(E[k_:k_+4].sum(0)) for k_ in range(0,len(z),4)]
        X[q]=[float(un(E[:len(I[0])].sum(0))@un(E[len(I[0]):].sum(0))) if I[0] and I[1] else np.nan,float(un(E[:m].sum(0))@un(E[m:].sum(0))),g.mean(),g.min(),g.max(),float(un(E[-1])@un(T_-E[-1])),float(un(E[0])@un(T_-E[0])),float(np.mean([1-x@y for x,y in zip(ph[:-1],ph[1:])])) if len(ph)>1 else 0,float(un(np.asarray(V[I[2]]).sum(0))@un(T_)) if I[2] else np.nan]
    return X
def paralelo(f,J,nproc):
    if nproc<=1 or len(J)<2: return [f(j) for j in J]
    import multiprocessing as mp
    with mp.Pool(nproc) as p: return p.map(f,J)
def monta(alvo,nproc=1):
    """tudo de cada linha das mesas em um arquivo so, no formato que as buscas leem"""
    f=f'pronto3_{alvo}_{NMESAS}.npz'
    if temk(f): return k(f)
    passo_numeros(); passo_escolha(); passo_legendas(); passo_comum(nproc); L=mesas(alvo); B=Kuai(); nl=L.size; I=L.ravel(); E=np.load(k('E96.npy')); vz=np.load(k('vazio.npy')); Z=np.load(k('cat.npz')); K_,Pr=Z['K'],Z['Pr']; nomes=json.load(open(k('cat_nomes.json'),encoding='utf-8')); C,S=pickle.load(open(k('leg.pkl'),'rb')); Zt=np.load(k('tok.npz')); T,nT=Zt['t'],Zt['n']; it=np.r_[0,np.cumsum(nT)]; tl=np.array([bool(x) for x in S]); du=B.F[:,0]; ld=np.log(np.clip(du,1,900)); dia=B.F[:,5]; G,N,gr=[],[],[]
    def poe(g,X,n): X=np.asarray(X,np.float32); assert X.shape==(nl,len(n)),(g,X.shape,len(n)); G.append(X); N.extend(n); gr.extend([g]*len(n)); diz('grupo',g,X.shape)
    XM=np.column_stack([B.X[:,col(m)] for _,m,_ in SAIDAS]); H_=np.column_stack([B.idade(m) for _,m,_ in SAIDAS]); GL=XM.sum(0)/(B.pl[:,None]*H_).sum(0); K1=np.array([c for *_,c in SAIDAS],float); ia=[m for _,m,_ in SAIDAS].index(ALVOS[alvo]); M=np.full((nl,len(NMk)),np.nan,np.float32); Ot=np.zeros((nl,len(SAIDAS)),np.float32); med=lambda y,q:(y*q).sum(1)/(q.sum(1)+1.5)
    for mi,l in enumerate(L):
        c=B.can[l[0]]; a0,a1=B.ini[c],B.ini[c+1]; j=np.arange(a0,a1); o=j[~np.isin(j,l)]; po=B.pl[o]; r=(XM[o].sum(0)+GL*2000)/((po[:,None]*H_[o]).sum(0)+2000); s=mi*Qk; rl,ro=r*H_[l],r[ia]*H_[o,ia]; Ot[s:s+Qk]=np.log((XM[l]+rl*K1)/(B.pl[l][:,None]+K1)/rl); y=np.log((XM[o,ia]+ro*K1[ia])/(po+K1[ia])/ro); y=y-y.mean(); n=len(o); eo,el=E[o].astype(np.float32),E[l].astype(np.float32); V_=~vz[l][:,None]&~vz[o][None]; Si=np.where(V_,el@eo.T,-9.); t=np.argsort(-Si,1); ys=np.where(np.take_along_axis(Si,t,1)>-5,y[t],0); b3,w3=np.argsort(-y)[:3],np.argsort(y)[:3]; q=np.where(V_,Si,np.nan); ks=lambda tau:(lambda w:(w@y)/(w.sum(1)+1))(np.where(V_,np.exp((Si-.55)/tau),0)); bp=Si>=.6; me=np.nanmean(q,1) if V_.any() else np.full(Qk,np.nan); c1,c2=K_[o,0][None]==K_[l,0][:,None],K_[o,1][None]==K_[l,1][:,None]; pc=np.bincount(K_[o,0]+130).argmax()-130; dl=ld[l][:,None]-ld[o][None]; wd=np.exp(-(dl/.3)**2); jl=l-1; ant=jl>=a0; dj=dia[a0:a1]; So=eo@eo.T; tip=(So.sum()-n)/max(n*(n-1),1); fl=[set(T[it[v]:it[v+1]].tolist()) for v in l]; fo=[set(T[it[v]:it[v+1]].tolist()) for v in o]; ov=np.array([[len(x&z) for z in fo] for x in fl],np.float32); ov/=np.maximum(np.array([len(x) for x in fl]),1)[:,None]
        M[s:s+Qk]=np.column_stack([np.full(Qk,np.log1p(n)),me,np.where(V_.any(1),Si.max(1),np.nan),ks(.05),ks(.1),ks(.2),ys[:,0],ys[:,:3].mean(1),ys[:,:5].mean(1),np.nanmean(q[:,b3],1)-me if n>5 else np.full(Qk,np.nan),np.nanmean(q[:,w3],1)-me if n>5 else np.full(Qk,np.nan),np.log1p(bp.sum(1)),med(y[None],bp),c1.mean(1),med(y[None],c1),med(y[None],c2),K_[l,0]==pc,~c1.any(1),ld[l]-np.median(ld[o]),np.abs(ld[l]-np.median(ld[o])),ld[l]-ld[o[b3]].mean(),(wd@y)/(wd.sum(1)+1.5),(tl[o[b3]][None]==tl[l][:,None]).mean(1),med(y[None],tl[o][None]==tl[l][:,None]),Si.max(1)>=.985,tip-me,np.where(ant&~vz[l]&~vz[np.maximum(jl,0)],(el*E[np.maximum(jl,0)].astype(np.float32)).sum(1),np.nan),(ov@y)/(ov.sum(1)+.5)])
    poe('memo',M,NMk); x,g,r=B.taxa(ALVOS[alvo]); peso=B.pl*r/(B.pl*r+5); Y=np.log((x+r*1000)/(B.pl+1000)/r); um=np.ones(B.N,np.int64); e=[]; ne=[]
    for a,n in((0,'assunto'),(1,'assunto fino'),(2,'assunto mais fino')): e.append(codifica(B,Y,peso,K_[:,a]+130,um,int(K_[:,a].max())+140)[I][:,:1]); ne.append(f'{n}: quanto rende nos outros canais')
    e.append(codifica(B,Y,peso,T,nT,1<<20)[I]); ne+=['palavras: quanto rendem nos outros canais (media)','palavras: a que mais rende','palavras: a que menos rende']
    for a,(n,m,q) in enumerate(SAIDAS[:3]):
        if m!=ALVOS[alvo]: x2,_,r2=B.taxa(m); e.append(codifica(B,np.log((x2+r2*1000)/(B.pl+1000)/r2),B.pl*r2/(B.pl*r2+5),T,nT,1<<20)[I][:,:1]); ne.append(f'palavras: quanto rendem em {n}')
    poe('mundo',np.hstack(e),ne); c1=[a for a,b in collections.Counter(K_[I,0].tolist()).most_common(45) if b>=nl*.004]; c2=[a for a,b in collections.Counter(K_[I,1].tolist()).most_common(60) if b>=nl*.004 and a>=0]; poe('assunto',np.hstack([K_[I,0][:,None]==np.array(c1)[None],K_[I,1][:,None]==np.array(c2)[None],Pr[I]]),['tema '+str(nomes.get(f'0_{a}')) for a in c1]+['subtema '+str(nomes.get(f'1_{a}')) for a in c2]+['certeza do tema','certeza do subtema','certeza do tema fino'])
    d=du[I]; poe('dur',np.column_stack([ld[I],d<=0,(d>0)&(d<=7),(d>7)&(d<=10),(d>10)&(d<=15),(d>15)&(d<=20),(d>20)&(d<=30),(d>30)&(d<=45),(d>45)&(d<=60),(d>60)&(d<=90),(d>90)&(d<=180),d>180,(d%15)/15]),['duracao','foto','ate 7 s','7 a 10 s','10 a 15 s','15 a 20 s','20 a 30 s','30 a 45 s','45 a 60 s','60 a 90 s','90 a 180 s','mais de 3 min','resto da divisao por 15 s'])
    w,h=B.F[I,1],B.F[I,2]; pr=w/np.maximum(h,1); dw=(np.nan_to_num(dia[I])+2)%7; poe('forma',np.column_stack([pr,pr<.7,(pr>=.7)&(pr<1.05),pr>=1.05,w>=1000]+[B.F[I,4]==a for a in range(len(UT))]+[B.F[I,3]==a for a in(9,4,8,7)]+[np.sin(2*np.pi*dw/7),np.cos(2*np.pi*dw/7),dw>=5]),['largura / altura','em pe','quase quadrado','deitado','imagem grande']+['envio '+a for a in UT]+['som tipo 9','som tipo 4','som tipo 8','som tipo 7','dia da semana sen','dia da semana cos','fim de semana'])
    J=[[(C[v],S[v]) for v in I[a:a+4000]] for a in range(0,nl,4000)]; O=paralelo(_lote_zh,J,nproc); poe('texto',np.vstack([o[0] for o in O]),list(PZ)+['CAPA '+a for a in TZ]); poe('estilo',np.vstack([o[1] for o in O]),NZ); poe('trama',np.vstack(paralelo(_trama_zh,[(j,0) for j in J],nproc)),NTK); x=E[I][:,:40].astype(np.float32); x[vz[I]]=np.nan; poe('sentido',x,[f'sentido {a}' for a in range(40)])
    TT=pickle.load(open(k('txt.pkl'),'rb')); uq,iv=np.unique(np.array([TT[v][:160] for v in I],dtype=object).astype(str),return_inverse=True); X=tom(list(uq)+CONCK,nproc); c=X[-len(CONCK):]; t=X[:-len(CONCK)]; q=t@c.T; q-=q.mean(1,keepdims=True); m=t.mean(0); w_,v_=np.linalg.eigh(np.cov((t-m).T)); y=np.hstack([(t-m)@v_[:,::-1][:,:40],q])[iv]; y[vz[I]]=np.nan; poe('tom',y,[f'tom {a}' for a in range(40)]+['parece: '+a for a in CONCK]); can=B.can[L[:,0]]; mp_=np.array([np.median(B.pl[B.ini[c]:B.ini[c+1]]) for c in can]); np.savez(k(f+'.t.npz'),X=np.hstack(G).astype(np.float16),nomes=np.array(N),gr=np.array(gr),out=Ot,out_n=np.array([n for n,*_ in SAIDAS]),canal=B.au[can],fold=B.fold[can],nossa=mp_<np.percentile(mp_,33),L=L); os.replace(k(f+'.t.npz'),k(f)); diz(alvo,'pronto',nl,'linhas',len(N),'caracteristicas'); return k(f)
if __name__=='__main__': n=int(sys.argv[1]) if len(sys.argv)>1 else 1; [monta(a,n) for a in(sys.argv[2:] or ['seguir'])]
