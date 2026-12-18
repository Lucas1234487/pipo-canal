# 05. Continuidade: o canal não para (pedido do Lucas, 26/11)

Princípio: o dia a dia NUNCA para por falta de decisão do Lucas ou por uma ferramenta caída. O Diretor é o PO: decide, aplica e registra. Só decisão drástica para o negócio vai para docs/diretor/DECISOES_LUCAS.md, e mesmo assim o dia segue com a alternativa mais segura até ele responder.

## Portão determinístico
`python3 kit/guardrails.py <pasta>` antes de QUALQUER agendamento (qualquer rede, qualquer caminho). Saída 1 = não agenda; corrige pelo organizador certo ou usa a reserva. `--todas fila/` confere tudo que está pendente.

## Rotina e redes de segurança (tarefas agendadas)
| Hora | Tarefa | Papel |
|---|---|---|
| 08:00 | Pautas do dia (aval do Lucas) | grava docs/diretor/aval/<amanhã>.md e avisa o Lucas |
| 13:30 | Produção diária (desde 15/12; antes 03:37) | principal: produz, aprova e agenda os 3 do DIA SEGUINTE |
| 19:50 | Produção, 2ª tentativa | só o que a das 13:30 deixou faltando |
| sáb 22:30 | Backlog técnico (semanal desde 18/12, pedido do Lucas para caber no limite de uso; antes todo dia) | executa docs/diretor/BACKLOG.md (código e docs; não mexe em vídeo em produção) |
| 10:17 | Vigia (sync + fallback), 1x por dia | confere tudo; produz o pilar do dia que faltar (até 2), agenda o que ficou sem agendar, aciona o próximo caminho se algo falhou, comentários se o Chrome responder |
| dom 21:47 | Semanal | melhora contínua |

Conferido nas rotinas ativas em 18/12: a publicação em lote das 08:41 e as vigias das 09:23, 15:23 e 20:23 não existem mais.

Trava contra trabalho duplicado: quem começa a produzir grava `fila/_trava_producao.json` ({"inicio": ISO, "sessao": ...}). Outra sessão só produz se a trava não existe ou tem mais de 5 h. Ao terminar, apaga a trava.

## Cadeia de fallback
Produção:
1. Produção das 13:30 (e a 2ª tentativa das 19:50).
2. Vigia: se às 10:17 faltar pilar do dia na fila e não houver trava válida, o Vigia produz o pilar que falta (mesma hierarquia, mesmo portão), começando pelo próximo horário.
3. Sem tempo para o horário: o vídeo vai para o próximo slot livre; nunca pula o dia inteiro. Reserva: pauta já pronta mais simples (C de curiosidade curta).

Publicação (cadeia de hoje, aprovada pelo Lucas em 18/12; o Metricool deixou de ser o caminho 1):
1. YouTube: API do Órion local. A nuvem grava `"youtube": {"via": "pendente_api", "horario": <ISO>}` e o Órion local (PC do Lucas) sobe. O Buffer no YouTube só quando houver certeza de vaga (ele aceita 2 posts em 24 h). Último caso: Claude in Chrome no YouTube Studio (receita em G5), na janela do Chrome.
2. Instagram (ordem do Lucas, 18/12 à tarde: API > Buffer > Chrome): API da Meta primeiro, pelo Órion local: `python kit/meta_publicar.py pendentes --fila <fila> --aplicar` publica o Reel de toda pasta cujo horário do IG já chegou (a API NÃO agenda: no horário, se a sessão estiver aberta; senão, na janela das 12h). Vai o upload_pt_yt.mp4 (PT com a nossa cama) e o comentário da pergunta entra em comentarios_pendentes.json com o media_id. A produção das 13:30 deixa o IG como `"ig_fb": {"publicado": false, "motivo": "api: instagram pelo Órion local", "horario": <slot>, ...}`. Reserva: se o horário passou e o IG ainda não tem id (API falhou ou PC desligado), a próxima rotina da nuvem (2ª tentativa, vigia ou produção) agenda pelo Buffer com `--fallback` (PT com a cama), no próximo horário livre, e grava `"instagram": <id do Buffer>, "instagram_via": "buffer"`; com esse id gravado o meta_publicar.py recusa, então não sai duas vezes. Chrome (Business Suite) só por último, se API e Buffer falharem.
3. Facebook (18/12 à tarde: Buffer > Chrome): a produção das 13:30 agenda o FB pelo Buffer no horário da grade, com `--fallback` (PT com a cama, o mesmo arquivo do IG), e grava `"facebook": <id>, "facebook_via": "buffer"` dentro do ig_fb. Chrome (Business Suite) só se o Buffer falhar (fila cheia, erro). Sem música em alta: o E-MUSICA ficou parado nessa troca (EXPERIMENTOS.md). O token da Meta fica só no PC do Lucas.
4. Buffer (plano grátis: 3 canais = YouTube Shorts, Instagram e Facebook; até 10 posts na fila por canal; YouTube no máximo 2 em 24 h). Script: `python3 kit/buffer.py agendar --rede instagram|facebook|youtube ...` (canais já mapeados no script). Chave: arquivo "PipoPop - segredos Buffer" no Drive (linha BUFFER_API_KEY=) -> ~/.pipo/buffer_key (chmod 600); vence 26/11/2027. No grátis NÃO existe primeiro comentário: a pergunta vai no fim da legenda. Obs.: a YouTube Data API pela nuvem NÃO serve: projeto não verificado sobe vídeo travado em privado.
- Metricool: só reserva, e só depois que a cota voltar (01/01/2027), conferindo a contagem em getScheduledPosts/analytics antes.
- Comentário fixado no Instagram e no Facebook: só pelo Chrome, porque a API da Meta não fixa comentário (só oculta). Sem Chrome, o fixado é pulado (decisão do Lucas, 18/12).
5. Nada funcionou: o vídeo fica na fila, o Vigia tenta de novo no próximo horário, e o Lucas recebe UMA mensagem curta dizendo o que travou e o que ele pode fazer (sem pedir decisão que o Diretor pode tomar).

