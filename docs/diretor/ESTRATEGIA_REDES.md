# Estratégia por rede

Pedido do Lucas em 27/12: nenhum dia vazio, "em todos os lugares, com estratégias". "Cada plataforma é uma gaveta" (12/12).
Números lidos em 27/12 no Metricool (87 reels do Instagram e 88 do Facebook, desde 26/11), no TikTok Studio e na página pública do YouTube.

**Regra geral:** piso de 2 vídeos por dia em cada rede, meta de 3. `python3 kit/calendario.py` mostra os buracos; a vigia roda todo dia e avisa. Todo vídeo novo nasce com as 4 redes no `meta.json`: a falha de 27/12 foi o TikTok faltar no recado de 12 pastas.

## YouTube: só coisa nova
- Cada short novo faz de 1.000 a 1.400 views no primeiro dia e para. O que aumenta o total é ter mais vídeos diferentes.
- Repetição não anda: a uva-passa repostada fez 13 views.
- O que entra nas vagas: autoral às 18h03 e cortes dos longos às 12h07 ou 21h30, cada um com o longo como vídeo relacionado. Nunca dois cortes do mesmo longo no mesmo dia.

## Instagram: um de cada vez, o melhor à noite
- Um reel faz uns 150 ou uns 1.500, quase nada no meio. Sozinho na hora, passou de 900 em 29 de 55 vezes. Com outro nosso a menos de 1 hora, em 7 de 32. **Isso vale** (p = 0,007): nunca dois na mesma hora.
- Sozinho e depois das 20h: 9 de 12. É **indício** (p = 0,15 contra o dia todo): o melhor do dia vai às 21h30.
- Volta com frase nova: quem segurou bem (pulo abaixo de 31%) e ficou nos 150, porque quase não foi entregue.

## Facebook: a rede que mais entrega quando pega
- Um reel faz uns 230 ou passa de 5 mil. Pegou em 14 de 88.
- Três vídeos que estavam com 0 a 3 views foram repostados em 22/12 e os três passaram de 5 mil.
- Entre 12h e 15h, 8 de 24 pegaram; depois das 20h, 1 de 23. Sem aquelas três repostagens, é **indício** (p = 0,13): a melhor vaga é 12h07 ou 15h07, e nada à noite.
- Volta com frase nova, em até 7 dias: quem passou de 3 vezes o costume. Depois disso, ainda vale, com menos chance.
- **Post pela API só aparece com o app da Meta publicado.** De 24 a 27/12, com o app em desenvolvimento, os posts tiveram de 1 a 4 views. O app foi publicado em 27/12 às 12h12 e os antigos passaram a abrir. Conferir sempre deslogado.
- Deslogado também aparece a marca de 18+: o cutucador pegou uma (só ele, em 11 conferidos).

## TikTok: devagar e sempre
- 9 vídeos em 43 minutos (22/12): zero views em todos. Depois, um de cada vez: de 214 a 507. A uva-passa fez 0 no lote e 435 sozinha.
- 3 por dia, com pelo menos 2h30 entre um e outro: 12h10, 18h05 e 21h35.
- O acervo inteiro é inédito lá. Entra pela data (praia no sábado, árvore no Dia de Reis) e pela nota de qualidade.

## Vídeo que responde um comentário
Primeiro teste em 28/12 (`2026-12-28_SG`, "A Pipo responde"): o comentário fica preso no alto da tela, e cada trecho ganha um cenário com a resposta.
- **Instagram, só pelo celular do Lucas:** notificações, o comentário, três pontinhos, "responder com reel". No computador o menu só tem denunciar, eliminar e fixar. Nas outras redes sai como vídeo comum.
- **Nome fora e palavrão coberto**, na tela e no som. A figurinha do próprio Instagram mostra o @ e o texto sem censura: pequena, no canto de baixo.
- **Comentário com palavrão some da lista** pelo filtro do Instagram, mas segue no ar e abre pela notificação. Não quer dizer que a pessoa apagou.
- **A resposta corrige a nós também:** o que não foi confirmado entra como "o motivo que ele deu", e o ponto em que a pessoa tem razão é dito.
- O teatrinho serve para o próximo: em `papel.py`, troque o texto do comentário e os cenários.

## Quando conferir
- 04/01: o que cada rede fez na semana cheia, contra estes números.
- 18/01: placar das previsões. Se uma regra marcada como indício cair, sai daqui.
