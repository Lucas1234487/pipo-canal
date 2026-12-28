# meta, roteiro, fatos e agenda do short que responde o comentario, quatro redes
import json,os
P0=os.path.dirname(os.path.abspath(__file__)); TM=json.load(open('/tmp/cuba4/timing.json')); H=['#PipoPop','#Cuba','#Trump','#Venezuela','#APipoResponde']; T='Trump inventou o motivo pra atacar Cuba? A Pipo responde'; HO=os.environ.get('HO') or None
DESC='''Vocês comentaram, a Pipo responde. 🌽🕯️

O motivo que Trump deu: drones de ataque e mísseis em Cuba, a cerca de 145 km da Flórida. Ele mostrou fotos. Especialistas dizem que a prova ainda não basta, e Cuba nega ter essas armas. Na Venezuela a história foi outra: Maduro foi levado para Nova York, acusado de ajudar o tráfico de cocaína, e se diz inocente.

E fraco? O país passa até 20 horas sem luz. O povo vai para a rua mesmo assim.

Concorda com o comentário ou com a Pipo? Manda o próximo.

O comentário é real: tiramos o nome de quem escreveu e cobrimos o palavrão. A grade, a bomba e a pomba são alegoria.
Fontes: CBS News, Al Jazeera, USNI News, The Statesman, NPR e Prisoners Defenders. Informações da tarde de 28/12/2026.
Animação original do canal.

'''+' '.join(H)
m=dict(pilar='S',tipo='resposta a comentário',formato_tela='9:16',lang_audio='pt',titulo=T,descricao=DESC,comentario_fixado='E aí: você fica com o comentário ou com a Pipo? Manda o próximo que a gente responde 🌽',hashtags=H,horario=HO,horarios={r:HO for r in('youtube','instagram','facebook','tiktok')},duracao_s=47.4,estilo='pipopop',estilo_nota='teatrinho de papel recortado: o comentário preso no varal, a Pipo puxa a corda e troca os cenários; bonecos na vara, carimbos, medidor de fato e opinião, velas atrás da grade, a bomba vira pomba',faixa_en_motivo='notícia do dia, sem longo ligado',melhoria_aplicada='Primeiro vídeo que responde um comentário: o texto fica o tempo todo na tela e cada trecho ganha a sua resposta.',upload_hd='upload_hd.mp4',padrao=dict(frase='“O Trump tirou motivo do #%@!”',versao='A',itens=['som','meme','conflito','prestes','frase','fala_logo','ironia'],receita='Fala de alguém entre aspas'),creditos_midia='animação, trilha e efeitos próprios; contornos da ilha e da Flórida: Natural Earth, domínio público')
json.dump(m,open(P0+'/meta.json','w'),ensure_ascii=False,indent=1); json.dump(dict(titulo=T,falas=[dict(id=k,inicio=x['ini'],dur=x['dur'],texto=x['texto'].replace('bolso','[apito]')) for k,x in TM.items()],frase_na_tela=m['padrao']['frase']),open(P0+'/roteiro.json','w'),ensure_ascii=False,indent=1)
if not os.path.exists(P0+'/agendado.json'): json.dump(dict(aprovado=None,obs='PC ANTIGO: NÃO PUBLICAR NEM AGENDAR. Espera o ok do Lucas; quem publica é a sessão da nuvem, pelo Chrome.',**{r:dict(via='nuvem, Chrome',status='espera aprovação',horario=HO) for r in('youtube','instagram','facebook','tiktok')}),open(P0+'/agendado.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(em=0.0,lado_px=113,x=593,y=1,asset='assets/marca/marca_animada_eco.webm'),open(P0+'/marca_eco.json','w')); json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(P0+'/som_pipo.json','w'))
open(P0+'/fatos.md','w').write('''# Fatos: a resposta ao comentário (lidos em 28/12/2026, entre 15h55 e 16h)
| O que o vídeo diz | Onde está |
|---|---|
| O motivo que Trump deu: drones de ataque e mísseis | CBS News, ao vivo: https://www.cbsnews.com/live-updates/cuba-trump-us-military-strikes-havana/ ; USNI News: https://news.usni.org/2026/12/28/u-s-f-35s-strike-cuban-drone-facilities-in-havana-officials-say |
| A 145 km da Flórida | 90 milhas, ABC News e Yahoo/The Daily Beast |
| A prova, até agora, são fotos; especialistas dizem que não basta | Al Jazeera: https://www.aljazeera.com/news/2026/12/28/did-cubas-missiles-drones-really-pose-a-threat-to-the-us ; Clash Report: nenhum analista independente confirmou modelo ou origem |
| Cuba nega | Díaz-Canel: Cuba não tem nem desenvolveu armas ofensivas contra os EUA (CBS News) |
| Levaram Maduro, acusado de ajudar o tráfico de cocaína | NPR: https://npr.org/2026/01/06/nx-s1-5666370/nicolas-maduro-trial-legal-case-prosecution-explainer ; The Statesman, 18/12: https://www.thestatesman.com/world/maduro-asks-us-judge-to-dismiss-drug-and-torture-charges-claiming-he-is-protected-by-sovereign-immunity-1503675798.html |
| Ele nega, "sou inocente" | The Statesman; Time News, sobre a audiência de 17/12 |
| A luz some por até 20 horas | Estado de Minas (nov/2026) e Noticias SIN (27/12) |
| Quem vai para a rua pode ser preso | Prisoners Defenders, relatório de 09/12; Freedom House 2026 |

Cuidados: o motivo é sempre "o que Trump deu", porque não foi confirmado. "Fraco" vale para o país, não para o povo. O nome de quem comentou não aparece, e o palavrão está coberto na tela e no som. A grade, a bomba e a pomba são alegoria.
''')
open(P0+'/producao.md','w').write('''# Como refazer (short que responde um comentário, 28/12)
voz.py -> som.py -> monta.py -> gera_meta.py. Temporários em /tmp/cuba4. Usa os desenhos de `../2026-12-28_SC` e `../2026-12-28_SD`.
- papel.py: o teatrinho (palco, cortina, cartão do comentário, bonecos na vara). Serve para responder outros comentários: troque `TXT` e os cenários.
- filme.py: cenas e tempos. `python3 papel.py folha.jpg` mostra todas as peças.
- som.py cobre o palavrão com um apito, pelo tempo da palavra no timing.json.
''')
open(P0+'/qa_claude.md','w').write('''# Conferência: a Pipo responde (2026-12-28_SG)
VEREDITO: APROVA (parte técnica); falta o ok do Lucas
- 47,4 s, 1080x1920, 30 quadros por segundo; -14,0 LUFS, pico abaixo de -1 dB. Voz de 6 a 12 dB acima do fundo, por fala. Som medido, não ouvido.
- 40 quadros do vídeo final olhados, 12 deles ampliados. Fatos conferidos em 28/12 (fatos.md).
''')
print('ok')
