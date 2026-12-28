# meta, roteiro, fatos e agenda do short de Cuba (so uma versao, as quatro redes)
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); TM=json.load(open('/tmp/cuba/timing.json')); H=['#PipoPop','#Cuba','#Trump','#Liberdade','#Atualidades']; HO='2026-12-28T10:30:00-03:00'; T='Trump atacou Cuba. De que lado você está?'
DESC='''Na madrugada de 28/12/2026, caças dos Estados Unidos atacaram uma instalação militar e um estaleiro no porto de Havana. Este vídeo conta o contexto em 1 minuto e separa duas coisas: a discussão sobre o ataque e o direito do povo cubano de ser livre.

O que cada lado diz: Trump afirma que destruiu drones e mísseis e que não houve tropa em terra. O governo cubano nega ter armas para atacar os Estados Unidos, chama o ataque de criminoso e fala em uma pessoa ferida. Parlamentares dos dois partidos americanos já cobravam a autorização do Congresso. Em Miami, exilados cubanos comemoraram.

Informações da manhã de 28/12/2026. O botão, a cadeira, os megafones e as velas são alegoria.

Fontes: Reuters, ABC News, Diário de Notícias, Exame, Brasil de Fato, Correio Braziliense, Prisoners Defenders, Freedom House e ONEI.
Animação original do canal.

'''+' '.join(H)
u=P0+'/upload.mp4'
m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo=T,descricao=DESC,comentario_fixado='De que lado você está? Do ataque, contra o ataque ou do povo cubano? 🕯️',hashtags=H,horario=HO,duracao_s=60.55,estilo='pipopop',estilo_nota='Alegoria do escuro e da vela: dedo no botão, janela que treme, cadeira que só troca de quepe, balão atrás da grade, velas acendendo; a Pipo fecha com a pergunta',faixa_en_motivo='notícia do dia, sem longo ligado',melhoria_aplicada='Receita dos testes: fala aos 0,1 s, dedo parado sobre o botão, pancada aos 1,1 s, clarão aos 1,7 s, virada no "só que", número só escrito, cena nova a cada 3 s, 60 s.',upload_hd='upload_hd.mp4',padrao=dict(frase='POV: um botão separa um povo de uma ditadura. Será mesmo?',versao='A',itens=['som','meme','conflito','para_anda','prestes','frase','fala_logo'],receita='Susto',opcionais=['troca_cena','sem_cenario']),creditos_midia='animação, trilha e efeitos próprios; contornos do mapa: Natural Earth (domínio público); fonte Montserrat (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None,horarios={r:HO for r in('youtube','instagram','facebook','tiktok')})
json.dump(m,open(P0+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=T,falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=m['padrao']['frase']),open(P0+'/roteiro.json','w'),ensure_ascii=False,indent=1)
if not os.path.exists(P0+'/agendado.json'): json.dump(dict(aprovado=None,obs='PC ANTIGO: NÃO PUBLICAR NEM AGENDAR. Vídeo extra de notícia; quem publica é a sessão da nuvem, assim que o Lucas aprovar. Evita sair duas vezes.',**{r:dict(via='nuvem',status='esperando ok do Lucas') for r in('youtube','instagram','facebook','tiktok')}),open(P0+'/agendado.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(P0+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(P0+'/som_pipo.json','w'))
open(P0+'/fatos.md','w').write('''# Fatos: o ataque a Cuba (lidos em 28/12/2026, entre 9h15 e 10h)

| O que o vídeo diz | Onde está |
|---|---|
| Caças americanos atacaram o porto de Havana na madrugada de 28/12 | Reuters (via Investing.com): aviões bombardearam instalações militares em Havana na madrugada de segunda; Exame: F-35, segundo o secretário de Defesa; Brasil de Fato: explosões por volta das 2h |
| Pelo ar, sem tropa em terra | Trump ao New York Times, no Diário de Notícias |
| 1 ferido, segundo o governo cubano | Díaz-Canel no X: ABC News, Local 10, Brasil de Fato |
| Em 59 a revolução derrubou um ditador e ficou na cadeira | PBS: a revolução derrubou o ditador Batista em 1959 |
| Um partido só, os outros proibidos | Freedom House 2026 (Estado comunista de partido único, 9 de 100, não livre); Departamento de Estado dos EUA: o Partido Comunista é o único legal |
| Quem reclama na rua pode acabar preso | Prisoners Defenders, relatório de 09/12: cinco novos casos por protestos em Granma e Holguín; Freedom House: zero em liberdade de reunião |
| 1.360 presos políticos | Prisoners Defenders, fim de novembro de 2026 (EFE, Infobae). As contagens variam entre as ONGs, por isso o vídeo diz "uma ONG" |
| Mais de um milhão saiu desde 2021 | Diario de Cuba; estudo na The Lancet Regional Health citado pela Infobae (1,25 milhão entre 2021 e 2023); ONEI |
| Os EUA barraram o petróleo este ano | Exame; Diário de Notícias: bloqueio petrolífero desde janeiro |
| A luz já faltava e some por até 20 horas | Estado de Minas (nov/2026) e Noticias SIN (27/12): até 20 horas; os apagões totais vêm desde 2024 |
| Trump: drones e mísseis. Cuba: mentira | ABC News, Reuters |
| Festa em Miami | WESH, Local 10, Latin Times |
| Gente dos dois partidos avisou sobre o Congresso | Yahoo/HuffPost, Diário de Notícias, Al Jazeera (27/12) |

Links lidos: https://www.dn.pt/internacional/eua-lanam-ataque-de-preciso-contra-cuba-anuncia-trump · https://exame.com/mundo/eua-atacam-cuba-veja-a-cronologia-da-pressao-de-trump-sobre-a-ilha-em-2026 · https://abcnews.com/International/live-updates/cuba-strike-live-updates-trump-us-targeted-cuban/?id=139205514 · https://www.prisonersdefenders.org/2026/12/09/el-regimen-cubano-bate-su-record-con-1-360-presos-politicos-mientras-roba-alimentos-y-enseres-de-los-comedores-sociales/ · https://freedomhouse.org/country/cuba/freedom-world/2026 · https://www.wesh.com/article/miami-celebrate-us-launches-strikes-cuba/74801961 · https://diariodecuba.com/cuba/1792841171_69524.html

Cuidados: não foi invasão, foi ataque aéreo; o vídeo e o título não usam "invasão". As autoridades americanas não mostraram prova de ataque iminente vindo de Cuba (ABC News). O número de feridos leva "segundo o governo cubano". O botão, o dedo gigante e a cadeira são alegoria.
Antes de publicar: conferir de novo feridos, mortos e se houve novo ataque.
''')
open(P0+'/producao.md','w').write('''# Como refazer (short de Cuba, 28/12)
voz.py -> som.py -> monta.py -> gera_meta.py. Temporários em /tmp/cuba. Usa gente.py (2027-01-03_LF), greve.py (2027-01-11_SA), comum.py e som_comum.py (2027-01-09_SA).
- gabinete.py: abertura com o botão. cuba.py: peças e cenários. filme.py: tempos (T1 a T14 seguem a voz).
- mapa_caribe.json: Natural Earth, domínio público.
''')
print('ok')
