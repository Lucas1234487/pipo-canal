"""Perguntas de sentido para cada video: um modelo pequeno de linguagem (multilingue, MIT) le a frase da tela e a legenda e responde o quanto cada afirmacao e verdade.
Vira o grupo 'perguntas'. Uso: python estouro_perguntas.py --processos 8"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys,time,argparse
from estouro_dados import *
PQ={'me vejo nisso':'The viewer would recognize themselves in this situation.','mandaria para um amigo':'This is something people would send to a friend.','piada':'This is a joke.','ironia':'This is sarcastic.','injustica com o autor':'Someone did something wrong to the author.','conflito entre duas pessoas':'There is a conflict between two people.','algo da errado':'Something goes wrong.','surpresa, virada':'There is a surprising twist.','esconde algo':'The text hides something and makes people curious.','revela segredo':'The text reveals a secret.','conselho util':'The text gives useful advice.','ensina um fato':'The text teaches a fact.','opiniao forte':'The text expresses a strong opinion.','muita gente discordaria':'Many people would disagree with this.','orgulho':'The author is proud of something.','vergonha':'The author is embarrassed.','raiva':'The author is angry.','tristeza':'The author is sad.','amor, namoro':'This is about love or relationships.','familia':'This is about family.','trabalho ou escola':'This is about work or school.','dinheiro':'This is about money.','saude ou corpo':'This is about health or the body.','morte ou perigo':'This is about death or danger.','fala de um grupo de pessoas':'This is about a specific group of people.','compara duas coisas':'This compares two things.','infancia ou passado':'This is about childhood or the past.','fala direto com quem ve':'The text talks directly to the viewer.','pede algo a quem ve':'The text asks the viewer to do something.','conta uma historia':'The text tells a story.','historia sem fim':'The story is unfinished.','conta o que alguem disse':'This describes what someone said.','absurdo, impossivel':'Something absurd or impossible happens.','acontece com todo mundo':'This happens to everyone.','raro':'This is something that rarely happens.','bicho':'This is about an animal.','comida':'This is about food.','propaganda':'This is an advertisement.','famoso, filme ou jogo':'This is about a celebrity, a movie or a game.','fofo, aquece o coracao':'The text is wholesome and heartwarming.','medo, misterio':'The text is scary or mysterious.','alguem e julgado':'Someone is being judged by other people.','alguem finge ou esconde':'Someone is pretending or hiding something from another person.','alguem vence alguem':'Someone wins against another person.'}
RP='MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli/resolve/main/'
def olho_texto():
    baixa(HF+RP+'onnx/model.onnx',cam('perg.onnx')); baixa(HF+RP+'tokenizer.json',cam('perg_tok.json'))
    return cam('perg.onnx')      # sem compactar: a versao de 8 bits perdeu a nocao das respostas no teste
_s=None
def _responde(a):
    global _s
    arq,nome,T=a
    import onnxruntime as ort; from tokenizers import Tokenizer
    if _s is None: o=ort.SessionOptions(); o.intra_op_num_threads=1; _s=ort.InferenceSession(arq,o),Tokenizer.from_file(cam('perg_tok.json'))
    s,t=_s; t.enable_truncation(56,strategy='only_first'); H=list(PQ.values()); n={i.name for i in s.get_inputs()}; O=np.zeros((len(T),len(H)),np.float32); B=128
    for j,h in enumerate(H):
        for k in range(0,len(T),B):
            e=t.encode_batch([(x,h) for x in T[k:k+B]]); L=max(sum(x.attention_mask) for x in e); I=np.ones((len(e),L),np.int64); A=np.zeros((len(e),L),np.int64)
            for q,x in enumerate(e): z=sum(x.attention_mask); I[q,:z]=x.ids[:z]; A[q,:z]=1
            d={'input_ids':I,'attention_mask':A}
            if 'token_type_ids' in n: d['token_type_ids']=np.zeros_like(I)
            r=s.run(None,d)[0]; O[k:k+B,j]=r[:,0]-r[:,2]
    np.save(cam('e',nome+'.t.npy'),O.astype(np.float16)); os.replace(cam('e',nome+'.t.npy'),cam('e',nome+'.npy')); return nome
def responde(T,nproc,por=2000):
    os.makedirs(cam('e'),exist_ok=True); arq=olho_texto(); o=np.argsort([len(x) for x in T],kind='stable'); ch=hashlib.md5(('perg'+'|'.join(T[:50])+str(len(T))).encode()).hexdigest()[:8]; J=[(arq,f'p{ch}_{k:07d}',[T[i][:180] for i in o[k:k+por]]) for k in range(0,len(T),por)]; F=[j for j in J if not os.path.exists(cam('e',j[1]+'.npy'))]; diz('perguntas:',len(T),'textos x',len(PQ),'em',len(F),'lotes')
    if nproc>1 and F:
        import multiprocessing as mp
        with mp.Pool(nproc) as p:
            for i,_ in enumerate(p.imap_unordered(_responde,F)): (i%5==0) and diz('perguntas',i+1,'de',len(F))
    else: [(_responde(j),diz('perguntas',i+1,'de',len(F))) for i,j in enumerate(F)]
    X=np.zeros((len(T),len(PQ)),np.float32); [X.__setitem__(o[k:k+por],np.load(cam('e',f'p{ch}_{k:07d}.npy'))) for k in range(0,len(T),por)]; return X
def grupo(nproc=1):
    f=cam(f'perguntas_{ALVO}_{VER}.npy')
    if os.path.exists(f): return
    if ALVO in KUAI: import seguir_base as SB; L=np.load(SB.monta(ALVO,nproc))['L'].ravel(); T=pickle.load(open(SB.k('txt.pkl'),'rb')); T=[T[i] for i in L]
    else: A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; W=np.load(cam('W.npy')); inv=np.load(cam('inv.npy')); pw=np.zeros(W.max()+1,np.int64); pw[W]=np.arange(len(W)); u=pickle.load(open(cam('u.pkl'),'rb')); T=[u[i] for i in inv[pw[R[amostra()[0].ravel()]]]]
    uq,iv=np.unique(np.array(T,dtype=object).astype(str),return_inverse=True); X=responde(list(uq),nproc)[iv]; X[[not t.strip() for t in T]]=np.nan; np.save(f,X.astype(np.float16)); json.dump(list(PQ),open(cam('perguntas.json'),'w',encoding='utf-8'),ensure_ascii=False); diz('grupo perguntas',X.shape)
if __name__=='__main__': a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); g=a.parse_args(); grupo(g.processos)
