# meta, roteiro, fatos e agenda dos dois shorts de terror de Cuba. A (mapa) nesta pasta; B (corredor) em ../2026-12-28_SF
import json,os,hashlib
P0=os.path.dirname(os.path.abspath(__file__)); H=['#PipoPop','#Cuba','#Trump','#Terror','#Atualidades']; HO='2026-12-28T19:50:00-03:00'
CORPO='''

A ilha fica a cerca de 145 km da Flórida. Os Estados Unidos dizem que ela escondia drones de ataque, pelo ar e pelo mar. Cuba nega. Trump divulgou fotos, que a imprensa ainda não conseguiu confirmar.

Blefe ou perigo? Comenta aqui. 👁️

'''
FONTE='''Informações da manhã de 28/12/2026. Fontes: ABC News, CBS News, The Defense Post e IISS.
Animação original do canal.

'''
V=dict(A=dict(pasta=P0,T='E se Cuba sumisse do mapa? 3 alertas',faixa='E se um país inteiro sumisse do mapa?',ab='E se um país inteiro sumisse do mapa? Isso não aconteceu: a cena do mapa é imaginação. Mas o medo desta segunda tem motivo.',D=44.8,redes=['tiktok','instagram'],nota='Trump em silhueta de olhos acesos; Cuba vira brasa num mapa de celular e some; volta; três alertas; bomba; 1962; Pipo de lanterna',rec='E se'),
 B=dict(pasta=os.path.dirname(P0)+'/2026-12-28_SF',T='Quem tem medo de Cuba? 3 alertas',faixa='POV: você é Cuba e são 2 da manhã',ab='São 2 da manhã e tem alguém no corredor. Mas quem tem medo de quem?',D=42.2,redes=['youtube','facebook'],nota='Cuba tremendo na cama, Trump na porta, pancadas, a sombra da ilha na parede; três alertas; bomba; 1962; Pipo de lanterna',rec='POV'))
FATOS='''# Fatos: os dois shorts de terror (lidos em 28/12/2026, entre 10h15 e 10h35)
| O que o vídeo diz | Onde está |
|---|---|
| Ataque às 2 da manhã, no porto de Havana | CBS News, citada por The Defense Post: https://thedefensepost.com/2026/12/28/us-cuba-havana-strike/ |
| 32 bombas, segundo Trump | Trump à Fox News, no ao vivo da ABC News: https://www.abc.net.au/news/2026-12-28/trump-launches-a-precision-strike-against-cuba/107541404 |
| A ilha fica a 145 km dos Estados Unidos | cerca de 90 milhas da Flórida (PortalRBV, 28/12) |
| Os americanos dizem que ela escondia drones de ataque, pelo ar e pelo mar | Hegseth: ABC News (link acima); CiberCuba: https://en.cibercuba.com/noticias/2026-12-28-u1-e74-s27061-nid349327-hegseth-afirma-cazas-f-35-destruyeron-drones-ataque |
| Cinquenta mil soldados em prontidão | IISS 2026, cerca de 50 mil na ativa (revistamercado.do, laverdadnoticias.com); Díaz-Canel disse que as forças estão prontas para o combate (ABC News) |
| Se Cuba reagir, o próximo ataque vai ser muito pior | Trump: "muito mais poderoso e severo" (ABC News) |
| Cuba nega tudo | Díaz-Canel: a ilha não adquiriu nem desenvolveu armas ofensivas contra os EUA (ABC News) |
| Trump mostrou fotos que a imprensa ainda não confirmou | A ABC News escreveu que não conseguiu verificar as imagens de imediato |
| Em 1962, a um passo da guerra nuclear; 13 dias de outubro | crise dos mísseis, 16 a 28/10/1962: JFK Library |

Cuidados: o país sumindo do mapa é imaginação, com "E se" na frase do alto e "isso não aconteceu" na narração. Cada alerta tem dono (segundo os EUA, conta do IISS, fotos divulgadas por Trump). Nenhuma fala inventada para o Trump. "Alerta" é cenário de terror, sem imitar aviso oficial de emergência. Trump e a ilha são desenho próprio, sem foto.
A CBS diz que o ataque foi limitado e que não há outro planejado. Conferir de novo feridos, mortos e novos ataques antes de publicar.
'''
for v,x in V.items():
    O=x['pasta']; os.makedirs(O,exist_ok=True); TM=json.load(open(f'/tmp/cuba3/timing_{v}.json')); u=O+'/upload.mp4'
    m=dict(pilar='S',tipo='situacao',formato_tela='9:16',lang_audio='pt',titulo=x['T'],descricao=x['ab']+CORPO+FONTE+' '.join(H),comentario_fixado='Blefe ou perigo? Responde sem olhar pra trás. 👁️',hashtags=H,horario=HO,duracao_s=x['D'],estilo='pipopop',estilo_nota=x['nota'],faixa_en_motivo='notícia do dia, sem longo ligado',melhoria_aplicada='Duas aberturas para o mesmo corpo, metade das redes em cada (pedido do Lucas).',upload_hd='upload_hd.mp4',padrao=dict(frase=x['faixa'],versao=v,itens=['som','conflito','para_anda','prestes','frase','fala_logo','ironia'],receita=x['rec'],opcionais=['troca_cena','com_voce']),creditos_midia='animação, trilha e efeitos próprios; contorno da ilha: Natural Earth (domínio público); fonte Montserrat (OFL)',upload_sha256=hashlib.sha256(open(u,'rb').read()).hexdigest() if os.path.exists(u) else None,redes=x['redes'],horarios={r:HO for r in x['redes']})
    json.dump(m,open(O+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=x['T'],falas=[dict(id=k,inicio=y['ini'],dur=y['dur'],texto=y['texto']) for k,y in TM.items()],frase_na_tela=x['faixa']),open(O+'/roteiro.json','w'),ensure_ascii=False,indent=1)
    if not os.path.exists(O+'/agendado.json'): json.dump(dict(aprovado=None,obs='PC ANTIGO: NÃO PUBLICAR NEM AGENDAR. Espera o ok do Lucas; quem publica é a sessão da nuvem, pelo Chrome.',**{r:dict(via='nuvem, Chrome',status='espera_ok',horario=HO) for r in x['redes']}),open(O+'/agendado.json','w'),ensure_ascii=False,indent=1)
    json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(O+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w')); open(O+'/fatos.md','w').write(FATOS)
    open(O+'/producao.md','w').write('''# Como refazer (shorts de terror, 28/12)
O código fica em `2026-12-28_SE`: voz.py -> som.py A e som.py B -> monta.py -> gera_meta.py. Temporários em /tmp/cuba3. Usa cuba.py e gabinete.py de `_SC` e laco.py de `_SD`.
- sombra.py: a silhueta de olhos acesos (`sombra`), mapa de celular, ilha que vira brasa, drones, soldados, mísseis. filme.py: `V=A` abre no mapa, `V=B` no corredor; do quadro 311 em diante é igual (a B anda 78 quadros antes).
''')
    open(O+'/qa_claude.md','w').write(f'''# Conferência: terror, versão {v}
VEREDITO: APROVA (parte técnica); espera o ok do Lucas
- {x['D']} s, 1080x1920, 30 quadros por segundo; -14,0 LUFS. Voz 5 a 9 dB acima do fundo nas falas do corpo; na fala do estouro o golpe cai na pausa. Som medido, não ouvido.
- Quadros olhados no vídeo final, cena por cena. Fatos conferidos em 28/12 (fatos.md).
''')
print('ok')
