# Recado para o Órion do PC antigo: cutucador de novo, greve e números da semana

Aprovado pelo Lucas em 26/12 às 21h52 ("1 e 2 aprovados"). São 3 partes. Se alguma já estiver feita, confira e pule. Ao fim de cada parte: grave no `agendado.json`, commit e push. No fim, diga ao Lucas em até 6 linhas o que ficou pronto e o que falhou.

## Parte 1: repostar o cutucador no Instagram e no TikTok (segunda, 28/12)
A versão A saiu em 25/12 nas duas redes e fez 2,4 vezes o costume no Instagram. Agora sai a versão B, que nunca passou nelas.

| Rede | Quando | Arquivo |
|---|---|---|
| Instagram | 28/12 às 21h30 | `fila/2026-12-30_SB/upload_hd.mp4` |
| TikTok | 28/12 às 21h32 | o mesmo |

1. Legenda e comentário fixado estão em `fila/2026-12-30_SB/agendado.json`, no bloco `repostagem`. Não use a descrição antiga do `meta.json`.
2. O reel e o TikTok de 25/12 ficam no ar. Não apague nem edite.
3. **Não vai para o YouTube** (repostagem lá não entrega) **nem para o Facebook** (a versão B já saiu lá).
4. Se a vaga das 21h30 estiver ocupada, pare e mostre ao Lucas. O limite é 01/01 às 21h30.
5. Grave os ids e links dentro do bloco `repostagem`. Não mexa nos blocos `instagram` e `tiktok` da pasta: eles contam a primeira postagem.

## Parte 2: agendar a greve (segunda, 11/01 às 18h03; TikTok às 18h05)
| Rede | Pasta |
|---|---|
| YouTube e Facebook | `2027-01-11_SA` |
| Instagram e TikTok | `2027-01-11_SB` |

1. `git pull` na fila. Confira se a vaga das 18h03 está livre (às 12h07 desse dia sai o vídeo de 7 segundos do celular, e está certo).
2. Rode o Gemini (`avaliacao_gemini.md`) e `kit/guardrails.py` nas 2 pastas. O visual já está aprovado: só pare por erro de fato, de texto na tela ou de áudio.
3. Use `upload_hd.mp4` e os textos do `meta.json`. O comentário fixado é o `comentario_fixado`.
4. É teste: não troque as versões entre as redes.

## Parte 3: os números da semana (só leitura)
É a mesma coleta que você já fez em 26/12, para a nota de qualidade dos vídeos. **Rode toda segunda às 8h, a partir de 28/12**, com a mesma permissão de leitura.
1. `dados/yt_dias_AAAA-MM-DD.json`: igual ao de 27/12, para todo short e longo do canal. Comece 1 dia antes da data de publicação de cada vídeo (o YouTube conta o dia pela Califórnia).
2. `dados/yt_curvas_AAAA-MM-DD.json`: igual ao de 26/12 (pasta, título, publicado, duração, total e curva), também começando 1 dia antes. O campo que mais importa é `total.averageViewPercentage`.
3. Sem e-mail e sem dado de pessoa. Commit na main com a autoria do Lucas e push.
4. Se for por tarefa do Windows, chame de "PipoPop - numeros da semana" e diga ao Lucas que ela existe.

Em tudo: nenhum texto público pode dizer que foi feito com IA.
