# Recado para o Órion do PC antigo: nenhum dia vazio, em nenhuma rede

Pedido do Lucas em 27/12, 10h16 e 10h20: "já agenda toda essa brincadeira" e "não só lá, em todos os lugares, com estratégias". Isso é o ok dele para as partes 1 e 2. Faça na ordem. Ao fim de cada parte: grave no `agendado.json` das pastas, commit e push. No fim, diga ao Lucas em até 8 linhas o que ficou pronto e o que falhou.

## Parte 1: TikTok, 28 vídeos (comece já: o primeiro é hoje às 18h08)
A lista está em `docs/diretor/recados/2026-12-27_calendario_tiktok.json`, na main: data e hora de Brasília, arquivo (dentro da fila) e texto pronto.
1. `git pull` na main e na fila. Agende no TikTok Studio, **na ordem da lista**: se o limite de uso acabar, os dias mais próximos já ficaram prontos.
2. Uma aba só no Chrome pessoal, fechada no fim. Arquivo acima de 10 MB: faça a cópia menor em 1080p, como você já faz.
3. Texto igual ao da lista. Não marque nada sobre IA e não escreva nada sobre isso.
4. Já existem 14 vídeos agendados lá (de 28/12 a 11/01). Não mexa neles. Se algum horário da lista já estiver ocupado, pule e me diga.
5. No `agendado.json` de cada pasta, grave o bloco `tiktok` com `via`, `horario`, `status` e `video`.
6. No fim, abra Publicações no TikTok Studio e conte: têm de ser 42 agendados.

**Regra nova do TikTok:** nunca publicar dois com menos de 2 horas de intervalo. Em 22/12 saíram 9 em 43 minutos e os 9 estão com zero views até hoje. A uva-passa era um deles; repostada sozinha em 25/12, fez 435.

## Parte 2: cortes novos e reprises (chega ainda hoje)
Os arquivos estão sendo feitos agora. Quando ficarem prontos, aparece `docs/diretor/recados/2026-12-27_parte2.json` na main, com o que vai em cada rede.
1. Terminou a Parte 1? Espere sem gastar modelo: em segundo plano, um laço no shell que dá `git pull` a cada 5 minutos até o arquivo existir.
2. Se der 17h e ele não tiver chegado, encerre e avise o Lucas.
3. Chegou: siga o campo `como_fazer` que vem dentro dele.
