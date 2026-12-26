# meta, roteiro, fatos e agenda das duas versoes do short do pe no chao
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); TM=json.load(open('/tmp/r06/timing.json')); H=['#PipoPop','#Mãe','#Resfriado','#Curiosidades','#MitoOuVerdade']; HO='2027-01-06T18:03:00-03:00'
DESC='''Toda mãe já gritou isso. E um teste de 2005 deu um pouco de razão pra ela.

Resfriado vem de vírus, não do piso. Mas pesquisadores de Cardiff, no País de Gales, juntaram 180 pessoas: metade ficou 20 minutos com os pés em água gelada, a outra metade com os pés numa bacia vazia. Nos quatro a cinco dias seguintes, 13 de 90 do grupo gelado disseram ter pegado resfriado, contra 5 de 90 do outro. A ideia deles: o frio fecha os vasinhos do nariz, a defesa cai e um vírus que já estava lá aproveita. Só que o estudo contou sintomas e não procurou o vírus. Por enquanto, empate.

Fontes: Johnson e Eccles, Family Practice, 2005 (Universidade de Cardiff). É curiosidade, não orientação médica.
Animação original do canal.

'''+' '.join(H)
ITENS=['som','meme','conflito','para_anda','prestes','frase','fala_logo','ironia']; FR=dict(A='Se sua mãe te pega descalço no chão gelado',B='Pé no chão gelado'); RED=dict(A=('instagram','tiktok'),B=('youtube','facebook'))
for v in 'AB':
    O=f'{FILA}/2027-01-06_S{v}'; os.makedirs(O,exist_ok=True); u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo='Pé no chão gelado dá resfriado?',descricao=DESC,comentario_fixado='Qual era a frase da sua mãe quando te via descalço? 👇',hashtags=H,horario=HO,duracao_s=29.2,estilo='pipopop',estilo_nota='corredor de casa, chinelo parado no ar, nariz por dentro e placar, desenho próprio',faixa_en_motivo='short autoral, sem longo ligado',melhoria_aplicada='Padrão de abertura encrenca (docs/diretor/modelo_receita/PADRAO.md). Primeiro com a curva de retenção: virada "só que" aos 4,4 s, arranque aos 1,6 s, números escritos e não falados, título em pergunta aberta.',upload_hd='upload_hd.mp4',padrao=dict(frase=FR[v],versao=v,itens=ITENS if v=='A' else [i for i in ITENS if i!='frase'],receita='Briga',opcionais=['familia','troca_cena']+(['com_voce'] if v=='A' else [])),par='2027-01-06_S'+('B' if v=='A' else 'A'),creditos_midia='animação, trilha e efeitos próprios; fonte Montserrat (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None)
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=m['titulo'],falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=FR[v]),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    a=dict(aprovado=None,obs='NÃO AGENDAR antes do ok do Lucas. Vaga livre de 06/01 18h03. Versão A no Instagram e no TikTok, versão B no YouTube e no Facebook.')
    for r in('youtube','instagram','facebook'): a[r]=dict(via='pendente_api',horario=HO,video='upload_hd.mp4') if r in RED[v] else dict(status='não publicar',motivo='a outra versão vai nesta rede')
    json.dump(a,open(O+'/agendado.json','w'),ensure_ascii=False,indent=1); json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w'))
    open(O+'/fatos.md','w').write('''# Fatos: pé no chão gelado
| O que o vídeo diz | Fonte, lida em 25/12/2026 |
|---|---|
| Quem dá resfriado é vírus | https://pubmed.ncbi.nlm.nih.gov/12357708/ e https://abcnews.go.com/GMA/OnCall/story?id=1308122 |
| Um teste de 2005, em Cardiff, com 180 pessoas | https://orca.cardiff.ac.uk/id/eprint/71807/ e https://www.healthday.com/health-news/pulmonology/feeling-a-chill-can-brrrr-ing-on-a-cold-529127.html |
| Metade com os pés em água gelada, metade numa bacia vazia | ABC News e HealthDay (20 minutos) |
| 13 de 90 contra 5 de 90 disseram ter pegado resfriado, nos 4 a 5 dias seguintes | resumo do artigo (Cardiff) e https://nzherald.co.nz/world/chilly-feet-can-cause-a-cold-say-researchers/NJG7FC2GBNX4FTPOY4GI2MB7VY |
| O frio fecha os vasinhos do nariz e um vírus que já estava lá aproveita | hipótese de Ron Eccles, coautor: ABC News e https://www3.scienceblog.com/community/older/2005/2/200501280.shtml |
| Ninguém procurou o vírus | resumo do artigo: a relação com infecção ficou para outros estudos (https://pubmed.ncbi.nlm.nih.gov/16286463/) |

Cuidados: "em parte" e "a ideia é que", porque é hipótese. Estudos anteriores que puseram vírus no nariz de voluntários e depois esfriaram não acharam ligação. Alguns sites citam 29% contra 9%, que é outra medida (piora de sintomas); usamos a contagem do resumo. O placar é brincadeira.
''')
print('ok')
