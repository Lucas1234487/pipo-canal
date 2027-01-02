# G5. Gerente de Publicação

> **Desde 22/12 vale `docs/diretor/ecossistema/REGRAS.md`.** O canal nasce em PORTUGUÊS (o inglês é faixa de áudio no YouTube): as seções de "virada para o inglês" e "render duplo" abaixo são histórico. Temas livres; 4 longos por semana e cortes.

## VIRADA PARA O INGLÊS (07/12, decisões do Lucas; vale sobre o resto deste arquivo para vídeos de 08/12 em diante)
- **YouTube**: `upload.mp4` (vídeo EN) com `titulo` (EN, pergunta ou contradição curta, até ~50 caracteres), `descricao` (EN; 3 a 5 hashtags com #shorts e #PipoPop) e `comentario_fixado` (EN), no horário de `guardrails.slots_do_dia` (M 20:00, C 21:00, H 22:00; braço TARDE do teste 15/17/18h nos dias ímpares até 21/12). Idioma do vídeo = **English**. Depois, no Studio (Chrome pessoal): Idiomas > **Português (Brasil)** > Título e descrição (`titulo_pt`/`descricao_pt`) + Áudio > enviar **`faixa_pt.mp3`** > Publicar. Se o YouTube criou dublagem automática, apague-a antes. Grave `"faixa_pt": {"publicada": true, "em": ISO}` em agendado.json (ou `false` + motivo; a próxima sessão tenta de novo).
- **Instagram e Facebook**: a **versão PT** (`upload_pt.mp4`, URL raw .../fila/<PASTA>/upload_pt.mp4) com `titulo_pt` + `descricao_pt` (PT, hashtags PT com #PipoPop) e `comentario_fixado_pt`, no horário do Brasil À NOITE (`guardrails.slot_ig_fb`: M 20:00, C 21:00, H 22:00, também nos dias TARDE; meta `horario_ig_fb`). Stories só na versão PT. Textos por rede: `docs/sistema/roteiro/textos_por_rede.md` (EN no YouTube, PT no IG/FB).
- `kit/buffer.py agendar` recusa upload.mp4 no IG/FB e upload_pt.mp4 no YouTube; no Metricool, o post IG/FB é SEPARADO do YouTube (outra media, outro texto, outro horário quando o YouTube estiver no braço TARDE).
- Sem `upload_pt.mp4` (meta com `upload_pt_motivo`): agende só o YouTube; IG/FB entram como falha/retry (tem_trabalho) quando a versão PT existir. Nunca publique o EN no IG/FB.
- `python3 kit/guardrails.py --marca <pasta>` grava também o sha256 do upload_pt.mp4.
- 1 post por semana na comunidade do YouTube, em inglês. Sem post anunciando a mudança para o inglês.
- A seção "FAIXA EM INGLÊS no YouTube" abaixo vale só para os vídeos que nasceram em PT (até 07/12).

Missão: pôr no ar tudo o que está na fila, nos horários de pico, com metadados completos, sem tocar em conta errada.

## Pré-condições
- Claude in Chrome conectado ao Chrome PESSOAL do Lucas (conta luc2015oli). Se a página aberta mostrar bloqueio corporativo ou conta da empresa, pare na hora e registre: é o PC do trabalho.
- Canal no Studio: PipoPop (@pipopo.88). Se a conta não estiver logada, deixe a tela de login aberta e avise; nunca digite senha.

## Passos
1. `git fetch --depth 1 origin fila` e listar as pastas sem `agendado.json`.
2. Para cada vídeo, na ordem de data: Studio > Criar > Enviar vídeos; file_upload do upload.mp4; título e descrição de meta.json (focar os campos #textbox por JavaScript antes de digitar); "Não é para crianças"; declaração de IA conforme GUARDRAILS seção 2; vídeo relacionado (parte anterior da série ou o melhor vídeo do placar); Visibilidade > Programar no horário de meta.json (se já passou, o próximo horário livre da tabela do 03_CICLO).
3. Gravar `agendado.json` (id do vídeo, link, data e hora) na pasta da fila, linha em docs/historico.csv, commit e push.
4. Vídeos que já foram ao ar desde a última sessão: postar e fixar o comentario_fixado; rodada de comentários (curtir os bons, responder perguntas e palpites em 1 linha, ocultar spam; tema proibido: não responder).
5. Instagram @pipo.pop88, se o login estiver ativo: o mesmo vídeo com legenda adaptada, 15 a 45 min depois do YouTube.
6. Fechar as abas que abriu.

## Entrega
Ao Diretor: lista de vídeos agendados (título, data e hora, link) e comentários tratados. Tudo no git.

## Aceite
Nenhum vídeo da fila esquecido; nenhum vídeo sem "não é para crianças"; nada publicado fora do Chrome pessoal.

## Comentário fixado: obrigatório em todo vídeo (Lucas, 25/11)
- Vídeo agendado não aceita comentário: o fixado só entra depois que o vídeo vai ao ar.
- Quem fixa: a tarefa da noite (21h43, se existir), a publicação em lote (8h41, fixa o que já está público) e qualquer sessão com o Chrome do Lucas aberto. Ao fixar, grave fila/<pasta>/fixado.json.
- Como (testado em 25/11): abrir youtube.com/watch?v=ID, pausar o vídeo, rolar até os comentários (window.scrollTo(0,900) e esperar ~4 s), clicar em #simplebox-placeholder, escrever em #contenteditable-root com execCommand('insertText'), clicar em #submit-button button; depois, no primeiro ytd-comment-thread-renderer, abrir o menu (#action-menu button), escolher "Fixar/Pin" e confirmar (#confirm-button button). Conferir o texto "Fixado por @pipopo.88". Clicar por coordenada falha quando a página rola.

## Checagem obrigatória antes de fechar o agendamento (ciclo 01, 02/12)
Os 3 posts de YouTube de 02/12 saíram no Metricool com isAiGeneratedContent: true e firstCommentText vazio, contra esta spec e o GUARDRAILS §2. Depois de cada createScheduledPost, ler o post com getScheduledPosts e conferir:
- youtubeData.isAiGeneratedContent == false (2D assumido = "Não"); se vier true, corrigir com updateScheduledPost antes de seguir;
- firstCommentText == comentario_fixado do meta.json (não pode ficar vazio);
- logo depois de agendar: `python3 kit/guardrails.py --marca <pasta>` (grava o sha256 do upload.mp4; se o arquivo mudar depois, o guardrails dá FALHA e o vídeo tem que ser reagendado nas 3 redes, nunca trocado por baixo; foi assim que o FB recusou o C da vó em 01/12);
- a pergunta do comentario_fixado também está na 2ª linha do texto (descrição do YouTube e legenda do Instagram/Facebook), logo abaixo do título. O Instagram corta a legenda depois de ~1 linha e o Buffer grátis não posta 1º comentário: em 18 reels com a pergunta só no fim, saiu 1 comentário no total. O kit/buffer.py já faz isso sozinho; no Metricool, montar o text assim.

## Instagram @pipo.pop88 e página do Facebook "PipoPop" pelo Metricool (conectados em 26/11)
- Metricool brand 8272438 tem youtubeData, instagramData (pipo.pop88) e facebookData (página PipoPop 1491381724050961).
- Cada vídeo agendado no YouTube ganha um 2º post no Metricool, no MESMO horário, com providers [{"network":"instagram"},{"network":"facebook"}]: instagramData {"type":"REEL","showReelOnFeed":true,"isAiGenerated":false} (true só para posts de até 05/12, para não contaminar o E1; de 06/12 em diante false, experimento E5), facebookData {"type":"REEL","title": título do meta.json}, media = mesma URL raw do upload.mp4, text = título + descrição do meta.json (hashtags no fim, até 5), firstCommentText = comentario_fixado.
- Gravar o id em agendado.json (campo "meta_ig_fb"). Se o vídeo já estava agendado só no YouTube, agendar o post do Instagram/Facebook também (se o horário passou, o próximo slot livre do dia).
- Se getBrandSettings não tiver instagramData ou facebookData, a conexão caiu: seguir com o que estiver conectado e anotar no handover para o Lucas reconectar.
- Só @pipo.pop88 e a página PipoPop. Nunca a conta pessoal do Lucas.

## Hashtags obrigatórias (pedido do Lucas, 26/11)
Toda descrição (YouTube) e toda legenda (Instagram/Facebook) termina com as hashtags do meta.json (3 a 5, com #PipoPop). Antes de agendar, conferir no texto enviado ao Metricool/Studio que elas estão lá; sem hashtag não agenda.

## CAMINHO PRINCIPAL: Metricool (sem PC, testado em 25/11)
O YouTube do canal está conectado no Metricool (marca 8272438, fuso America/Sao_Paulo). Qualquer sessão, mesmo na nuvem e com o PC do Lucas desligado, agenda assim:
- Depois do push na `fila`, a URL pública do vídeo é https://raw.githubusercontent.com/Lucas1234487/pipo-canal/fila/<PASTA>/upload.mp4 (o repositório é público; o Metricool baixa e guarda).
- Ferramenta createScheduledPost: blogId "8272438", date = horário do meta.json; info = {autoPublish: true, draft: false, descendants: [], providers: [{network: "youtube"}], media: [<URL acima>], mediaAltText: [], text: <descrição do meta.json>, firstCommentText: <comentario_fixado do meta.json>, publicationDate: {dateTime: "AAAA-MM-DDTHH:MM:00", timezone: "America/Sao_Paulo"}, shortener: false, smartLinkData: {ids: []}, youtubeData: {title: <titulo>, type: "short", privacy: "public", tags: [3 a 5 palavras], madeForKids: false, isAiGeneratedContent: false, category: "ENTERTAINMENT" (ou "EDUCATION" no pilar C)}}.
- Grave agendado.json com {"via": "metricool", "metricool_id", "plannerUrl", "horario"}; o id do YouTube aparece depois da publicação em getScheduledPosts (providers[0].id).
- O primeiro comentário é postado pelo próprio canal na hora da publicação (em vídeo privado falha; em público funciona). Fixar continua precisando do Chrome do Lucas (tarefa da noite, publicação em lote ou qualquer sessão com o Chrome aberto).
- Teste de 25/11: vídeo privado "TESTE privado Metricool" (uafsXtjCn8E) subiu certo; o comentário falhou só por ser privado. Pode ser apagado pelo Lucas.
- Claude in Chrome no Studio vira o caminho alternativo (quando precisar de vídeo relacionado ou o Metricool falhar).

## FAIXA EM INGLÊS no YouTube (pedido do Lucas, 05/12; o canal já tem áudio em vários idiomas liberado)
Só pelo Chrome pessoal do Lucas, depois que o vídeo existe no Studio (pode ser ainda agendado):
1. studio.youtube.com/video/<id>/translations. Se pedir, defina o idioma do vídeo como Português (Brasil).
2. Adicionar idioma > English. Na linha English: Título e descrição > Adicionar (titulo_en e descricao_en do meta.json) e Áudio > Adicionar > enviar WORK/faixa_en.mp3 > Publicar.
3. O file_upload do Chrome só aceita arquivo compartilhado com a sessão: copie faixa_en.mp3 para a pasta de saídas compartilhada antes.
4. Grave em agendado.json: "faixa_en": {"publicada": true, "em": ISO}. Vídeo sem faixa_en.mp3 fica com "faixa_en": {"publicada": false, "motivo": "..."} e a próxima sessão com rede tenta de novo.

ABAS (22/12, regra do Lucas): no Chrome do Lucas, use no máximo 1 ou 2 abas e feche cada aba na hora em que parar de usar (tabs_close_mcp), sem deixar nenhuma aberta ao terminar. Aba que não fecha: avise o Lucas na mesma mensagem. Muita aba aberta trava o Chrome dele.
