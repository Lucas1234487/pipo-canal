# Operação: virada para o inglês e longos no nosso pipeline (07/12)

Base: leitura de kit/, kit2d/, docs/sistema/ e handovers 0021-0032. Nenhuma busca na web (as vozes vêm de docs/pesquisa/14_som_vozes_neurais.md, testadas em 11/2026). Tudo que é "estimativa" está marcado.

## 1. Voz, faixa EN e inversão

**Hoje.** `kit/tts.py WORK [lang]` lê `WORK/roteiro.json` e gera uma fala por linha com edge-tts (`rate`, `pitch`, WordBoundary), corta o silêncio final (`trim`) e grava `timing.json` com início, duração e tempo por palavra. A legenda karaokê do `kit/compose.py` e a decupagem usam esses tempos. Vozes PT: ThalitaMultilingual (leve, +6%/+2Hz) e AntonioNeural (sério, +4%/-2Hz). O `tts.py` já aceita `lang`: `python3 tts.py WORK en` lê `roteiro_en.json` e grava `aud_en/` e `timing_en.json`. A opção `align_to_pt` alinha a fala EN com o timing PT.

**Faixa EN atual.** `kit/faixa_en.py` pega `roteiro_en.json` (uma fala EN por fala PT, mesma ordem) e coloca cada fala no mesmo instante da PT. Se a fala EN não cabe na janela, acelera até 1,3x com atempo. Remixa o fundo (modo "refeito" a partir do events.json, ou "residuo" tirando a voz PT do upload.mp4). O guardrail `faixa_en` em `kit/guardrails.py` (~L297) exige `faixa_en.mp3` nos vídeos de 06/12 em diante.

**Inverter.** O código é quase simétrico, e a inversão é mais fácil do que parece:
- O roteiro mestre passa a ser `roteiro.json` em EN (voz en-US). O `tts.py` já gera o timing mestre a partir dele.
- A faixa PT vira `roteiro_pt.json` (localizado, não traduzido), gerado por `faixa_en.py` com os papéis trocados. É preciso parametrizar três coisas nele: o nome do arquivo de saída (`faixa_en.mp3` para `faixa_<lang>.mp3`), a voz padrão e o teto do atempo. Estimativa: meio dia de trabalho.
- O PT é o idioma que costuma ser mais longo (ver timing abaixo). A faixa secundária deve ser a PT, que precisa de janelas folgadas. O teto de 1,3x pode estourar com frequência. Solução: o roteirista EN escreve com folga de ~15% por fala, ou a faixa PT usa fala mais curta (localização livre) em vez de acelerar.
- Trocar a atribuição de idioma no YouTube: áudio original = English, faixa adicional = Português (Studio > Idiomas, receita em G5_publicacao.md).

**Vozes en-US do mesmo motor** (docs/pesquisa/14, linhas 12-15 e 60-68):
- Masculinas: `en-US-AndrewMultilingualNeural` (narrador de documentário, a recomendada para o canal sério); `en-US-BrianMultilingualNeural` (casual, mais leve); `en-US-ChristopherNeural` (clássica, testada só como base); `en-GB-RyanNeural` (a mais expressiva medida, mas é britânica; para público EUA é um tempero, não padrão).
- Femininas: `en-US-EmmaMultilingualNeural` (leve, +10%/+3Hz, é a atual da faixa EN) e `en-US-AvaMultilingualNeural`; `en-US-AnaNeural` (infantil, serve de terceiro personagem).
- Não verificado agora: Jenny e Aria (clássicas en-US, muito usadas e por isso "vozes de Shorts"; a mesma lógica que descartou AntonioNeural). Recomendação: Pipo continua com a voz leve (Emma ou Ava) e narrador de longo com Andrew; Ava é a candidata a testar contra Emma no ouvido.
- Limites do edge-tts (doc 14, L132): sem SSML, só rate/pitch/volume. Para longos de 10 min a pausa entre falas (`pause`) e a variação de ritmo por bloco são a ferramenta de expressão. Risco de monetização: a política de conteúdo inautêntico pesa mais em voz sintética repetida; a doc 14 já aponta o Azure F0 (mesmas vozes, SSML, uso comercial) antes de monetizar em 01/02/2027.

**Timing.** Estimativa de terceiros, não medida aqui: inglês falado soa ~15 a 20% mais rápido em palavras por segundo, mas o português tem mais sílabas por ideia (PT tende a ser 15 a 25% mais longo em texto para o mesmo conteúdo). Efeito líquido: a fala EN do mesmo conteúdo costuma durar menos que a PT. Medimos hoje ~2,7 palavras/s em PT com rate +10% (gancho.py, `MAX_PALAVRAS_CM = 62` para 18-26 s). Em EN, prever ~2,5 a 3 palavras/s, o que muda os tetos: 1ª frase de 12 palavras PT vira talvez 9 a 10 em EN. Calibrar medindo 3 vídeos reais antes de fixar. A decupagem (`kit/decupagem.py`) lê `timing.json` e cobre o vídeo sem buraco (tolerância 0,06 s): se o timing mestre vem do EN, nada quebra, só os números das espinhas (`docs/sistema/roteiro/espinha_20s.md` e `espinha_60s.md`, contagens de palavras) precisam ser recalibrados.

