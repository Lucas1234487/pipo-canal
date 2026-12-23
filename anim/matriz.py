import json
def m(itens,tam): return [dict(plano=p,fmt=f,fatia=f'{k}/{n}') for p,f,q in itens for n in [max(1,round(q/tam))] for k in range(n)]
P=[('mesa4','h',184),('dia10','h',57),('vazio','h',66),('voo','h',134),('porta','h',203),('mesa4','v',184),('dia10','v',57),('vazio','v',66)]
json.dump(m(P,50),open('matriz.json','w')); print(len(m(P,50)))
