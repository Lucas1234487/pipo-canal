# meta, roteiro, fatos e agenda das duas versoes do short da escola
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); TM=json.load(open('/tmp/r29/timing.json')); H=['#PipoPop','#História','#Suméria','#Escola','#Curiosidades']; HO='2026-12-29T18:03:00-03:00'
DESC='''Quatro mil anos atrás, um aluno da Suméria levou nove varadas num dia só. E resolveu tudo com um jantar.

O texto conta o dia dele: bronca pelo atraso, vara por conversar, por levantar, pela letra feia. Aí ele pede ao pai que convide o professor. O professor ganha lugar de honra, vinho de tâmara, roupa nova, um presente e um anel, e passa a elogiar o menino.

Quem traduziu foi Samuel Noah Kramer, que chamou o caso de primeiro puxa-saco registrado da história.

Fontes: World History Commons (tradução de Kramer, 1949); World History Encyclopedia; CDLI. O dia seguinte é brincadeira nossa.
Animação original do canal.

'''+' '.join(H)
ITENS=['som','meme','conflito','para_anda','prestes','frase']; FR=dict(A='POV: você chegou atrasado na escola há 4 mil anos',B='A escola de 4 mil anos'); RED=dict(A=('youtube','facebook'),B=('instagram','tiktok'))
for v in 'AB':
    O=f'{FILA}/2026-12-29_S{v}'; os.makedirs(O,exist_ok=True); u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo='O primeiro puxa-saco da história',descricao=DESC,comentario_fixado='Qual foi a bronca mais injusta que você já levou na escola? 🏺',hashtags=H,horario=HO,duracao_s=29.95,estilo='pipopop',estilo_nota='sala de barro, tabuleta e mosaico inspirado no Estandarte de Ur, desenho próprio',faixa_en_motivo='short autoral, sem longo ligado',melhoria_aplicada='Padrão de abertura encrenca (docs/diretor/modelo_receita/PADRAO.md). Só o narrador fala: o Lucas não gostou das vozes de personagem do short da manga.',upload_hd='upload_hd.mp4',padrao=dict(frase=FR[v],versao=v,itens=ITENS if v=='A' else [i for i in ITENS if i!='frase'],opcionais=['mistura']+(['com_voce'] if v=='A' else [])),par='2026-12-29_S'+('B' if v=='A' else 'A'),creditos_midia='animação, trilha e efeitos próprios; fontes Montserrat e Archivo Black (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None)
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=m['titulo'],falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=FR[v]),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    a=dict(aprovado=None,obs='NÃO AGENDAR antes do ok do Lucas. Entra no lugar de 2026-12-29_R (Gelo x Vulcão), que vai para 05/01 18h03 sem subir de novo. Versão A no YouTube e no Facebook, versão B no Instagram (e TikTok, se der): o contrário do short da manga.')
    for r in('youtube','instagram','facebook'): a[r]=dict(via='pendente_api',horario=HO,video='upload_hd.mp4') if r in RED[v] else dict(status='não publicar',motivo='a outra versão vai nesta rede')
    json.dump(a,open(O+'/agendado.json','w'),ensure_ascii=False,indent=1); json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w'))
    open(O+'/fatos.md','w').write('''# Fatos: a escola suméria
| O que o vídeo diz | Fonte, lida em 25/12/2026 |
|---|---|
| Texto da Suméria, de uns 4 mil anos atrás | https://worldhistorycommons.org/sumerian-school-days : por volta de 2000 a.C.; montado de 1909 a 1949 com 21 tabuletas e pedaços, o maior de Nippur, no atual Iraque |
| Bronca pelo atraso | mesma página: o monitor pergunta por que ele está atrasado. A vara por atraso aparece como medo do aluno, por isso dizemos "bronca" |
| Nove varadas num dia só; conversar, levantar, letra feia | mesma página: nove vezes. Os motivos usados são três dos nove |
| O aluno pede ao pai para convidar o professor | mesma página; https://www.worldhistory.org/article/2144/schooldays-sumerian-satire--the-scribal-life/ |
| Lugar de honra, vinho de tâmara, roupa nova, presente, anel | mesma página: assento de honra, vinho de tâmara e óleo, roupa nova, um presente e um anel na mão |
| Promessa da escola | mesma página: o professor prevê que ele será o melhor entre os alunos |
| Primeiro puxa-saco registrado | Kramer, 1949 (JAOS 69): primeiro caso registrado de "apple-polishing" |

Cuidados: Kramer lê o texto como sátira escrita por um professor; o vídeo diz "está num texto", não "aconteceu". A vara bate na mesa, nunca no aluno. O óculos escuro, a estatueta e o dia seguinte são brincadeira. O mosaico é desenho nosso, inspirado no Estandarte de Ur (não é cópia).
''')
print('ok')
