# meta, roteiro, fatos e agenda das duas versoes do short do cutucador
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); TM=json.load(open('/tmp/r30/timing.json')); H=['#PipoPop','#História','#Inglaterra','#Igreja','#Curiosidades']; HO='2026-12-30T18:03:00-03:00'
DESC='''Na Inglaterra dos anos 1700, dormir na igreja dava cutucada. E o cutucador era pago para isso.

O nome do serviço era sluggard waker, o acordador de preguiçosos. Ele andava pela igreja com uma vara comprida: ponta de metal para acordar os homens, rabo de raposa para acordar as mulheres. Na paróquia de Trysull, o pagamento era de vinte xelins por ano para alguém circular durante o sermão e manter todo mundo acordado.

Fontes: jornal Temuka Leader (1884); William Andrews, Curiosities of the Church; P. H. Ditchfield, The Parish Clerk (1907). O cartaz de emprego e o cutucador dormindo são brincadeira nossa.
Animação original do canal.

'''+' '.join(H)
ITENS=['som','meme','conflito','para_anda','prestes','frase']; FR=dict(A='Quando você dorme na igreja e o cutucador vem vindo',B='O cutucador da igreja'); RED=dict(A=('instagram','tiktok'),B=('youtube','facebook'))
for v in 'AB':
    O=f'{FILA}/2026-12-30_S{v}'; os.makedirs(O,exist_ok=True); u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo='Dormiu na igreja? Tinha gente paga pra te cutucar',descricao=DESC,comentario_fixado='Qual foi o lugar mais errado em que você já pegou no sono? 😴',hashtags=H,horario=HO,duracao_s=29.45,estilo='pipopop',estilo_nota='igreja inglesa com vitral, cartaz de emprego e veludo, desenho próprio',faixa_en_motivo='short autoral, sem longo ligado',melhoria_aplicada='Padrão de abertura encrenca (docs/diretor/modelo_receita/PADRAO.md). Pausa dramática no som (alto, quase mudo, alto), achada na análise de 25/12.',upload_hd='upload_hd.mp4',padrao=dict(frase=FR[v],versao=v,itens=ITENS if v=='A' else [i for i in ITENS if i!='frase'],opcionais=['mistura']+(['com_voce'] if v=='A' else [])),par='2026-12-30_S'+('B' if v=='A' else 'A'),creditos_midia='animação, trilha e efeitos próprios; fontes Montserrat e Archivo Black (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None)
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=m['titulo'],falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=FR[v]),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    a=dict(aprovado=None,obs='NÃO AGENDAR antes do ok do Lucas. Entra no lugar de 2026-12-30_R (Mílon), que vai para 06/01 18h03 sem subir de novo. Versão A no Instagram e no TikTok, versão B no YouTube e no Facebook.')
    for r in('youtube','instagram','facebook'): a[r]=dict(via='pendente_api',horario=HO,video='upload_hd.mp4') if r in RED[v] else dict(status='não publicar',motivo='a outra versão vai nesta rede')
    json.dump(a,open(O+'/agendado.json','w'),ensure_ascii=False,indent=1); json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w'))
    open(O+'/fatos.md','w').write('''# Fatos: o cutucador da igreja
| O que o vídeo diz | Fonte, lida em 25/12/2026 |
|---|---|
| Inglaterra, anos 1700; gente paga para acordar quem dormia | https://en.wikipedia.org/wiki/Sluggard_waker : serviço do século 18 em igrejas britânicas, feito por alguém da paróquia |
| "Acordador de preguiçoso" | tradução de sluggard waker |
| Vinte xelins por ano, para andar durante o sermão e manter todos acordados | Temuka Leader, 18/11/1884, https://paperspast.natlib.govt.nz/newspapers/TEML18841118.2.19 : paróquia de Trysull, vinte xelins por ano a um homem pobre |
| Bolinha de metal para os homens, rabo de raposa para as mulheres | mesma página da Wikipedia (ponta de latão ou forquilha para homens, rabo de raposa para mulheres); o jornal de 1884 descreve a vara com rabo de raposa numa ponta e bolinha na outra |

Cuidados: dizemos "numa paróquia", porque o valor é de uma só. O cartaz, a pergunta final e a Pipo com a varinha são brincadeira. O sono e o susto são de desenho; ninguém se machuca. A cena não zomba de fé, só do sono.
''')
print('ok')
