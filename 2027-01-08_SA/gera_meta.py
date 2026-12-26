# meta, roteiro, fatos e agenda das duas versoes do short do dentista
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); TM=json.load(open('/tmp/r08/timing.json')); H=['#PipoPop','#Dentista','#História','#Curiosidades','#MedoDeDentista']; HO='2027-01-08T18:03:00-03:00'
DESC='''Ele jurava que não ia doer. E levava uma banda inteira pra cada dente.

Painless Parker foi um dentista de rua dos Estados Unidos no começo do século 20. Atendia em cima de uma carroça, com plateia e banda de metais. Quando o paciente gritava, ele batia o pé, e a banda tocava mais alto. Usava um colar com 357 dentes, que dizia ter arrancado num dia só, e deixava um balde cheio ao lado. Acusado de propaganda enganosa por prometer dentista sem dor, em 1915 mudou o próprio nome na justiça: de Edgar para Painless, que em inglês quer dizer "sem dor".

Fontes: Smithsonian Magazine; Atlas Obscura; Dentistry Today; Universidade Temple, que guarda o colar e o balde.
Animação original do canal.

'''+' '.join(H)
ITENS=['som','meme','conflito','para_anda','prestes','frase','fala_logo','ironia']; FR=dict(A='Quando o dentista jura que não vai doer',B='O dentista sem dor'); RED=dict(A=('youtube','facebook'),B=('instagram','tiktok'))
for v in 'AB':
    O=f'{FILA}/2027-01-08_S{v}'; os.makedirs(O,exist_ok=True); u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo='Por que esse dentista levava uma banda?',descricao=DESC,comentario_fixado='Você já ouviu "não vai doer nada" e doeu? Conta aqui 🦷',hashtags=H,horario=HO,duracao_s=24.9,estilo='pipopop',estilo_nota='palco de rua, alicate no dente, cortina que abre com a banda e troca de nome, desenho próprio',faixa_en_motivo='short autoral, sem longo ligado',melhoria_aplicada='Padrão de abertura encrenca (docs/diretor/modelo_receita/PADRAO.md). Receita Susto: som forte, tensão e arranque da cortina aos 1,9 s; virada "só que" aos 4,4 s; números só escritos; título em pergunta aberta.',upload_hd='upload_hd.mp4',padrao=dict(frase=FR[v],versao=v,itens=ITENS if v=='A' else [i for i in ITENS if i!='frase'],receita='Susto',opcionais=['troca_cena','sem_cenario']+(['com_voce'] if v=='A' else [])),par='2027-01-08_S'+('B' if v=='A' else 'A'),creditos_midia='animação, trilha e efeitos próprios; fonte Montserrat e Alfa Slab One (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None)
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=m['titulo'],falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=FR[v]),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    a=dict(aprovado=None,obs='NÃO AGENDAR antes do ok do Lucas. Sugestão: 08/01 18h03. Versão A no YouTube e no Facebook, versão B no Instagram e no TikTok.')
    for r in('youtube','instagram','facebook'): a[r]=dict(via='pendente_api',horario=HO,video='upload_hd.mp4') if r in RED[v] else dict(status='não publicar',motivo='a outra versão vai nesta rede')
    json.dump(a,open(O+'/agendado.json','w'),ensure_ascii=False,indent=1); json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w'))
    open(O+'/fatos.md','w').write('''# Fatos: o dentista sem dor
| O que o vídeo diz | Fonte, lida em 25/12/2026 |
|---|---|
| Jurava que não doía, no meio da rua | https://www.smithsonianmag.com/history/true-story-Wild-West-outlaws-180960448/ (carroça, plateia, banda) e https://www.amusingplanet.com/2022/07/painless-parker-showman-dentist.html |
| A banda servia para ninguém ouvir o grito | https://en.wikipedia.org/wiki/Painless_Parker e https://www.ripleys.com/stories/painless-parker |
| Batia o pé, e a banda tocava mais alto | https://dentistrytoday.com/?p=101611 e https://www.grunge.com/467538/painless-parker-the-crazy-true-story-of-the-weirdest-dentist-in-history |
| Colar de 357 dentes, dizia ele; balde cheio | Smithsonian, Ripley's e Dentistry Today (os dois estão na Universidade Temple) |
| Acusado de propaganda enganosa, mudou o nome para Painless ("sem dor") em 1915 | https://www.atlasobscura.com/articles/2767 e Smithsonian |

Cuidados: "357, dizia ele", porque a conta é dele. Um site dá a mudança de nome em 1930; Smithsonian e Atlas Obscura dão 1915. O cartaz "ou seu dinheiro de volta" resume a promessa dele de devolver o pagamento se doesse. A Pipo na cadeira é brincadeira.
''')
print('ok')