## Retry de rede que falhou (pedido do Lucas, 05/12: "não quero que fique sempre travado")
- Nada fica travado esperando o Chrome. Toda rede que falhou (erro na publicação, mídia recusada, post sumido) entra em `agendado.json["falhas"]` com {"rede","erro","em"}.
- No dia seguinte, a vigia reagenda essa rede como VÍDEO EXTRA, num horário mais cedo que a grade: 2 h antes do 1º slot do dia (`kit/tem_trabalho.py::slot_retry`; ex.: domingo 9h13, seg a qui 10h07, sábado 8h41). Caminho: o próximo da cadeia que ainda não falhou para essa rede (acima; Metricool só como reserva quando houver cota). Se o Metricool estiver sem cota, Buffer. ATÉ 01/01/2027 o Metricool está sem cota (20 de 20, aviso de 08/12): retry e publicação vão Buffer -> Chrome; falhou nos dois, fica para o Lucas. Nada novo no Metricool, nem retry.
- Ao agendar, grava "retry": {"rede","horario","via","id","extra": true} na falha. Se o retry também falhar, repete no dia seguinte, até sair; só então "publicado": true.
- `kit/tem_trabalho.py` lista esses casos em "retentar" e devolve 10, então a vigia nunca encerra com retry pendente.
- 05/12: primeiro caso, o C de 01/12 no Facebook (Buffer recusou a mídia), reagendado pelo Metricool para 06/12 9h13.
Conferência: depois do horário, getScheduledPosts/analytics; post com status de erro volta para a cadeia a partir do caminho seguinte.

## Limite do Metricool (plano grátis)
O plano grátis publica no máximo 20 posts por mês, contando cada rede separadamente (1 vídeo em YouTube + Instagram + Facebook = 3). Nosso ritmo (3 vídeos x 3 redes + stories) passa de 250 por mês. Enquanto o plano for o grátis:
- Prioridade dos 20 do Metricool: vídeos novos no YouTube > vídeos novos no Instagram > Facebook > stories > arquivo.
- O resto vai pelo Buffer (caminho 2) ou pelo Chrome (3). Decisão do Lucas em 26/11: API grátis primeiro, Chrome em último caso.
- 26/11: os 10 Reels de arquivo ficaram como RASCUNHO no Metricool (não publicar) e foram agendados pelo Buffer no Instagram e no Facebook nos horários do YouTube de 26/11. Primeiro caso real da cadeia.
- DEZEMBRO/2026 (aviso do Metricool em 06/12: 15 de 20 usados no mês; com o M e o H de 06/12 ficam 17): o YouTube muda para o Buffer (`kit/buffer.py agendar --rede youtube --pasta ...`) a partir da produção de 07/12. O 1º vídeo de 07/12 é o teste do Buffer no YouTube: se o post sair com erro ou travado em privado, os 3 do Metricool que sobram cobrem os vídeos até a vigia achar outro caminho (Chrome, G5). Os 3 restantes do Metricool ficam só para esse socorro e para retry. 08/12: a cota acabou (aviso do Metricool, 20 de 20); até 01/01 não há socorro pelo Metricool. Rascunho no Metricool não conta na cota. A cota volta em 01/01; até lá, nada novo no Metricool sem conferir a contagem em getScheduledPosts/analytics.

## Avisar o Lucas (ele pode demorar a abrir o chat)
- As tarefas têm notificação no celular. Decisão drástica ou bloqueio que a cadeia inteira não resolveu: SendUserMessage NA HORA, curta (o que é, as opções, a recomendação, o que acontece se ele não responder).
- Todo domingo a semanal manda o resumo da semana com as decisões abertas. O Lucas combinou de passar no chat nos fins de semana para conferir.
