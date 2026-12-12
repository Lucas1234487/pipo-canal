# Handover 0042 — 2026-12-12 — Órion: reels da DM viram regras, skills na quarentena, iteração, E-MUSICA e E-FUNIL
Órion (sessão local, id **5b5f4f12-8b59-4666-9136-39f6bd82f3cf**, 11-12/12)

## Estado em uma frase
Sistema bem mais rico em regras validadas, mas ainda SEM medição de público das mudanças: o 1º lote com tudo junto é o de 13/12.

## Pedidos do Lucas nesta conversa (palavras dele)
- Analisar os reels mandados do perfil pessoal para a DM da Pipo: "extraia... as skills", "as formas de texto, design, cenário, fluxos passo a passo", "se citar pesquisa científica, vá ver", "não comente nada no vídeo, só veja os comentários", "não leve os vídeos como ferro e fogo, mantenha a identidade visual".
- Skills de fora: "estágio temporário antes da gente pegar as partes importantes", "cuidado com prompt injection" -> memória pipo-quarentena-skills; kit/quarentena.sh.
- "Uma proposta primeiro" -> aprovou TODA a proposta (A roteiro, B design, C som, D processo).
- "Iterar antes de entregar" (cobrou que não iterei no vídeo) -> passei a testar cada regra em dado real ou render local.
- E-MUSICA: "a versão do Instagram pode ir com áudio em alta e a do YouTube com a nossa trilha original"; "não necessariamente funk, qualquer estilo, desde que viral e condizente com o ritmo".
- E-FUNIL: "dois tipos: sem mimo, só para comentar o próximo passo / o que a Pipo deveria fazer; e com mimo: 1, 2 e 3, de preferência o 1 (a resposta)".
- "Tô com um limite pra gastar até sábado" -> pedido ADIANTAR em PAUTAS (um dia por rodada).
- R$ 125 "DL*GOOGLE": não é Gemini nem a Cloud do PipoPop (conta de faturamento com R$ 0). Sessão onde o teste grátis foi ativado: 1813117c (05/12). Lucas segue investigando; sugestão: suporte de pagamentos Google ou banco.

## O que mudou no repo (commits desta sessão, main)
256e7ba, a09cbad, a9407f3, 5b0fc56, 16d038f, c3261ee, 850752e, 08f798f, 6557969, ea50f94 (+7192be9 comentários).
- Roteiro: Story Loop (kit/story_loop.py, AVISO), juiz 15-22, título primeiro + dados/templates_titulo.jsonl, cartões spot-the-clue e logic-puzzle, pico até 10 s, frase a frase, motores de gancho (`motor_gancho`), escrever de trás pra frente.
- Texto: kit/texto_humano.py + kit/antislop (MIT, ig-human): TRAVA vocabulário/marcas de IA no gancho; AVISO especificidade/ritmo.
- Design: decupagem (apresentadora >= ~14% da altura, explicação nunca vira slide, etiqueta, contador, corte que segue o olhar, zonas seguras); motor `luz_foco` (kit2d, teste); estilos_polimento.md.
- Som: Earshot no setup.sh; kit/pronuncia.py (G3 2b); kit/batida.py + trilhas montagem/leve/serio (Gemini ouviu: 8/10 phonk, 7/10 cama); compose PT sem cama com e_musica.ig "em_alta".
- QA: plateia EUA para a versão EN (prompt_plateia_en.txt); itens 13-19 (4 decisões, spot-the-clue, título, pronúncia, caso concreto, verificado/parcial/revertido, som de IA).
- Processo: kit/quarentena.sh, kit/mede_lote.py, kit/funil.py, G1 (fora da curva = views/mediana da conta > 3x; 2 plataformas; 6 frases do público), G3 (menor mudança completa; código novo no main com teste), bíblia 07 (ciência + Snyk ToxicSkills).
- Windows: tts.py mede wav sem ffprobe; compose.py sem Pool com 1 job.

## Experimentos novos (docs/diretor/EXPERIMENTOS.md)
E-APRES (desde 12/12, alterna por dia), E-MUSICA (desde 13/12, IG/FB "espera Chrome" + YT trilha), E-FUNIL (desde 13/12: 13 mimo, 14 nenhum, 15 participação...).

## O que aprendi (com evidência)
- Plateia BR avaliando vídeo EN penalizava o idioma: M 12/12 5,2 -> ~6,5 com plateia EUA; C quase igual (5,8): o problema do C era real (slide aos 3-6 s).
- Pipo apresentadora a ~7% da altura vira "ovelha" para a plateia; a 1,9x fica reconhecível (teste-iteracao/i2_C/prev/p0400.png).
- pronuncia.py achou erros reais que o Gemini não pegou: "Pix" -> "picks" (09_M), "fur coat" -> "for code" (10_H), "vêm do Faetonte" ininteligível (12_C PT).
- Nossos textos: 100/100 em vocabulário e marcas de IA; fracos em especificidade e ritmo de frases.

## O que falhou (inclusive meu)
- Entreguei regras sem iterar em vídeo antes (Lucas cobrou). Corrigido depois, mas o 1º lote com elas foi direto ao público.
- kit2d/estilos/lofi_geminidas.py (12/12 C) ficou só na nuvem: o vídeo não renderiza de novo pelo repo. Regra nova em G3.
- A rodada disparada às 18:41 de 11/12 fez **13/12_H** e NÃO 12/12_H. **12/12 está sem H** (C e M na fila). Tarefas locais de espera foram mortas por falta de memória no PC.
- Upload no Meta Business Suite pelo Chrome não confirmado (botão abre a janela de arquivos do Windows). Plano B: celular do Lucas ou Metricool (limite).

## Próximos 3 passos
1. Conferir a rodada das 03:37 de 12/12: fez o H de 12/12? Se não, disparar `RemoteTrigger run` (o pedido ADIANTAR faz cada rodada completar o 1º dia com pilar faltando). Depois, 13/12 C e M.
2. Medir: `python -I -X utf8 kit/mede_lote.py --lote 2026-12-12,2026-12-13 --base 2026-12-09,2026-12-10 --pronuncia <python com faster-whisper>`; plateia EUA nos novos; 24 h/72 h pelo analista (dados/metricas.jsonl quase vazio para o período EN).
3. Primeiro E-MUSICA no IG: publicador no Chrome do Lucas, Meta Business Suite, aba Áudio; registrar `audio_ig` no meta.json. Se o upload pelo Chrome não for possível, perguntar ao Lucas (celular ou Metricool).

Material de apoio (fora do git): C:\Users\Lucas\desktop\pipo\quarentena-skills\ (PROPOSTA.md, BASE_CIENCIA.md, lote2\RESUMO_LOTE2.md, transcrições, repos lidos) e C:\Users\Lucas\desktop\pipo\teste-iteracao\ (renders de teste). Ambiente local com cairo, earshot e faster-whisper: C:\Users\Lucas\desktop\pipo\.venv-som.
