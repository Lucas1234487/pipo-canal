# Janela diária do Chrome (12h às 13h, decisão do Lucas em 12/12)

O Lucas deixa o Chrome pessoal aberto das 12h às 13h. Nesse horário o Órion local (PC do Lucas) faz TUDO o que depende do
Chrome ou da API local, nesta ordem, e para às 12h55 mesmo que falte algo (o resto fica para o dia seguinte, registrado):

1. **YouTube pendente**: toda pasta da fila com `"youtube": {"via": "pendente_api"}` ou status de erro do Buffer sobe pela
   API direta (yt_token.json em C:\Users\Lucas\desktop\pipo; privado + publishAt no horário da grade, ou já público se o
   horário passou). Atualiza o agendado.json e faz push na fila.
2. **Comentários fixados** do YouTube dos vídeos já públicos (API: só funciona com o vídeo público).
3. **Faixas de áudio adicionais** no Studio (faixa PT do vídeo EN, ou faixa EN do vídeo PT nos dias PT do E-IDIOMA), da
   mais antiga para a mais nova; marca `"publicada": true` no agendado.json.
4. **Comentários**: responder e curtir na voz da Pipo (agente orion-pipo:comentarista), no máximo 20 por janela, dos mais
   recentes para os mais antigos.
5. **Stayed / retenção** do Studio dos shorts com 48 h ou mais, para dados/metricas (o G6 precisa).
6. Uma linha no handover do dia: o que fez, o que ficou.

Nunca: publicar o que tem `segurar.json`, digitar senha, aceitar termos, clicar em "excluir". Chrome fechado ou sem a
extensão: registre "janela perdida" no handover e saia sem tentar outro caminho.
