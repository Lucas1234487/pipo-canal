# meta, roteiro, fatos e agenda das duas versoes do short da manga
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); TM=json.load(open('/tmp/r28/timing.json')); H=['#PipoPop','#Manga','#Leite','#Curiosidades','#HistóriaDoBrasil']
DESC='''Leite com manga mata? Muita gente no Brasil cresceu com esse medo.

Para quem tolera leite, a mistura não faz mal. Quando alguém passa mal, o culpado costuma ser o leite, em quem tem intolerância ou alergia, e não a manga.

A história mais contada diz que o boato nasceu no Brasil colônia, espalhado por senhores que não queriam que os escravizados bebessem o leite. Só que ninguém achou um documento que prove. A origem do boato pode ser outro boato.

Fontes: Tua Saúde (11/10/2026 e 09/12/2026); Super Rádio Tupi; Gazeta de S.Paulo.
Animação original do canal.

'''+' '.join(H)
ITENS=['som','meme','conflito','para_anda','prestes','frase']; FR=dict(A='Quando sua vó te pega tomando leite com manga',B='Manga com leite'); RED=dict(A=('instagram','tiktok'),B=('youtube','facebook'))
for v in 'AB':
    O=f'{FILA}/2026-12-28_S{v}'; u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo='Manga com leite faz mal? O boato do boato',descricao=DESC,comentario_fixado='Que mistura era proibida na sua casa? 🥭🥛',hashtags=H,horario='2026-12-28T18:03:00-03:00',duracao_s=36.95,estilo='pipopop',estilo_nota='cozinha de madrugada, delegacia e cordel, desenho próprio',faixa_en_motivo='short de humor brasileiro, sem longo ligado',melhoria_aplicada='Padrão de abertura encrenca (docs/diretor/modelo_receita/PADRAO.md): frase de situação, conflito e desfecho adiado.',vozes='narrador, vó e neto',upload_hd='upload_hd.mp4',padrao=dict(frase=FR[v],versao=v,itens=ITENS if v=='A' else [i for i in ITENS if i!='frase'],opcionais=['mistura','familia']+(['com_voce'] if v=='A' else [])),par='2026-12-28_S'+('B' if v=='A' else 'A'),creditos_midia='animação, trilha e efeitos próprios; fontes Montserrat e Archivo Black (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None)
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=m['titulo'],falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=FR[v]),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    a=dict(aprovado=None,obs='NÃO AGENDAR antes do ok do Lucas. Entra no lugar de 2026-12-28_R (Vírus), que vai para 04/01 18h03 sem subir de novo. Teste do padrão: versão A no Instagram (e TikTok, se der), versão B no YouTube e no Facebook. A comparação é a mesma animação, só muda a frase.')
    for r in('youtube','instagram','facebook'): a[r]=dict(via='pendente_api',horario='2026-12-28T18:03:00-03:00',video='upload_hd.mp4') if r in RED[v] else dict(status='não publicar',motivo='a outra versão vai nesta rede')
    json.dump(a,open(O+'/agendado.json','w'),ensure_ascii=False,indent=1)
    open(O+'/fatos.md','w').write('''# Fatos: manga com leite
| O que o vídeo diz | Fonte, lida em 25/12/2026 |
|---|---|
| Para quem tolera leite, a mistura não faz mal | https://www.tuasaude.com/news/2026/10/11/manga-com-leite-faz-mal/ : não faz mal para quem tolera bem os ingredientes; UFLA (Ciência Explica) |
| Quem passa mal costuma passar pelo leite | https://www.tuasaude.com/news/2026/12/09/manga-leite-faz-mal-origem-mito-atravessou-geracoes/ : o desconforto vem da lactose, em quem tem intolerância; Gazeta de S.Paulo cita também a alergia à proteína do leite |
| A história mais contada: Brasil colônia, leite caro, manga farta, boato espalhado por senhores | https://www.tupi.fm/saude/mito-verdade-manga-leite-faz-mal-crenca-surgiu/ ; https://www.gazetasp.com.br/estilo-de-vida/manga-com-leite-faz-mal-entenda-de-onde-surgiu-o-mito/ |
| Ninguém achou documento que prove | tuasaude.com, 11/10/2026 (não há documento que comprove a origem exata); tupi.fm (duas versões e nenhuma prova) |

Cuidados: o vídeo diz "costuma ser", não "é sempre". Quem tem alergia a manga existe, por isso não dizemos que a manga nunca faz mal a ninguém. A delegacia, o cordel e o chinelo são brincadeira. O chinelo não acerta ninguém.
''')
for v in 'AB':
    O=f'{FILA}/2026-12-28_S{v}'; json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w'))
print('ok')
