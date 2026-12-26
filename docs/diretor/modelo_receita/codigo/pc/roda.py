"""Fila do PC: pega as tarefas em tarefas.json (no repositorio), roda uma de cada vez usando os nucleos livres, devolve os resultados e procura a proxima.
Uso: python roda.py --horas 14
So roda programas .py desta pasta. Prioridade baixa: o PC continua livre para usar. Para parar: Ctrl+C ou criar o arquivo PARAR em ~/pipo_ml. Ao abrir de novo, continua de onde parou."""
import os,sys,re,json,time,glob,shutil,subprocess,argparse,platform
AQUI=os.path.dirname(os.path.abspath(__file__)); CASA=os.environ.setdefault('PIPO_ML',os.path.join(os.path.expanduser('~'),'pipo_ml')); os.makedirs(os.path.join(CASA,'logs'),exist_ok=True)
DEV=os.path.normpath(os.path.join(AQUI,'..','..','resultados')); FEITO=os.path.join(CASA,'feito.json'); WIN=os.name=='nt'
AMB={**os.environ,'GIT_TERMINAL_PROMPT':'0','GCM_INTERACTIVE':'never','PYTHONIOENCODING':'utf-8','PYTHONUTF8':'1'}
diz=lambda *a:print(time.strftime('%d/%m %H:%M'),*a,flush=True)
def git(*a,t=180):
    try: r=subprocess.run(['git','-C',AQUI,*a],capture_output=True,text=True,encoding='utf-8',errors='replace',env=AMB,timeout=t); return r.returncode==0,(r.stdout+r.stderr).strip()
    except Exception as e: return False,repr(e)
def le(p,v):
    try: return json.load(open(p,encoding='utf-8'))
    except Exception: return v
def grava(p,v): json.dump(v,open(p+'.t','w',encoding='utf-8'),ensure_ascii=False,indent=1); os.replace(p+'.t',p)
def junta():   # so numeros resumidos: nada da base sai daqui
    os.makedirs(DEV,exist_ok=True)
    for d in glob.glob(os.path.join(CASA,'estouro','res_*')):
        q=os.path.join(DEV,os.path.basename(d)); os.makedirs(q,exist_ok=True); [shutil.copy2(f,q) for f in glob.glob(os.path.join(d,'*.json')) if os.path.getsize(f)<3e6]
    grava(os.path.join(DEV,'estado_pc.json'),dict(quando=time.strftime('%Y-%m-%d %H:%M'),nucleos=os.cpu_count(),python=platform.python_version(),sistema=platform.system(),feito=le(FEITO,{})))
SO_MEU=os.path.normcase(os.path.realpath(AQUI)).startswith(os.path.normcase(os.path.realpath(CASA)))   # copia so da fila, dentro de ~/pipo_ml: so nela pode sobrescrever
def atualiza(devolve=False):
    if not SO_MEU:
        ok,m=git('pull','-q','--ff-only'); junta() if devolve else None; return ok
    for k in range(4):
        ok,m=git('fetch','-q','--depth','1','origin','main')
        if not ok: diz('sem acesso ao repositorio agora:',m[-160:]); return False
        git('reset','-q','--hard','FETCH_HEAD')
        if not devolve: return True
        junta(); git('add','-A',DEV); ok,m=git('-c','user.name=Lucas Costa Oliveira','-c','user.email=Lucas1234487@users.noreply.github.com','commit','-q','-m','Resultados do PC')
        if not ok: return True      # nada novo
        ok,m=git('push','-q','origin','HEAD:main')
        if ok: return True
        if any(x in m.lower() for x in('denied','403','authentication','could not read','credential','permission')): break
        time.sleep(5)
    z=os.path.join(CASA,'resultados_para_anexar'); shutil.make_archive(z,'zip',DEV); diz('nao consegui subir sozinho; os resultados estao em',z+'.zip'); return False
def acordado():
    if WIN:
        import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)   # nao dormir enquanto a fila estiver ligada
def roda(t,n):
    s=t['cmd'][0]; assert re.fullmatch(r'[a-z0-9_]+\.py',s) and os.path.exists(os.path.join(AQUI,s)),s; c=t.get('copias',1); c=n if c=='N' else int(c); P=[]; t0=time.time()
    for i in range(c):
        f=open(os.path.join(CASA,'logs',f"{t['id']}{'_'+str(i) if c>1 else ''}.log"),'w',encoding='utf-8'); a=[str(x).replace('{N}',str(n)).replace('{i}',str(i)) for x in t['cmd'][1:]]; P.append((subprocess.Popen([sys.executable,os.path.join(AQUI,s),*a],stdout=f,stderr=subprocess.STDOUT,cwd=CASA,env={**AMB,**{k:str(v) for k,v in t.get('env',{}).items()}},**(dict(creationflags=0x4000) if WIN else dict(preexec_fn=lambda:os.nice(10)))),f))
    lim=t0+60*float(t.get('limite_min',600)); parou=False
    while any(p.poll() is None for p,_ in P):
        time.sleep(3)
        if time.time()>lim or os.path.exists(os.path.join(CASA,'PARAR')): parou=True; [p.terminate() for p,_ in P if p.poll() is None]; time.sleep(3); break
    [f.close() for _,f in P]; r=[p.poll() for p,_ in P]; fim=''.join(open(f.name,encoding='utf-8',errors='replace').read()[-(1500 if c==1 else 400):] for _,f in P[:4]); return dict(ok=all(x==0 for x in r) and not parou,codigos=r[:20],min=round((time.time()-t0)/60,1),fim=time.strftime('%H:%M'),log=re.sub(re.escape(os.path.expanduser('~')),'~',fim))
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--horas',type=float,default=14); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 4)-2)); g=a.parse_args(); ini=time.time(); acordado(); diz('fila ligada,',g.processos,'processos'); vazio=0
    while time.time()-ini<g.horas*3600 and not os.path.exists(os.path.join(CASA,'PARAR')):
        atualiza(); F=le(FEITO,{}); T=[t for t in le(os.path.join(AQUI,'tarefas.json'),[]) if t['id'] not in F and all(F.get(d,{}).get('ok') for d in t.get('depois_de',[]))]
        if not T:
            if vazio%15==0: diz('sem tarefa nova, olhando a cada 2 minutos')
            vazio+=1; time.sleep(120); continue
        vazio=0; t=T[0]; diz('comecou',t['id'],'|',t.get('o_que','')); 
        try: r=roda(t,g.processos)
        except Exception as e: r=dict(ok=False,log=repr(e)[:500])
        if os.path.exists(os.path.join(CASA,'PARAR')): break
        F=le(FEITO,{}); F[t['id']]=r; grava(FEITO,F); diz('terminou' if r['ok'] else 'DEU ERRO',t['id'],r.get('min'),'min'); atualiza(True)
    diz('fila desligada')
