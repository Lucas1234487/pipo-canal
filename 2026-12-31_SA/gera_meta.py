# meta, roteiro, fatos e agenda das duas versoes do short da reclamacao
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); TM=json.load(open('/tmp/r31/timing.json')); H=['#PipoPop','#História','#Reclamação','#Atendimento','#Curiosidades']; HO='2026-12-31T18:03:00-03:00'
DESC='''Ele pagou por cobre bom e recebeu cobre ruim. Ficou tão bravo que escreveu a bronca em barro, quase quatro mil anos atrás.

O cliente se chamava Nanni e o vendedor, Ea-nasir. Por volta de 1750 a.C., na cidade de Ur, Nanni reclamou do cobre errado e do jeito que trataram o mensageiro dele. A tabuleta foi achada na casa ligada ao vendedor, junto com outras reclamações, e hoje é do Museu Britânico. É a reclamação de cliente por escrito mais antiga que se conhece. Ninguém sabe se ele recebeu o dinheiro de volta.

Fontes: Guinness World Records; National Geographic; Museu Britânico (1953,0411.71). A caveira na fila é brincadeira nossa.
Animação original do canal.

'''+' '.join(H)
ITENS=['som','meme','conflito','para_anda','prestes','frase']; FR=dict(A='Quando você paga caro e o vendedor manda o pior',B='A primeira reclamação'); RED=dict(A=('youtube','facebook'),B=('instagram','tiktok'))
for v in 'AB':
    O=f'{FILA}/2026-12-31_S{v}'; os.makedirs(O,exist_ok=True); u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo='A reclamação mais antiga do mundo é de um cliente bravo',descricao=DESC,comentario_fixado='O que você comprou e chegou completamente diferente? 📦',hashtags=H,horario=HO,duracao_s=27.05,estilo='pipopop',estilo_nota='loja de cobre em Ur, delivery errado e pilha de tabuletas, desenho próprio',faixa_en_motivo='short autoral, sem longo ligado',melhoria_aplicada='Padrão de abertura encrenca (docs/diretor/modelo_receita/PADRAO.md). Pausa dramática no som (alto, quase mudo, alto), achada na análise de 25/12.',upload_hd='upload_hd.mp4',padrao=dict(frase=FR[v],versao=v,itens=ITENS if v=='A' else [i for i in ITENS if i!='frase'],opcionais=['mistura']+(['com_voce'] if v=='A' else [])),par='2026-12-31_S'+('B' if v=='A' else 'A'),creditos_midia='animação, trilha e efeitos próprios; fontes Montserrat e Archivo Black (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None)
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=m['titulo'],falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=FR[v]),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    a=dict(aprovado=None,obs='NÃO AGENDAR antes do ok do Lucas. Entra no lugar de 2026-12-31_R (Sol), que vai para 07/01 18h03 sem subir de novo. Versão A no YouTube e no Facebook, versão B no Instagram e no TikTok.')
    for r in('youtube','instagram','facebook'): a[r]=dict(via='pendente_api',horario=HO,video='upload_hd.mp4') if r in RED[v] else dict(status='não publicar',motivo='a outra versão vai nesta rede')
    json.dump(a,open(O+'/agendado.json','w'),ensure_ascii=False,indent=1); json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w'))
    open(O+'/fatos.md','w').write('''# Fatos: a primeira reclamação
| O que o vídeo diz | Fonte, lida em 25/12/2026 |
|---|---|
| Quase quatro mil anos, escrita em barro | https://www.guinnessworldrecords.com/news/2026/1/angry-customer-demands-refund-the-story-of-the-first-customer-complaint : 1750 a.C.; https://www.nationalgeographic.com/premium/article/ea-nasir-copper-merchant-ur |
| O cliente se chamava Nanni; cobre bom, cobre ruim | as duas acima |
| Destrataram o mensageiro | National Geographic e https://en.wikipedia.org/wiki/Complaint_tablet_to_Ea-n%C4%81%E1%B9%A3ir : tratado com desprezo |
| Achada na casa do vendedor, com outras reclamações | National Geographic (casa do vendedor; o museu tem outras provas dos negócios dele); https://www.helpscout.com/blog/oldest-customer-service-complaint/ (junto de outras cartas de reclamação) |
| A mais antiga que se conhece | https://guinnessworldrecords.com/world-records/537889-oldest-written-customer-complaint |
| Ninguém sabe se devolveram o dinheiro | Guinness, 30/01/2026 |

Cuidados: "que se conhece", porque pode haver outra não achada. Na descrição, "casa ligada ao vendedor", porque a identificação é dos arqueólogos. A peça é do Museu Britânico e está emprestada a Abu Dhabi: não dizer "em Londres". O chute no mensageiro, o armário e a caveira são brincadeira.
''')
print('ok')
