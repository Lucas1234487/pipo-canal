# meta, roteiro, fatos e agenda do short curto de Cuba (o laco), quatro redes
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); TM=json.load(open('/tmp/cuba2/timing.json')); H=['#PipoPop','#Cuba','#Trump','#Miami','#Liberdade']; HO='2026-12-28T13:40:00-03:00'; T='Liberdade ou laço? Cubanos comemoram em Miami'
DESC='''De que lado você está?

Depois do ataque dos Estados Unidos ao porto de Havana, na madrugada de 28/12/2026, cubanos foram para a rua em Miami com panela, bandeira, buzina e até champanhe. É gente que saiu da ilha para fugir da ditadura. Já o governo cubano chamou o ataque de covarde e fala em uma pessoa ferida.

O laço, a corrente e a tesoura são alegoria.

Fontes: WESH, Local 10, Latin Times, ABC News e Reuters. Informações da manhã de 28/12/2026.
Animação original do canal.

'''+' '.join(H)
u=P0+'/upload.mp4'
m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo=T,descricao=DESC,comentario_fixado='Pra você é liberdade ou é laço? 🕊️🪢',hashtags=H,horario=HO,duracao_s=25.2,estilo='pipopop',estilo_nota='Cuba com pernas foge do laço do Trump com a bola da ditadura no pé; festa em Miami; barco na lua; a corda vira pássaro e vira laço; a Pipo corta os dois',faixa_en_motivo='notícia do dia, sem longo ligado',melhoria_aplicada='Versão curta pedida pelo Lucas: pergunta primeiro, sem contexto, perseguição no primeiro quadro, laço fechando aos 3,9 s.',upload_hd='upload_hd.mp4',padrao=dict(frase='Quando a notícia racha até o grupo da família',versao='A',itens=['som','meme','conflito','para_anda','prestes','frase','fala_logo','ironia'],receita='Briga',opcionais=['troca_cena','com_voce']),creditos_midia='animação, trilha e efeitos próprios; contorno da ilha: Natural Earth (domínio público); fonte Montserrat (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None,horarios={r:HO for r in('youtube','instagram','facebook','tiktok')})
json.dump(m,open(P0+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=T,falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto']) for k,x in TM.items()],frase_na_tela=m['padrao']['frase']),open(P0+'/roteiro.json','w'),ensure_ascii=False,indent=1)
if not os.path.exists(P0+'/agendado.json'): json.dump(dict(aprovado='Lucas, 28/12 10h13: "Ótimo, pode postar também"',obs='PC ANTIGO: NÃO PUBLICAR NEM AGENDAR. Quem publica é a sessão da nuvem, pelo Chrome. Evita sair duas vezes.',**{r:dict(via='nuvem, Chrome',status='pendente',horario=HO) for r in('youtube','instagram','facebook','tiktok')}),open(P0+'/agendado.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(P0+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(P0+'/som_pipo.json','w'))
open(P0+'/fatos.md','w').write('''# Fatos: a festa em Miami (lidos em 28/12/2026, entre 9h15 e 10h)
| O que o vídeo diz | Onde está |
|---|---|
| Em Miami, cubanos foram para a rua comemorar | WESH: https://www.wesh.com/article/miami-celebrate-us-launches-strikes-cuba/74801961 (Restaurante Versailles, Little Havana); Latin Times: https://www.latintimes.com/miami-cuban-exiles-celebrate-trump-havana-strikes-603517 (centenas de pessoas) |
| Panela, bandeira, buzina e champanhe | WESH: bandeiras e panelas; Local 10, citada em https://www.joemygod.com/2026/12/miamis-cuban-community-celebrates-us-strike/: champanhe, buzinas e bandeiras |
| Gente que saiu para fugir da ditadura | Latin Times: entre eles um ex-preso político; Freedom House 2026: Estado de partido único, 9 de 100 |
| O governo de Cuba chamou o ataque de covarde | Díaz-Canel no X: ABC News, tmc.com.br |

Cuidados: a comemoração confirmada é em Miami, não na ilha; o vídeo diz "Em Miami". Nenhuma fala inventada para o Trump. O laço, a bola, o barco, o carro e a tesoura são alegoria.
''')
open(P0+'/producao.md','w').write('''# Como refazer (short do laço, 28/12)
voz.py -> som.py -> monta.py -> gera_meta.py. Temporários em /tmp/cuba2. Usa cuba.py e gabinete.py de `../2026-12-28_SC`.
- laco.py: Cuba com pernas (função `ilha`), Trump correndo (`corredor`), corda, tesoura. filme.py: cenas e tempos.
''')
open(P0+'/qa_claude.md','w').write('''# Conferência: o laço (2026-12-28_SD)
VEREDITO: APROVA (parte técnica); aprovado pelo Lucas às 10h13
- 25,2 s, 1080x1920, 30 quadros por segundo; -14,0 LUFS, pico -1,8 dBFS. Voz de 5 a 18 dB acima do fundo. Som medido, não ouvido.
- Quadros olhados de 0,9 em 0,9 s no vídeo final. Fatos conferidos em 28/12 (fatos.md).
''')
print('ok')
