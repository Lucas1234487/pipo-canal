# meta, roteiro, fatos e agenda das duas versoes do short do cafe
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); TM=json.load(open('/tmp/r10/timing.json')); H=['#PipoPop','#Café','#História','#Curiosidades','#Prússia']; HO='2027-01-10T18:03:00-03:00'
DESC='''Batem na sua porta porque sentiram o cheiro do seu café. E a culpa é do rei.

Na Prússia, em 1781, Frederico, o Grande, proibiu o povo de torrar café em casa: só quem tinha licença podia, e a venda passou a ser do Estado. Para pegar quem torrava escondido, ele contratou cerca de 400 ex-soldados para andar pelas ruas cheirando o ar. O povo chamava de "farejadores de café". Quem era pego pagava multa, e um quarto ia para o farejador. O rei morreu em 1786, a regra caiu no ano seguinte, e o emprego acabou junto.

Fontes: Museu Alemão da Alfândega e museum.de; Popular Science; Mental Floss; German History in Documents.
Animação original do canal.

'''+' '.join(H)
ITENS=['som','meme','conflito','para_anda','prestes','frase','fala_logo','ironia']; FR=dict(A='Quando você passa um café e batem na sua porta',B='O farejador de café'); RED=dict(A=('youtube','facebook'),B=('instagram','tiktok'))
for v in 'AB':
    O=f'{FILA}/2027-01-10_S{v}'; os.makedirs(O,exist_ok=True); u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo='Por que esse rei mandou farejar café na casa dos outros?',descricao=DESC,comentario_fixado='Se um farejador passasse na sua rua agora, ele batia na sua porta? ☕',hashtags=H,horario=HO,duracao_s=25.5,estilo='pipopop',estilo_nota='cozinha, porta que arromba, farejador de nariz gigante, rei e exército de narizes, desenho próprio',faixa_en_motivo='short autoral, sem longo ligado',melhoria_aplicada='Padrão de abertura encrenca (docs/diretor/modelo_receita/PADRAO.md). Fala aos 0,1 s, porta que abre aos 1,95 s, virada "só que" aos 4,2 s; número só escrito; título em pergunta aberta.',upload_hd='upload_hd.mp4',padrao=dict(frase=FR[v],versao=v,itens=ITENS if v=='A' else [i for i in ITENS if i!='frase'],receita='Susto',opcionais=['troca_cena','sem_cenario']+(['com_voce'] if v=='A' else [])),par='2027-01-10_S'+('B' if v=='A' else 'A'),creditos_midia='animação, trilha e efeitos próprios; fonte Montserrat e Alfa Slab One (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None)
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=m['titulo'],falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=FR[v]),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    a=dict(aprovado=None,obs='NÃO AGENDAR antes do ok do Lucas. Sugestão: 10/01 18h03. Versão A no YouTube e no Facebook, versão B no Instagram e no TikTok.')
    for r in('youtube','instagram','facebook'): a[r]=dict(via='pendente_api',horario=HO,video='upload_hd.mp4') if r in RED[v] else dict(status='não publicar',motivo='a outra versão vai nesta rede')
    json.dump(a,open(O+'/agendado.json','w'),ensure_ascii=False,indent=1); json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w'))
    open(O+'/fatos.md','w').write('''# Fatos: os farejadores de café
| O que o vídeo diz | Fonte, lida em 25/12/2026 |
|---|---|
| Farejador de café existiu (Kaffeeriecher), na Prússia de Frederico, o Grande | https://en.wikipedia.org/wiki/Coffee_sniffers e https://www.popsci.com/health/coffee-ban-history |
| Torrar em casa foi proibido; o Estado queria a venda só para ele | decreto de 21/01/1781, no audioguia do museum.de, e https://germanhistorydocs.org |
| Ex-soldados andavam cheirando a rua | Popular Science e Mental Floss (cerca de 400) |
| Quem era pego pagava multa, e um quarto ia para o farejador | Popular Science |
| O rei morreu (agosto de 1786) e a regra caiu no ano seguinte (1787) | https://brewminate.com e museum.de |

Cuidados: "exército" é jeito de falar, eram uns 400. O nariz gigante e a porta arrombada são brincadeira; o vídeo não diz que eles entravam à força.
''')
print('ok')
