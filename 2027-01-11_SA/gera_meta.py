# meta, roteiro, fatos e agenda das duas versoes do short da primeira greve
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); TM=json.load(open('/tmp/r11/timing.json')); H=['#PipoPop','#História','#EgitoAntigo','#Curiosidades','#Trabalho']; HO='2027-01-11T18:03:00-03:00'
DESC='''O salário atrasou e a chefia mandou bolinho. Isso já acontecia no tempo dos faraós.

Quem fazia a tumba de Ramsés III recebia em comida. Com 18 dias de atraso, eles largaram tudo, passaram por cinco postos de guarda e sentaram atrás de um templo dizendo que estavam com fome. Vieram 55 bolinhos, contados. Não resolveu: eles foram para outro templo, receberam o mês atrasado e continuaram até cair também o do mês. Está tudo anotado dia a dia num papiro que hoje fica em Turim, na Itália. É a greve mais antiga com registro escrito, por volta de 1157 a.C.

Fontes: Papiro da Greve (Museu Egípcio de Turim), na tradução publicada pela libcom.org; World History Encyclopedia; Guinness World Records.
Animação original do canal.

'''+' '.join(H)
ITENS=['som','meme','conflito','para_anda','prestes','frase','fala_logo','ironia']; FR=dict(A='Quando o salário atrasa e a chefia manda bolinho',B='A primeira greve da história'); RED=dict(A=('youtube','facebook'),B=('instagram','tiktok'))
for v in 'AB':
    O=f'{FILA}/2027-01-11_S{v}'; os.makedirs(O,exist_ok=True); u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo='O que aconteceu quando o faraó atrasou o salário?',descricao=DESC,comentario_fixado='Qual foi a desculpa mais criativa que você já ouviu para salário atrasado? 🧁',hashtags=H,horario=HO,duracao_s=50.55,estilo='pipopop',estilo_nota='Egito em desenho próprio: chefe com bandeja, operários, tumba, templo, tochas; termina no escritório de hoje, na mesma pose do começo',faixa_en_motivo='short autoral, sem longo ligado',melhoria_aplicada='Teste de janeiro, grupo de 55 s (docs/diretor/testes/2027-01_duracao_25x55.md). Fala aos 0,1 s, bandeja que abre aos 2,2 s, número só escrito, uma cena nova a cada 3 s, título em pergunta aberta, fim volta ao começo.',upload_hd='upload_hd.mp4',padrao=dict(frase=FR[v],versao=v,itens=ITENS if v=='A' else [i for i in ITENS if i!='frase'],receita='Susto',opcionais=['troca_cena','sem_cenario','com_voce']),par='2027-01-11_S'+('B' if v=='A' else 'A'),creditos_midia='animação, trilha e efeitos próprios; fonte Montserrat e Alfa Slab One (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None)
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=m['titulo'],falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=FR[v]),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    a=dict(aprovado=None,obs='NÃO AGENDAR antes do ok do Lucas. Sugestão: 11/01 18h03. Versão A no YouTube e no Facebook, versão B no Instagram e no TikTok.')
    for r in('youtube','instagram','facebook'): a[r]=dict(via='pendente_api',horario=HO,video='upload_hd.mp4') if r in RED[v] else dict(status='não publicar',motivo='a outra versão vai nesta rede')
    json.dump(a,open(O+'/agendado.json','w'),ensure_ascii=False,indent=1); json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w'))
    open(O+'/fatos.md','w').write('''# Fatos: a primeira greve da história
Fonte principal: o Papiro da Greve (Museu Egípcio de Turim, Cat. 1880), ano 29 de Ramsés III, na tradução dia a dia de https://libcom.org/article/records-strike-egypt-under-ramses-iii-c1157bce. Segunda fonte: https://www.worldhistory.org/article/1089/the-first-labor-strike-in-history/. Lidas em 26/12/2026.

| O que o vídeo diz | Onde está |
|---|---|
| Quem ficou sem receber fazia a tumba do rei; o salário era comida | trabalhadores da vila de Deir el-Medina; a ração era em sacos de grão (papiro) |
| 18 dias de atraso | dia 10: "18 dias do mês já passaram" (papiro; World History também fala em 18 dias) |
| Largaram tudo, passaram pelos guardas (5 postos) e sentaram atrás de um templo | dia 10: cinco postos de guarda; atrás do templo de Tutmés III (papiro) |
| A chefia mandou voltar; ninguém levantou | dia 10: escriba, capatazes e fiscais pediram; eles passaram o dia ali (papiro) |
| Bolinhos contados: 55 | dia 11: o escriba Pentaweret trouxe 28 + 27 = 55 (papiro). World History também cita os bolinhos |
| Ocuparam outro templo e o atrasado apareceu | dia 12: entraram no templo de Ramsés II; saiu a ração do mês anterior, uns 21 dias depois (papiro) |
| O chefe da polícia falou para pegar a família e ir para o próximo | dia 13: Mentmose sugeriu ir com mulher e filhos ao templo de Seti I (papiro) |
| Pediram cevada para cerveja; veio um jarro | dia 15 ou 16: meio saco de cevada para cada um, pelo visto para cerveja; veio um jarro (papiro) |
| Naquela noite saíram com tochas | mesma noite (papiro) |
| O salário chegou logo depois: 5,5 sacos para cada um | dia 17: capataz 7,5 sacos; 18 homens, 5,5 cada (papiro) |
| A greve mais antiga que alguém anotou; por volta de 1157 a.C. | Guinness World Records ("first recorded strike"); as fontes variam de 1155 a 1159 a.C. |

Cuidados: as fontes discordam sobre o chefe da polícia. World History diz que ele mandou voltar ao trabalho e eles recusaram; o vídeo segue o papiro. Naquela noite do dia 10 eles dormiram na área da tumba, por isso o vídeo diz "ninguém levantou" e não "ninguém voltou". O papiro não conta como tudo terminou, e os atrasos continuaram nos meses seguintes: o vídeo não diz que o problema acabou. Bandeja com tampa, torta na cara, placa "ocupado" e porta são brincadeira.
''')
print('ok')
