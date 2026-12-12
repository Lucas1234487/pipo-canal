# Pedido fora do vídeo, por rede

**Virada para o inglês (07/12):** desde 08/12 o YouTube recebe o vídeo EN (`upload.mp4`) com título, descrição e comentário fixado EM INGLÊS (`titulo`, `descricao`, `comentario_fixado`) e a faixa de áudio PT; o Instagram e o Facebook recebem a versão PT (`upload_pt.mp4`) com texto EM PORTUGUÊS (`titulo_pt`, `descricao_pt`, `comentario_fixado_pt`). As regras por rede abaixo valem igual, cada uma no seu idioma; no YouTube, os pedidos em inglês ("Send this to the friend who...", "Comment: how long did you wait?").

**E-IDIOMA (12/12):** em dia de bloco PT (`kit/idioma.py bloco_idioma`), o YouTube também recebe a versão PT (`titulo_pt`, `descricao_pt`, `comentario_fixado_pt`), com a faixa EN como áudio adicional quando houver.

**Inscritos são a meta do mês (12/12, Lucas):** no YouTube, a descrição e o comentário fixado de todo short terminam com 1 convite a se inscrever ligado ao conteúdo ("Subscribe so you don't miss the next case" / "Se inscreve pra não perder o próximo caso"), variando a frase entre vídeos; nos de série, com o dia do próximo episódio. A política do YouTube permite pedir inscrição fora do vídeo; no áudio e na tela continua proibido (F4).

**Cada rede é uma gaveta (anotações do Lucas, 12/12):** no começo, adapte por rede SÓ a legenda, o horário e a chamada final (1 convite natural para divulgar, AN6 do núcleo); o vídeo é o mesmo. Vídeo diferente por rede triplica o trabalho e fica para depois.

Decisão do Lucas (06/12): o vídeo é idêntico nas 3 redes (pedido da Pipo pelas regras F3-F5 do núcleo); o texto fora do vídeo muda por rede. Marcas: **[oficial]** página da plataforma; **[secundário]** reportagem citando a plataforma; **[hipótese]** em teste no canal.

| | YouTube | Instagram | Facebook |
|---|---|---|---|
| **Descrição / legenda** | Pode pedir explicitamente curtir ou comentar [oficial: support.google.com/youtube/answer/2801973, "It's okay to ask viewers to like, comment, or subscribe"]. "Manda pra quem..." liberado [hipótese: a política não cita envio]. Variar o texto entre vídeos; nada de incentivo nem pedido repetido igual [oficial]. | Só pergunta aberta, ligada ao vídeo. Sem "comente palavra/número/emoji" [secundário: @Creators jun/2024 via SocialMediaToday]. Sem "manda pra", "compartilha", "marca" [secundário: pedido explícito não é recomendado]. Isca de engajamento fora das recomendações [oficial: help.instagram.com/313829416281232]. | Neutra, sem pedido [oficial: nota da Meta de 30/01/2019 rebaixa pedido de voto, compartilhar, comentar, marcar, curtir]. Pedido de ajuda ou conselho fica fora da regra [oficial: nota de 2017]. |
| **Comentário fixado** | Pergunta da Pipo, respondida na voz dela; pode pedir explicitamente [oficial, como acima]. Fixar em Shorts [hipótese: conferir no Studio]. | Pergunta aberta; responder de verdade não é isca [secundário]. | Sem pedido. |
| **Recursos nativos** | Adesivo de quiz ou enquete em lotes de teste, não em todo vídeo (enquete repetida é punida) [oficial]. | "Add Yours" quando o tema comportar; enquete em sticker [oficial]. | Nenhum. |

## Exemplos (reescreva a cada vídeo)
- YouTube (EN): "Send this to the friend who swears they're 5 minutes away." / "Comment: what's the longest you've waited?"
- Instagram: "Quanto tempo você já esperou alguém que 'tava chegando'?"
- Facebook: "O amigo que chega em 5 minutos, versão Pipo."

## Hipóteses em teste (lotes, ≥ 10 vídeos por variante, lidos por semana)
- gesto x pergunta de rever x quiz (quiz só no YouTube);
- pergunta sem verbo no Facebook;
- texto na tela x áudio.

O Diretor confere se a cadeia Metricool → Buffer publica o texto certo em cada rede (campos por rede no meta.json).

## [PAUSADO desde 13/12] E-FUNIL: pedir comentário no Instagram (decidido pelo Lucas em 11/12; kit/funil.py)
O roteirista escreve no meta.json o bloco `"funil"` do BRAÇO DO DIA de publicação (`python3 kit/funil.py WORK` diz o braço e valida):
- **nenhum:** como hoje (só a pergunta aberta).
- **participacao** (sem mimo): 1ª linha da legenda PT e comentário fixado com UMA pergunta de palpite ligada ao vídeo: "Comenta o que a Pipo deveria fazer agora 👇", "O que você faria no lugar do Ben?", "Comenta o que você acha que é 👇". Nada vai por direct.
- **mimo:** "Comenta PALAVRA que eu te mando ___ no direct 🌽". Mimo, nesta ordem de preferência: 1) **resposta ou explicação extra do próprio vídeo** (perfeito em spot-the-clue, logic-puzzle, perception-test); 2) **fato bônus** que não coube, com a fonte; 3) **wallpaper** (quadro limpo do vídeo, `mimo_wallpaper.png` na pasta). O roteirista já escreve `texto_dm_pt` (a mensagem pronta da Pipo, curta, na voz dela, sem link encurtado).
O pedido nunca entra no vídeo (núcleo F4). YouTube segue as regras dele (pedido em inglês no comentário fixado, sem o direct).

## [ATIVO, Lucas 12/12] E-MUSICA: Instagram e Facebook com áudio em alta (Chrome na hora; se não der, janela das 12h) (a partir de 13/12)
Vídeo com `e_musica.ig = "em_alta"` NÃO vai para o IG/FB pelo Buffer: a nuvem agenda só o YouTube e grava no agendado.json `"ig_fb": {"publicado": false, "motivo": "E-MUSICA: espera Chrome"}`. O publicador local (Chrome do Lucas) sobe o upload_pt.mp4 no Meta Business Suite (Reel, IG + FB), escolhe na aba Áudio uma faixa em alta de QUALQUER gênero (não precisa ser funk: Lucas, 11/12) que combine com o clima e o ritmo do vídeo (registrar nome e artista em `"audio_ig"` no meta.json), volume baixo sob a voz, agenda no horario_ig_fb. Faixa que o MBS não deixa agendar: publicar na hora certa ou trocar por outra.
