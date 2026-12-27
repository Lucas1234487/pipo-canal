# tempos das cenas para o som, sem carregar os desenhos. python3 tempos.py grava /tmp/pf/tempos[_fb].json; K = Tempos(fb) le
import json,os,sys
B='/tmp/pf'
class Tempos:
    def __init__(s,fb=False):
        s.__dict__.update(json.load(open(B+('/tempos_fb.json' if fb else '/tempos.json'))))
        for k in('C0','C1'): pass
        import unicodedata; s._n=lambda t:''.join(ch for ch in unicodedata.normalize('NFD',t.lower()) if ch.isalnum())
    def ini(s,i): return s.INI[i]
    def pal(s,i,w,n=0): L=[x[1] for x in s.I[i][2] if s._n(x[0]).startswith(s._n(w))]; return L[min(n,len(L)-1)]
    def fim(s,i): return s.I[i][1]
    @staticmethod
    def mix(a,b,u): return a+(b-a)*u
if __name__=='__main__':
    fb='FB' in sys.argv; os.environ.update({'FB':'1'} if fb else {}); sys.argv=['x']; import cap8 as K
    d={k:getattr(K,k) for k in('I','ORD','POKE','C0','C1','ini_rel','ini_mad','qB','qC','NUM','FIMV')}; d.update({f'{x}{n}':getattr(K,f'{x}{n}') for x in'FA' for n in range(1,8)}); d['INI']={i:K.ini(i) for i in K.ORD}; json.dump(d,open(B+('/tempos_fb.json' if fb else '/tempos.json'),'w')); print('ok',len(d['INI']))