## 2. Texto na tela e 2 renders

**Onde há texto.** (a) Legenda karaokê: `kit/compose.py` (fonte `kit/Fredoka-700.ttf`, 84 px, 1080x1920, 30 fps), alimentada pelo `timing.json`; é automática, vem das palavras da fala e portanto troca de idioma sozinha ao trocar o timing. (b) Pílulas/cartelas e elementos de `cenas.json` no `kit2d/render2d.py` (1089 linhas) e nos módulos de cenário/meme (`kit2d/memes.py`, `midas.py`, `predio_h.py` etc.): campos `texto`, `texto_a`, `texto_b`, `total`, `nome` dentro dos elementos (lista em `contrato_roteiro._textos_tela`). Texto de tela hoje está dentro de cada `cenas.json` e de scripts por episódio (`ep_*.py`, `gen_cenas.py` do produtor).

**Estratégia mínima de retrabalho.**
1. Uma regra: nenhum literal de texto no código do episódio. Todo texto de tela passa por chave: `"texto": {"en": "...", "pt": "..."}` ou `"@k12"` apontando a `textos.json` (`{k12: {en, pt}}`). O `render2d` resolve com `PIPO_LANG` (variável de ambiente, como já há `PIPO_ESTILO`).
2. O validador `m.valida()` dos moldes `kit2d/moldes/C|M|H.py` confere que toda chave tem as duas línguas e mede a largura do texto nos dois (PT é mais longo; o texto de tela precisa caber na zona segura nos dois).
3. Dois renders: o frame da animação é igual (mesmos cenários e Pipo); só o texto muda. O pipeline hoje renderiza quadros em PNG, depois `compose.py` sobrepõe legenda/pílulas. Se as pílulas de texto saem só no compose, o render pesado dos quadros (Blender/render2d) roda uma vez e o compose roda 2 vezes (PT e EN); se parte do texto é desenhado no quadro (memes, balões, infográficos), o render2d precisa de 2 passadas só nas cenas com texto. Medir antes de decidir: compose leva ~3,5 min e render2d ~3 min para 80 s (O4, 28/11).
4. Hashtags, título e descrição: `meta.json` já tem `descricao_en`; adicionar `titulo_en`, `hashtags_en` e `texto_por_rede` (`docs/sistema/roteiro/textos_por_rede.md`). O mesmo arquivo trata IG/FB com texto próprio.
5. Atenção ao formato: tudo hoje é vertical 1080x1920. Longo no YouTube precisa de decisão: horizontal 16:9 (re-enquadrar todos os cenários do kit2d, projeto grande, estimativa de dias) ou longo vertical (barato, mas YouTube mostra faixa preta na TV/desktop e perde alcance). Compilado de shorts verticais: fica vertical de propósito (público de Shorts feed), mas isso é pergunta para o Lucas.

## 3. Custo de um longo

**Números medidos (handovers 0021-0032, cadernos O4/Diretor).** Um short de produção completa: roteirista Opus 73 a 117k tokens, produtor Sonnet 167 a 266k (teto de 150k estourado em quase todos), correção Sonnet 127 a 171k, QA-Claude 80 a 116k. Soma por short: ~450 a 650k tokens (o C de 05/12 sozinho gastou ~515k). Lote de 5 vídeos em 06/12: ~2 milhões. Render: 80 s de vídeo levam ~3 min no render2d e ~3,5 min no compose (~6,5 min no total, ~5 s por segundo de vídeo, a CPU da nuvem).

**Longo original de 8 a 12 min (480 a 720 s), estimativa (extrapolação, não medida).**
- Roteirista Opus: núcleo mais espinha mais capítulos e decupagem de ~8 vezes o tamanho do short de 60 s: ~250 a 400k (sobe superlinear, a decupagem JSON cresce com os trechos). Mais a pesquisa de gênero e o juiz.
- Produtor Sonnet: a decupagem de ~8 min tem ~120 a 200 trechos contra ~15 do H de 60 s. Se o produtor gerar cenas do zero, 1,5 a 3 milhões de tokens, e o teto de contexto exige dividir em capítulos (1 produtor por bloco de ~90 s). Só é viável se o molde cobrir cenas repetíveis (lição de 03/12: "molde H reaproveitável antes de outro elenco novo").
- QA: ~100k por rodada, 2 a 3 rodadas por capítulo: ~400k.
- Render: 480 a 720 s x ~5 s/s = 40 a 60 min sequenciais; com `render_par.py` (J blocos) e `compose` em blocos, 15 a 25 min em 4 núcleos. Cabe numa sessão de nuvem em background (nohup), nunca em foreground (timeout).
- Total estimado: 3 a 5 milhões de tokens por longo original, ou 6 a 10 vezes um short (~0,5 milhão). Dado o canal já estourar 5 h com 3 shorts/dia, 3 longos por semana originais de zero não cabem no orçamento atual.

