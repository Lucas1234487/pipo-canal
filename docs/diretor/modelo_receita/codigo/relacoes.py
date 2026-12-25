# o que se repete DENTRO dos canais (compara o canal com ele mesmo), por faixa
import numpy as np,pandas as pd
d=pd.read_pickle('/tmp/ml/pronto.pkl'); NI=d.topics.isin(['Science / Education','Animation'])
def tab(n,s,q):
    r=[]
    for f,x in q.groupby(s,observed=True):
        c=x.groupby('channel_id').y.agg(['mean','size']); c=c[c['size']>=5]['mean']
        if len(c)<12: continue
        b=[np.random.default_rng(j).choice(c,len(c)).mean() for j in range(500)]; r.append((f,len(x),len(c),*(round(100*(10**v-1),1) for v in(c.mean(),*np.percentile(b,[2.5,97.5])))))
    print('\n##',n); print(pd.DataFrame(r,columns=['faixa','videos','canais','efeito%','min','max']).to_string(index=False))
# centra por canal para tirar o nivel do canal
d['y']=d.y-d.groupby('channel_id').y.transform('mean')
for nome,q in(('TODOS',d),('CIENCIA+ANIMACAO',d[NI])):
    print('\n=====',nome,len(q),q.channel_id.nunique())
    tab('duracao',pd.cut(q.duration,[0,15,25,35,45,60,90,181]),q); tab('hora local aprox',pd.cut(q.hora,[-1,5,8,11,14,17,20,23]),q); tab('dia (0=seg)',q.dia,q); tab('intervalo desde o ultimo (h)',pd.cut(q.intervalo_h,[-1,1,4,12,26,50,400]),q)
    tab('titulo, palavras',pd.cut(q.title_word_count,[-1,3,5,8,12,60]),q)
    for c in('title_question_count','title_number_count','title_exclamation_count','title_hashtags_count','title_has_emojis','has_transcript'): tab(c,(q[c]>0),q)
    h=[c for c in d if c.startswith('hook_')]; tab('gancho',q[h].idxmax(axis=1).str[5:45],q)
    qr=lambda c:pd.qcut(q.groupby('channel_id')[c].rank(pct=True),4,labels=['1 baixo','2','3','4 alto'])
    for c in('mean_flow','mean_frame_diff','speech_rate_wpm','mean_brightness','text_presence_ratio','person_presence_ratio','title_thumbnail_consistency'): tab(c+' (contra o proprio canal)',qr(c),q)
