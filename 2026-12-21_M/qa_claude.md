VEREDITO: APROVA
(1ª passada: CORRIGE por pílula "TIME FRUTA!" contra a fala da prima; trocada para "TIME GOTA!", re-render, qa_check pt aprovado, pico -2,1 dBFS.)

QA-Claude técnico, 21/12 M "O tio que cata a fruta do panetone tem razão?" (upload.mp4 720x1280, 21,4 s; qa sheet em /tmp/qa_m.jpg).

## Correção (1, defeito objetivo: texto de tela x fala em contradição)
- T3 (7,22–9,97 s, fala "A prima rebate: 'chocolate tem o ano todo'"): a pílula de tela diz "TIME FRUTA!" (frames 7–8 do sheet), mas a prima é do time GOTA. Quem vê lê o oposto do que ouve. EN idem ("TEAM FRUIT!").
- Arquivos/comando exato (só texto; sem re-render Blender):
  1. `cd /home/claude/pipo-canal/fila/2026-12-21_M && sed -i 's/"pt": "TIME FRUTA!"/"pt": "TIME GOTA!"/; s/"en": "TEAM FRUIT!"/"en": "TEAM CHIPS!"/' decupagem.json cenas.json roteiro.json`  (não toca em "TIME FRUTA? NÃO." do T2, que está certo)
  2. conferir `events.json` (pills e pills_en da fala 3 = "TIME GOTA!"/"TEAM CHIPS!"; se ainda estiver "TIME FRUTA!", trocar igual) e remontar: `python3 /home/claude/pipo-canal/kit/compose.py /home/claude/pipo-canal/fila/2026-12-21_M pt` e `... en`, depois regerar upload.mp4 e qa_sheet_pt.jpg pelo fluxo normal.

## Conferido OK
- Formato: 720x1280, sem barras laterais; nenhum texto cortado; legenda (y 0,27–0,30) fora do meio, acima dos rostos e do pintinho, não cobre rosto, Pipo nem objeto; nada abaixo de y 0,80.
- Áudio: pico upload.mp4 -2,1 dBFS (média -14,3); faixa_en.mp3 pico -1,2 dBFS (ambos abaixo de -1). Sem verbo de pedido ("E, na sua ceia, sobra a pergunta" + tela "E o seu montinho, é de quê?"). Pipo não fala. Sem marca. Pintinho não come chocolate, sem bicho em sofrimento.
- Fatos: 44% x 42,6% = InfoMoney + GKPB (WP 44/43 arredondado); fala diz "quase empate", sem "preferência"; tela traz a base "do volume comprado no Brasil, nov/24 a jan/25". Fala = fatos.
- Pronúncia: roteiro.json grafa "quarenta e quatro contra quarenta e dois vírgula seis" por extenso; kit/pronuncia.py não altera (nenhum termo estrangeiro) e timing.json PT tem as 10 palavras em 13,25–15,5 s, na ordem certa. Não tenho ASR aqui: confirmação auditiva fica com o QA-Gemini (que não apontou erro de pronúncia).
- Estouro em "empate": palavra em 12,57 s; flash/estouro do quadro em 12,6 s (frames 12,3/12,6/12,9), sincronizado; Pipo segue espiga até T6 (bate com bilhete, vira pipoca em T6).
- Bilhete: desvios (grão, pintinho bicando) são de motor, não travam.

sugestões (não travam): gota escondida do T1 não destacada (desvio já no bilhete); Gemini nota 7,9, tio sai ~0:11 nas estatísticas, só informativo.