**Compilado costurado (blocos de shorts existentes + pontes novas da Pipo).**
- Os blocos já têm vídeo, timing e áudio prontos: custo de render = concatenação (ffmpeg, minutos, não horas). Em EN, só serve se os shorts já nasceram EN, ou então tira a faixa PT dos blocos, o que quebra a regra "tudo em inglês" (eles têm fala PT e legenda PT). Compilados de shorts PT hoje não servem ao canal EN; entram só no canal/rede PT.
- Pontes novas da Pipo: ~10 a 15 s cada, 8 a 12 pontes: ~2 min de vídeo novo no total, custo ~1 a 1,5 short (~0,5 a 0,8 milhão), mais o roteirista da narrativa-ponte e a regra de valor agregado (política de conteúdo inautêntico, 00_contexto.md).
- Total estimado: 0,8 a 1,2 milhão de tokens por compilado (1,5 a 2,5 vezes um short) e ~10 min de render dos trechos novos. É o formato de menor custo; o risco é de política, não de preço.

## 4. O que é específico de português e precisa virar parametrizado

| Arquivo | O que é PT | O que fazer |
|---|---|---|
| `kit/gancho.py` | `PROIBIDO_INICIO` ("você sabia", "fala galera"), `SEGUNDA` (você/seu/sua), `VIRADA` (não, só que, mas), `ABSTRATO` (R$, "dia 5", dias da semana), `FECHO_MORTO`, `MAX_PALAVRAS=12`, `MAX_PALAVRAS_CM=62` | dicionário `REGRAS[lang]`; EN: "you/your", "but/not/never", "did you know", "hey guys", "$"; recalibrar tetos de palavras |
| `kit/contrato_roteiro.py` | `PROIBIDO` regex de verbos de pedido PT (comenta, curte, manda pra, segue a pipo...), `TOP22` e `GENEROS` brasileiros (familia-brasileira, vida-adulta-clt, regionalismo, comida-brasileira, nostalgia-br, alerta-de-golpe) | regex por idioma (EN: comment, subscribe, share, like, tag, follow, smash); lista de gêneros para os EUA e para longos (a competição top 22 de longos que o Lucas pediu) |
| `kit/guardrails.py` | temas proibidos (palavra sem acento), `LIMITES` título 50/60 chars, 3 a 5 hashtags, `#PipoPop` obrigatória, `quadro1` texto de conflito (3+ palavras), checagens de `descricao_en` como segunda língua | `meta["lang_principal"]`; checar `titulo`/`hashtags` no idioma principal e o outro como adicional; revisar a lista de temas proibidos nos dois idiomas (palavrão e tema sensível EN) |
| `kit/decupagem.py` e `docs/sistema/roteiro/decupagem.md` | pouco: a validação é por tempo e âncoras de palavra (`linha1`), logo agnóstica; âncoras dependem do timing do idioma mestre | garantir que o timing mestre e a decupagem sejam do mesmo idioma; a faixa secundária não tem decupagem |
| `kit/tts.py`, `faixa_en.py` | nomes de arquivo `roteiro_en`/`faixa_en`, vozes padrão PT | parâmetro `--lang` e `--mestre`; voz por idioma e por personagem em `vozes.json` |
| `kit/dados.py` | colunas de vídeo (pilar, gênero) sem idioma; `videos.jsonl` e `posts.jsonl` por rede | colunas `lang_audio`, `lang_texto`, `canal`; métricas EN e PT não se misturam na análise |
| `kit/qa_check.py` | já aceita `[pt\|en]` | usar nos dois renders |
| `docs/sistema/roteiro/` (núcleo, espinhas, cartões, textos_por_rede, juiz) | exemplos, humor e referências brasileiras; "Manda pra quem..." | reescrever cartões de gênero para EN/EUA (humor americano, referências); o juiz precisa de rubrica por mercado |
| `docs/sistema/specs/G2, G5` | roteiro PT mestre, EN depois; publicação em 3 redes | EN mestre, rotas IG/FB com render PT; Metricool/Buffer precisam apontar o vídeo certo por rede |

## Resumo operacional
1. Inverter idiomas é barato (código já bilíngue); a parte cara é re-especificar gêneros, humor e guardrails para os EUA.
2. Longo original de zero custa 6 a 10 shorts; compilado costurado 1,5 a 2,5; compilado só serve ao EN se os blocos nascerem em EN.
3. Pergunta bloqueante para o Lucas: formato do longo (horizontal 16:9 ou vertical).
4. Primeiro passo prático: `PIPO_LANG` + `textos.json` + `faixa_<lang>`; depois piloto de 3 shorts EN medindo palavras por segundo antes de recalibrar tetos.
