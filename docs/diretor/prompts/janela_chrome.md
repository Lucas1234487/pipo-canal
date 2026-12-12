# Janela diária do Chrome (12h às 13h, decisão do Lucas em 12/12)

O Lucas deixa o Chrome pessoal aberto das 12h às 13h. Nesse horário o Órion local (PC do Lucas) faz TUDO o que depende do
Chrome ou da API local, nesta ordem, e para às 12h55 mesmo que falte algo (o resto fica para o dia seguinte, registrado):

1. **YouTube pendente**: toda pasta da fila com `"youtube": {"via": "pendente_api"}` ou status de erro do Buffer sobe pela
   API direta (yt_token.json em C:\Users\Lucas\desktop\pipo; privado + publishAt no horário da grade, ou já público se o
   horário passou). Atualiza o agendado.json e faz push na fila.
2. **Comentários fixados** do YouTube dos vídeos já públicos (API: só funciona com o vídeo público).
3. **Faixas de áudio adicionais** no Studio (faixa PT do vídeo EN, ou faixa EN do vídeo PT nos dias PT do E-IDIOMA), da
   mais antiga para a mais nova; marca `"publicada": true` no agendado.json.
4. **Comentários** (Lucas, 12/12: "todos, com pergunta de volta"): responder TODOS e curtir, na voz da Pipo (agente
   orion-pipo:comentarista), dos mais recentes para os mais antigos. Cada resposta devolve uma pergunta curta ligada ao
   comentário, para virar conversa. Spam e ofensa: só ocultar, sem responder.
4b. **Reel de teste do Instagram (1 por semana, quarta)**: se a pasta do dia tiver `upload_pt_b.mp4` (gancho B), publique o
   A como reel normal e o B como "Reel de teste" (só para não seguidores) no app/Meta Business Suite; 48 h depois registre
   em dados/ganchos_ab.jsonl qual teve mais views e retenção (vira lição para o roteirista).
4c. **Facebook com 0 plays**: reel do FB com 0 a 5 plays depois de 6 h = publicação quebrada (aconteceu em 27/11, 29/11 e
   11/12). Republique o upload_pt.mp4 pelo Meta Business Suite e registre em "falhas" no agendado.json.
4d. **Inscritos (meta do mês)**: (1) todo short público ganha no Studio o "Related video" apontando para o longo mais recente
   (ou para o episódio anterior da mesma série, se for série); (2) playlists por série pela API (`Myth or true?`,
   `Spot the clue`, `Long videos`): crie a playlist pública quando sair o 1º vídeo público da série e adicione cada
   episódio novo; (3) confira se o comentário fixado tem o convite a se inscrever (textos_por_rede.md).
5. **Stayed / retenção** do Studio dos shorts com 48 h ou mais, para dados/metricas (o G6 precisa).
6. Uma linha no handover do dia: o que fez, o que ficou.

Nunca: publicar o que tem `segurar.json`, digitar senha, aceitar termos, clicar em "excluir". Chrome fechado ou sem a
extensão: registre "janela perdida" no handover e saia sem tentar outro caminho.
