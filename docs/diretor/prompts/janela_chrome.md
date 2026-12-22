# Janela diária do Chrome (12h às 13h, decisão do Lucas em 12/12)

**REGRA DE PUBLICAÇÃO (Lucas, 12/12, "isso é regra"):** ao publicar qualquer coisa que dependa do Chrome (faixa de áudio, fixado, Studio, e IG/FB só quando API e Buffer falharam), o Órion local TENTA ABRIR O CHROME NA HORA (Claude in Chrome: tabs_context_mcp com createIfEmpty). Abriu: publica já, no horário certo. Não abriu (Chrome fechado, extensão fora, PC desligado): registra no agendado.json com motivo "janela" e faz na janela das 12h. Nunca deixar sem registro, nunca esperar o Lucas.

O Lucas deixa o Chrome pessoal aberto das 12h às 13h. Nesse horário o Órion local (PC do Lucas) faz TUDO o que depende do
Chrome ou da API local, nesta ordem, e para 55 minutos depois de COMEÇAR (se a tarefa atrasou, a janela anda junto; nunca pule a janela por causa do relógio) mesmo que falte algo (o resto fica para o dia seguinte, registrado):

1. **YouTube pendente**: toda pasta da fila com `"youtube": {"via": "pendente_api"}` ou status de erro do Buffer sobe pela
   API direta (yt_token.json em C:\Users\Lucas\desktop\pipo; privado + publishAt no horário da grade, ou já público se o
   horário passou). Atualiza o agendado.json e faz push na fila.
2. **Comentários fixados** do YouTube dos vídeos já públicos (API: só funciona com o vídeo público).
3. **Faixas de áudio adicionais** no Studio (faixa PT do vídeo EN, ou faixa EN do vídeo PT nos dias PT do E-IDIOMA), da
   mais antiga para a mais nova; marca `"publicada": true` no agendado.json.
3b. **Instagram pela API (ordem do Lucas, 18/12: IG = API > Buffer > Chrome; FB = Buffer > Chrome)**: rode `python kit/meta_publicar.py pendentes --fila <fila> --aplicar` (só pasta liberada pelo Lucas; publica na hora, a API não agenda; vai o upload_pt_yt.mp4 com a nossa cama; grava o media_id e o comentário pendente). O FB já foi agendado pelo Buffer na produção das 13:30. Se a API falhar, NÃO use o Chrome ainda: grave o erro em `ig_fb` (`"motivo": "api falhou: <erro exato>"`) e a próxima rotina da nuvem agenda o IG pelo Buffer com `--fallback` (grava `"instagram": <id>, "instagram_via": "buffer"`). Chrome (Meta Business Suite) só para a rede que tiver `"motivo": "buffer falhou: ..."` ou que já esteja atrasada mais de 24 h com API e Buffer tentados; nesse caso suba o upload_pt_yt.mp4, sem música em alta, e deixe o Instagram DESMARCADO em 'Postar em' quando for só o FB. Nunca publique uma rede que já tem id. Parte 1 de série sempre antes da parte 2. **Como subir o vídeo pelo Chrome (funcionou em 15/12):** copie o mp4 para a pasta temporária (scratchpad) da sessão (o file_upload só aceita arquivo de lá); no reels_composer, rode antes no javascript_tool um gancho em HTMLInputElement.prototype.click que, para type=file, anexa o input ao body e NÃO abre o seletor; clique em "Adicionar vídeo", ache o "file-input (hidden)" com find e use file_upload nele. Depois do "Compartilhar", feche o aviso "Reel em processamento" com "Concluir". Falhou tudo: registre em `agendado.json["falhas"]` e avise o Lucas por PushNotification em 1 linha.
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
5b. **Carimbo por passo (E5)**: ao terminar cada passo numa pasta, grave no agendado.json `"janela": {"<passo>": "AAAA-MM-DD"}` (ex.: `"1"`, `"3"`, `"3b"`, `"4c"`). O vigia (`kit/tem_trabalho.py`) lista como ATRASADO >24h toda pasta de 2 dias ou mais atrás com YouTube sem id ou IG/FB `publicado:false`.
6. Uma linha no handover do dia: o que fez, o que ficou.

Nunca: publicar o que tem `segurar.json`, digitar senha, aceitar termos, clicar em "excluir". Chrome fechado ou sem a
extensão: registre "janela perdida" no handover e saia sem tentar outro caminho.

ABAS (22/12, regra do Lucas): no Chrome do Lucas, use no máximo 1 ou 2 abas e feche cada aba na hora em que parar de usar (tabs_close_mcp), sem deixar nenhuma aberta ao terminar. Aba que não fecha: avise o Lucas na mesma mensagem. Muita aba aberta trava o Chrome dele.
