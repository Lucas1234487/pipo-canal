# Brief do PRODUTOR — ep017 (C, conhecimento: por que a areia queima o pé e o mar não) — vai ao ar DOM 29/11/2026 11h13

Você é o produtor único (O2 cenário + O3 som + O4 montagem). Sozinho, sem subagentes. Rode tudo de /home/claude/pipo-canal.
WORK = /home/claude/2026-11-29_C (roteiro.json APROVADO pelo Diretor + fatos.md; não mude as falas).
PRAZO DURO: upload.mp4 + meta.json + qa_check APROVADO até 08h30 (Brasília: `TZ=America/Sao_Paulo date`). Constância > perfeição. Se faltar edge-tts ou pycairo: `pip install --break-system-packages edge-tts pycairo`.

## Leia (só isto)
docs/sistema/specs/O2_cenario.md, O3_sonoplastia.md, O4_montagem.md; docs/diretor/cadernos/O2.md, O3.md, O4.md (últimas lições); kit2d/CENAS.md. Referência de C recente para NÃO repetir: episodios/ep016/cenas.json (poeira: paleta de abertura menta, música percussao).

## Passos
1. `python3 kit/tts.py WORK` -> timing.json (esperado 32-40 s; se passar de 42 s, avise).
2. cenas.json seguindo as "shot" do roteiro.json. Obrigatórios:
   - QUADRO 1 legível sem som: praia de sol, pé pulando na areia com fumacinha, termômetro vermelho na areia x azul no mar; texto no topo (y >= 0,145, entra até 0,3 s) "AREIA FRITA. MAR FRESCO. POR QUÊ?" (o guardrails REPROVA se o 1º texto de 3+ palavras não entrar até 0,3 s).
   - Pipo aparece cedo (espiga, na sombra do guarda-sol), nunca parada enquanto a voz fala; ESTOURA em "quatro" (linha 6) com flash e pop; depois "forma": "pipoca", sempre inteira dentro do quadro (x entre 0,15 e 0,85) e fora da faixa da legenda.
   - Barras "areia 1 x água 4" legíveis; "4x MAIS ENERGIA".
   - Corrida grão de areia apressado x gota devagar (linha 7).
   - Chinelo e guarda-sol genéricos, sem marca.
   - Linha "pulando feito pipoca": um humano do elenco pulando na areia e a Pipo pipoca pulando junto.
   - Fim: 3 botões "CORRE / PULA / CHINELO" com a Pipo pipoca; acaba logo depois da fala.
   - VARIEDADE vs ep016: paleta de abertura diferente de menta, música de abertura diferente de percussao, estouro com efeito diferente do ep016.
   - Corte a cada 2-3 s, troca de paleta, fundo com vida (ondas, sol, gaivota), nada parado > 3 s, nada na faixa da legenda (y 0,60-0,72), textos curtos em PT.
3. Som (O3): som em toda entrada, chiado no termômetro, estouro audível no celular, silêncio 0,3-0,4 s antes de "quatro", voz 18-24 dB acima da música. Só CC0 de assets/.
4. `python3 kit2d/render2d.py WORK` -> `python3 kit/compose.py WORK` -> `python3 kit/qa_check.py WORK pt` até APROVADO. Extraia em resolução cheia os quadros 0,5 s, o do estouro e o último segundo em WORK/qa_quadros/ e olhe com os seus olhos (texto cortado, sobreposição, Pipo na borda/sob a legenda).
5. WORK/upload.mp4 (720p, até 3,8 MB) e WORK/meta.json completo no formato de /home/claude/pipo-canal/fila/2026-11-28_H/meta.json (sem os campos de série):
   - titulo (<= 50): "Por que a areia queima e o mar não? 🔥🌊"
   - descricao 2-4 frases: areia seca ao sol pode passar de 50 °C; a água precisa de cerca de quatro vezes mais energia para esquentar um grau (calor específico); areia molhada queima menos; dica: corre pela areia molhada ou vai de chinelo; fontes Scientific American e AccuWeather; + hashtags.
   - hashtags, comentario_fixado, interacao, humor, aposta ("seguro"): do roteiro.json. horario_sugerido "2026-11-29 11:13". tema "por que a areia queima e o mar não", emocao "identificação e riso -> 'ahh, por isso'", reconhecivel "praia, pé queimando na areia, chinelo, mar", estilo_animacao, versao_pipo, musica, meme, erro_proposital "nenhum", foto_real, voz, duracao, titulo_en, descricao_en.
6. Apague WORK/frames DEPOIS do último compose. Bilhete curto em WORK/bilhetes/produtor.md e 1 lição datada (até 3 linhas) no fim de docs/diretor/cadernos/O2.md. NÃO faça commit nem push.

## Retorno ao Diretor (até 10 linhas)
Caminho do upload.mp4, duração, tamanho, qa_check, segundo do estouro, caminhos dos quadros extraídos, riscos.
