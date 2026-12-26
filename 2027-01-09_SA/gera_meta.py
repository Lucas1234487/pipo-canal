# meta, roteiro, fatos e agenda das duas versoes do short do caroco
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); TM=json.load(open('/tmp/r09/timing.json')); H=['#PipoPop','#Mãe','#Melancia','#Curiosidades','#MitoOuVerdade']; HO='2027-01-09T18:03:00-03:00'
DESC='''Toda mãe já disse que engolir caroço faz nascer uma árvore na barriga. Quase.

Em 2010, nos Estados Unidos, Ron Sveden, de 75 anos, tossia fazia meses, e os médicos temiam coisa séria. Era uma ervilha que desceu pelo caminho errado e brotou no pulmão dele: um broto de 1,25 cm. Tiraram, ele se recuperou, e os amigos mandaram ervilha em lata. No estômago é bem mais difícil: tem ácido e não tem luz. Caroço de melancia engolido passa direto.

Fontes: AP, NPR e NBC (2010). Caroço grande é outra história: pode engasgar.
Animação original do canal.

'''+' '.join(H)
ITENS=['som','meme','conflito','para_anda','prestes','frase','fala_logo','ironia']; FR=dict(A='Sua mãe: "engoliu o caroço? vai nascer uma árvore aí"',B='Engoliu o caroço'); RED=dict(A=('youtube','facebook'),B=('instagram','tiktok'))
for v in 'AB':
    O=f'{FILA}/2027-01-09_S{v}'; os.makedirs(O,exist_ok=True); u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo='E se você engolir o caroço da melancia?',descricao=DESC,comentario_fixado='O que a sua mãe dizia que ia nascer na sua barriga? 🍉',hashtags=H,horario=HO,duracao_s=25.6,estilo='pipopop',estilo_nota='quintal, árvore na cabeça, raio-x com broto e barriga por dentro, desenho próprio',faixa_en_motivo='short autoral, sem longo ligado',melhoria_aplicada='Padrão de abertura encrenca (docs/diretor/modelo_receita/PADRAO.md). Fala de alguém na tela, virada "só que" aos 4 s, arranque aos 2,3 s, números só escritos, título em pergunta aberta.',upload_hd='upload_hd.mp4',padrao=dict(frase=FR[v],versao=v,itens=ITENS if v=='A' else [i for i in ITENS if i!='frase'],receita='Disseram isso',opcionais=['familia','troca_cena']+(['com_voce'] if v=='A' else [])),par='2027-01-09_S'+('B' if v=='A' else 'A'),creditos_midia='animação, trilha e efeitos próprios; fonte Montserrat (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None)
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=m['titulo'],falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=FR[v]),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    a=dict(aprovado=None,obs='NÃO AGENDAR antes do ok do Lucas. Sugestão: 09/01 18h03. Versão A no YouTube e no Facebook, versão B no Instagram e no TikTok.')
    for r in('youtube','instagram','facebook'): a[r]=dict(via='pendente_api',horario=HO,video='upload_hd.mp4') if r in RED[v] else dict(status='não publicar',motivo='a outra versão vai nesta rede')
    json.dump(a,open(O+'/agendado.json','w'),ensure_ascii=False,indent=1); json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w'))
    open(O+'/fatos.md','w').write('''# Fatos: o caroço engolido
| O que o vídeo diz | Fonte, lida em 25/12/2026 |
|---|---|
| Uma ervilha brotou no pulmão de um homem, nos Estados Unidos, em 2010 | https://www.wbur.org/news/2010/08/12/pea-lung (AP) e https://www.npr.org/transcripts/129148204 |
| Ele tossia fazia meses, e os médicos temiam coisa séria | https://abc30.com/archive/7604485/ (doente havia meses, muita tosse) e WBUR (temiam o pior ao ver a mancha) |
| Broto de 1,25 cm; tiraram, e ele ficou bem | https://www.medicalnewstoday.com/amp/articles/197623 (meia polegada, em recuperação em casa) e WBUR (a saúde voltou) |
| Os amigos mandaram ervilha em lata | NPR |
| Na barriga é mais difícil: ácido e falta de luz | https://redorbit.com/can-a-watermelon-seed-grow-in-your-stomach e https://wonderopolis.org/wonder/will-a-watermelon-grow-in-your-belly-if-you-swallow-a-seed |
| Caroço de melancia passa direto | https://www.sciencetimes.com/articles/47842/20231225/will-watermelon-seed-grow-stomach.htm |

Cuidados: ele aspirou a ervilha, não engoliu para o estômago; por isso "no pulmão". Dizemos "caroço de melancia" porque caroço grande pode engasgar (aviso na descrição). "Coisa séria" no lugar de câncer.
''')
print('ok')
