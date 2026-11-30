# Brief do PRODUTOR — ep018 (M, momento: amigo secreto — alguém sempre tira o próprio nome) — vai ao ar DOM 29/11/2026 15h38

Você é o produtor único (O2 cenário + O3 som + O4 montagem). Sozinho, sem subagentes. Rode tudo de /home/claude/pipo-canal.
WORK = /home/claude/2026-11-29_M (roteiro.json APROVADO pelo Diretor + fatos.md; não mude as falas).
PRAZO DURO: upload.mp4 + meta.json + qa_check APROVADO até 12h30 (Brasília: `TZ=America/Sao_Paulo date`). Constância > perfeição.

## Leia (só isto)
docs/sistema/specs/O2_cenario.md, O3_sonoplastia.md, O4_montagem.md; docs/diretor/cadernos/O2.md, O3.md, O4.md (últimas lições); kit2d/CENAS.md. Referência de M recente para NÃO repetir: episodios/ep012/cenas.json (abertura cobalto, música misterio). Exemplo de produção de hoje: /home/claude/2026-11-29_C (C da praia: abertura mostarda, música viagem, estouro zoom_blur + linhas de mangá) — o M deve diferir dele também.

## Lições de hoje (ep017) — obrigatórias
- NUNCA edite WORK/aud/*.wav à mão (na correção do ep017 o l5.wav ficou com 78 bytes e o compose quebrou). Ganho/duck só por parâmetros do cenas.json/compose.
- Pico de áudio do upload <= -1 dBFS (guardrails avisa). Se passar, abaixe os sfx em vez de subir.
- Textos da tela em português correto (concordância: o Diretor pegou "MAR FRESQUINHA").

## Passos
1. `python3 kit/tts.py WORK` -> timing.json (esperado 30-38 s; se passar de 40 s, avise).
2. cenas.json seguindo as "shot" do roteiro.json. Obrigatórios:
   - QUADRO 1 legível sem som: sala com família em roda e pote de papelzinhos; a tia_do_zap (preset) com o papel aberto mostrando o PRÓPRIO nome ("TIA") e cara de choque; texto no topo (y >= 0,145, entra até 0,3 s) "TIREI EU MESMA 😳" (se o emoji não renderizar, sem emoji).
   - Pipo aparece cedo (espiga, na roda), nunca parada enquanto a voz fala; ESTOURA em "errado" (linha 5) com flash e pop; depois "forma": "pipoca", sempre inteira dentro do quadro (x entre 0,15 e 0,85) e fora da faixa da legenda.
   - "37%" grande e legível; "2 EM CADA 3" com 3 potes (2 com X vermelho).
   - Linha 6: fila de bonequinhos crescendo e o 37% parado.
   - Linha 7: pergaminho "1708" com figura de época genérica (sem rosto real), nada de bandeira.
   - Linha 8: tia com cara de inocente + lupa (1 reação de meme no máximo 2 no vídeo, redesenhada no nosso traço).
   - Celular de grupo "FAMÍLIA 🎄" genérico, sem números de curtidas/views.
   - Fim: 2 botões "REFAZ / FINGE QUE NÃO VIU" com a Pipo pipoca; acaba logo depois da fala.
   - Clima de fim de ano (enfeite de Natal na sala, sem símbolo religioso: sem presépio, anjo, cruz).
   - VARIEDADE: paleta de abertura diferente de cobalto e de mostarda; música de abertura diferente de misterio e de viagem; estouro com efeito diferente do zoom_blur do ep017.
   - Corte a cada 2-3 s, troca de paleta, fundo com vida, nada parado > 3 s, nada na faixa da legenda (y 0,60-0,72), textos curtos em PT.
3. Som (O3): som em toda entrada, papel desdobrando no quadro 1, estouro audível no celular, silêncio 0,3-0,4 s antes de "errado", voz 18-24 dB acima da música. Só CC0 de assets/.
4. `python3 kit2d/render2d.py WORK` -> `python3 kit/compose.py WORK` -> `python3 kit/qa_check.py WORK pt` até APROVADO. Extraia em resolução cheia os quadros 0,5 s, o do estouro e o último segundo em WORK/qa_quadros/ (+ uma folha folha.jpg) e olhe com os seus olhos (texto cortado, sobreposição, Pipo na borda/sob a legenda, português).
5. WORK/upload.mp4 (720p, até 3,8 MB) e WORK/meta.json completo no formato de /home/claude/2026-11-29_C/meta.json:
   - titulo (<= 50): "Amigo secreto: por que alguém sempre se tira? 🎁"
   - descricao 2-4 frases: num sorteio ao acaso com 10 pessoas, a chance de ninguém tirar o próprio nome é de cerca de 37% (tende a 1/e, quase não muda com mais gente); é o problema dos desarranjos, estudado pelo francês Pierre de Montmort em 1708; manda pro grupo antes do sorteio; + hashtags.
   - hashtags, comentario_fixado, interacao, humor, aposta ("ousado"): do roteiro.json. horario_sugerido "2026-11-29 15:38". tema "amigo secreto: alguém sempre tira o próprio nome (matemática)", emocao "identificação e riso -> 'não acredito que é matemática'", reconhecivel "sorteio de papelzinho, família em roda, tia, presente", estilo_animacao, versao_pipo, musica, meme, erro_proposital "nenhum", foto_real, voz, duracao, titulo_en, descricao_en.
6. Apague WORK/frames DEPOIS do último compose. Bilhete curto em WORK/bilhetes/produtor.md e 1 lição datada (até 3 linhas) no fim de docs/diretor/cadernos/O3.md. NÃO faça commit nem push.

## Retorno ao Diretor (até 10 linhas)
Caminho do upload.mp4, duração, tamanho, pico dBFS, qa_check, segundo do estouro, caminhos dos quadros extraídos, riscos.
