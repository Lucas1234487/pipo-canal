# Compilado costurado de domingo (item 3 do A FAZER dos longos, parte 1)

Projeto de 07/12. Base: `README.md` desta pasta, `espinha_longo.md` (ELK), `nucleo_longo.md`, `juiz_longo.md` (item 18), `02_sonnet_compilados_politicas.md` e `05_sonnet_operacao_pipeline.md` §3.

## Política (o que decide tudo)
Página oficial de monetização do YPP, https://support.google.com/youtube/answer/1311392 (lida em 07/12/2026):
- Reaproveitamento só é aceito "if viewers can tell that there's a meaningful difference between the original video and your video"; exemplo aceito: "Edited footage from other creators where you add a storyline and commentary".
- Não aceito: "Clips of moments from your favorite show edited together with little or no narrative" e "Short videos you compiled from other social media websites".
- "Generic or repetitive": "your channel shouldn't have content that appears to be produced using a template"; não aceito "AI-generated content made with generic or unoriginal templates" que dê "the impression of mass production". Aceito: "Same intro and outro for your videos, but the bulk of your content is different".
- A política "repetitious content" foi renomeada "inauthentic content" em 15/07/2025; em jul/2026 o YouTube detalhou exemplos como personagens "in the same situation over and over again with the same outcome" e "stitched-together, unrelated AI clips that lack a clear narrative arc" (https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/; confirmar na página oficial antes de citar em público).
- A punição é no canal inteiro (pesquisa 02 §1). Leitura para o compilado: o que conta como "diferença significativa" é **narrativa nova (fio condutor + loop grande), pontes com fato novo, ordem com razão editorial e capítulos**. Os shorts reaproveitados são nossos, mas a regra vale "even if you have permission".
- Formato: vídeo vertical com mais de 3 min não é Short (o limite de Short é 3 min desde 15/10/2024), então o compilado entra como vídeo comum, com mid-roll a partir de 8 min (https://support.google.com/youtube/answer/6175006).

## Decisão
1. **Matéria-prima:** só shorts que nasceram em EN (`timing.json` com `"lang": "en"`), publicados, do MESMO tema; **mínimo de 8** (ELK). Sem o mínimo, domingo fica só com shorts.
2. **Corte de cada short (sem loop e sem pedido final):** o fim útil do short é o **início da frase-ponte do loop** (`roteiro.json` → `loop[0]`, achada palavra por palavra na última fala do `timing.json`) ou `total - 1,5 s` (o gesto/pedido F3), o que vier antes, menos 0,1 s. Começo: 0 (o quadro 0 do short é o gancho). Se a última fala que sobra não fecha sozinha, a ponte seguinte reescreve o fim (a ponte começa terminando a ideia).
3. **Material novo (≥ ~2 min em 10 min, alvo 25 a 30%):** abertura nova de ~30 s (cena nova, Pipo no cenário do tema, narrador com fio condutor e loop grande), **pontes de 10 a 20 s** (Pipo + 1 fato novo que liga o bloco que terminou ao próximo), cartão de capítulo a cada 2-3 blocos, payoff + tela final de ~45 s. Nenhuma ponte é reaproveitada de outro compilado.
4. **Ordem:** forte logo depois da abertura (segura a Intro de 30 s); o mais forte no penúltimo bloco (ápice); shorts com mesma situação e mesmo desfecho nunca juntos (LC7). Força = retenção/APV de `dados/metricas.jsonl`.
5. **Fonte de vídeo:** o `final_en.mp4` 1080x1920 do short (não o `upload.mp4` de 720p/3,8 MB). Se não existir mais, o `compose.py` refaz a partir dos quadros na nuvem.
6. **Repetição entre compilados:** um short entra em no máximo 1 compilado a cada 8 semanas; a estrutura varia (abertura, tipo de ápice, gênero do cartão: `long-quiz`, `america-road-trip`, `every-x-explained`, `most-extreme-animals`...).

## Passos
1. **Recorte (Diretor):** `kit/compilado.py candidatos --tema <slug>` (novo) lista os shorts EN do tema com retenção e se já entraram em compilado (a base precisa de `lang_audio` e `tema` em `dados/videos.jsonl`, pesquisa 05 §4).
2. **Roteiro (roteirista, ELK):** `roteiro.json` com `contrato_longo` (`tipo: "comp"`) e só as falas NOVAS (abertura, pontes, payoff). Juiz de longo (item 18 conta o material novo).
3. **Decupagem:** `capitulos.json` (`tipo: "comp"`, vertical) + `decupagem_capNN.json` em que cada short entra como trecho `{"id": "C2T3", "inicio", "fim", "bloco_short": "<pasta do short>", "corte": [a, b]}` e as pontes como trechos normais. **Já validado** por `kit/decupagem.py` (o corte tem que ter a duração do trecho; capítulos colados; 8 a 12 min; 4 a 6 capítulos).
4. **Cortes dos shorts:** `kit/compilado.py cortes WORK` calcula `corte` de cada short pela regra do item 2 da decisão e grava na decupagem (o roteirista só confere).
5. **Render das peças novas** (kit2d vertical, como um short): abertura, pontes, cartões, payoff; `tts.py` só das falas novas.
6. **Montagem:** `kit/compilado.py monta WORK`: cada bloco recortado com ffmpeg (`-ss a -to b`, re-encode igual ao das peças novas: 1080x1920, 30 fps, AAC 48 kHz), fade de áudio de 0,15 s nas emendas, loudness -14 LUFS por peça, lista de concatenação na ordem da decupagem, trilha de fundo só nas pontes.
7. **Descrição:** timestamps dos capítulos se `capitulos_ligados` (o `capitulos.json` já tem `titulo`/`inicio`), lista dos shorts usados com link e "Related video" de cada short para o compilado.
8. **QA e publicação:** QA-Claude + Gemini como nos longos; domingo 11:00 (grade em `kit/guardrails.py`, `LONGOS`).

## Arquivos a mudar
- `kit/compilado.py` (novo: `candidatos`, `cortes`, `monta`), com teste em `kit/testes/` (o cálculo do corte e a lista de concatenação são testáveis sem ffmpeg).
- `kit/dados.py`: colunas `lang_audio`, `tema`, `compilados` (em quais compilados o short entrou).
- `kit/decupagem.py`: **feito** (`bloco_short` + `corte`); falta um aviso de "material novo < 20%" (soma dos trechos sem `bloco_short` / duração).
- `kit/guardrails.py`: checagem do compilado (≥ 8 blocos, nenhum short repetido em 8 semanas) quando entrar o item 5.

## Riscos
- **Monetização do canal inteiro** se a costura for só "next up": o juiz reprova ponte sem fato novo; o Lucas revê os 2 primeiros.
- Trilhas diferentes de short para short: emenda brusca. Mitigação: fade nas emendas e trilha da ponte por baixo da entrada do bloco.
- Legenda queimada no short é a do short (mesmo estilo): ok no vertical; as pontes usam a mesma legenda.
- Shorts PT antigos não servem (fala e legenda PT); o 1º compilado depende de existirem 8 shorts EN do mesmo tema.
- "Made for kids": compilado de mascote animada lido como infantil (pesquisa 02 §2); o tom documentário (LT3) vale aqui também.
- Corte no meio de uma palavra ou de um som: cortar em fronteira de palavra do `timing.json` e checar o último 0,3 s.

## Custo estimado
0,8 a 1,2 M tokens por compilado (roteiro das falas novas + 1 produtor para as peças novas + QA), ~2 a 2,5 min de vídeo novo (~12 min de render na nuvem) e alguns minutos de ffmpeg para recortar e concatenar. Desenvolvimento do `kit/compilado.py`: ~0,5 dia (~0,4 M tokens).
