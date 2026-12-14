# Auditoria 3: OPERAÇÃO (simulação de 13 a 15/12/2026)

Auditor independente, só leitura. Evidência = arquivo:linha ou comando rodado. Nada foi publicado, agendado ou comitado.
Fatos de 13 e 14/12 informados pelo coordenador estão marcados [FATO]; o que eu confirmei em disco está marcado [VERIFICADO].

## 0. Resumo em 8 linhas
1. Toda a cadeia depende de UM PC (tarefa do Windows + Chrome + yt_token) e de UMA conta Claude com limite de 5 h compartilhado entre nuvem e PC. Quando o limite estoura, tudo cai junto e ninguém avisa.
2. [FATO+VERIFICADO] 13/12: janela das 12h não rodou (tarefa "não iniciar na bateria"); às 13:08:55 rodou à mão e desistiu porque o roteiro mandava parar 12h55 (logs/janela_2026-12-13.log); 13:10:40 bateu "5-hour limit, reset 5:30pm" e saiu com código 1. Hoje a tarefa já está com DisallowStart=False, WakeToRun=True e o roteiro diz "55 min depois de começar" (janela_chrome.md:6; janela_12h.ps1:11).
3. A janela das 12h é, por desenho, tarde demais para quase tudo que ela cobre (YouTube pendente_api do dia seguinte, IG/FB com áudio em alta), e tem que disputar o mesmo limite de 5 h com a produção das 12:30 (mesmo minuto do dia, mesma conta).
4. Gate de qualidade e de horário é só AVISO: o H de 13/12 ficou agendado às 19:09 (slot certo 18:06) e o C de 14/12 às 12:07 (slot certo 07:33) sem bloquear (guardrails.py:547-554 usa aviso, e só lê meta.horario).
5. tem_trabalho.py não reconhece as chaves `ig`/`fb` do agendado.json e manda reagendar o que já está no Buffer (duplicação de post) (tem_trabalho.py:26-39; rodado).
6. Nenhum alerta ao Lucas é emitido por código; todo aviso depende de um agente vivo mandar mensagem (05_CONTINUIDADE.md "Avisar o Lucas"). Quando o agente morre (limite, memória, PC), silêncio total.
7. yt_token.json em modo teste vence a cada 7 dias (yt_oauth.json é de 05/12 20:40; [FATO] venceu em 14/12). Não existe script no repositório que renove, teste ou alerte; o caminho "pendente_api" some em silêncio.
8. IG/FB com E-MUSICA ativo só saem pelo Chrome local: é um caminho único, sem Buffer de reserva para IG/FB com a trilha da casa, então PC desligado = IG/FB não saem.

## (a) Tabela do dia simulado

Legenda de quem publica: BUF = Buffer (agendado pela nuvem às 12:30 do dia anterior); API = YouTube Data API direta do PC (yt_token); CHR = Chrome do Lucas pela janela/Órion local (Meta Business Suite).

### Domingo 13/12 (grade CEDO: C 08:37, M 12:13, H 18:06) [guardrails.slots_do_dia(2026-12-13) = M 12:13, C 08:37, H 18:06, rodado]
| Hora | Vídeo | Rede | Quem publica / caminho (estado real em disco) | Se o caminho falhar |
|---|---|---|---|---|
| 08:37 | C 13 | YouTube | API: vídeo privado com publishAt (id 3A_tjtfcIC0) subido em 12/12, publica no servidor do YouTube sem o PC. [VERIFICADO agendado.json] | Já está no YouTube; PC off não impede. Só o comentário fixado (precisa API, token) fica pendente. Token vencido = fixado nunca sai, sem aviso |
| 08:37 | C 13 | IG, FB | BUF (ids 6b1db44e.. e 6b1db44f..). Sem áudio em alta (usa a trilha da casa, E-MUSICA do C) | Buffer recusa na hora do post = erro só no painel do Buffer; ninguém lê. Nada reposta. Chaves `ig`/`fb` fora do padrão: tem_trabalho acha que não está agendado |
| 12:00 | janela local | todas | Tarefa do Windows, claude -p --chrome. [FATO] não rodou: bateria; 13:08:55 desistiu (12h55 fixo); 13:10:40 limite de 5 h | PC off/dormindo/Chrome fechado/limite = janela perdida, "registre e saia". Nenhum alerta |
| 12:13 | M 13 | YouTube | BUF (id 6b1dbb4a..), fica no limite de 2 posts/24 h (agendado.json obs: "conferir se publica") | Buffer pode aceitar no agendamento e recusar na hora; sem leitor do status. Cai em "falhas" só se alguém conferir |
| 12:13 | M 13 | IG, FB | BUF (6b1dbb4b.., 6b1dbb4c..), sem áudio em alta (diverge do E-MUSICA ativo) | Igual ao C |
| 18:06 (agendado 19:09, errado) | H 13 (parte 1 de série) | YouTube | BUF 19:09 (63 min fora do slot; aviso de guardrails ignorado) | Igual M |
| 18:06 (agendado 19:09) | H 13 | IG, FB | CHR: ig_fb publicado=false, "E-MUSICA: espera Chrome". [FATO] não saiu em 13/12 | Não saiu. Parte 1 da série fica sem IG/FB e a parte 2 (14/12) depende dela estar antes. Sem alerta |
| 12:30 | produção diária (faz 14/12) | - | Rotina na nuvem. [FATO] 13:23 caiu no limite de 5 h junto com rodada extra e janela. 14/12 H não feito; 14/12 M sem agendamento | Trava fica presa até 5 h (tem_trabalho.py:77-80) e o vigia local foi morto por falta de memória: ninguém avisou |

### Segunda 14/12 (C 07:33, M 12:07, H 18:03)
| Hora | Vídeo | Rede | Quem / caminho (estado em disco, 14/12) | Se falhar |
|---|---|---|---|---|
| 07:33 | C 14 (Spot the clue p2) | YouTube | BUF agendado para 12:07 (slot antigo, 4 h 34 min depois do correto); commit "14/12 C: YouTube reagendado em PT" (E-IDIOMA dia PT). buffer.py:125-129 só aceita upload.mp4 no YouTube quando nasce_en; ver risco 7 | Atraso silencioso; se Buffer recusar upload_pt.mp4, cai em pendente_api com token vencido = não sai |
| 07:33 | C 14 | IG, FB | CHR "espera Chrome", horário 12:07 | Sem PC/Chrome: não sai; ordem p1 antes de p2 não é garantida |
| 12:00-12:55 | janela (14/12) | todas | Tarefa corrigida (acorda, roda na bateria). Mas yt_token venceu [FATO]: passo 1 (YouTube pendente) e passo 2 (fixados) falham; 3 (faixas) e 3b dependem do Chrome | Registra "janela perdida"; sem alerta |
| 12:07 | M 14 (gorjeta do carteiro) | YouTube/IG/FB | Pasta existe (commit 4c401ca) mas sem agendado.json [VERIFICADO: tem_trabalho "agendar: 2026-12-14_M"]. Hora do slot já na janela | Sai tarde ou não sai; se o 12:30 da nuvem não agendar, só a janela |
| 18:03 | H 14 | todas | NÃO existe. tem_trabalho: "produzir: 2026-12-14_H" [VERIFICADO] | A produção das 12:30 de 14/12 tem que escolher entre fazer H de hoje (2 h de folga) e os 3 + longo de 15/12 |
| 12:30 | produção diária (faz 15/12 + longo) | - | 4 vídeos de uma vez (3 shorts + longo 6-9 min). Há `_trava_extra.json` (diretor_extra_1312, pastas 15_M e 15_LC) criada às 16:16Z de 13/12 | Mesma tentativa que já bateu o limite de 5 h em 12/12 e 13/12 |

### Terça 15/12 (C 07:33, longo 11:00, M 12:07, H 18:03)
| Hora | Vídeo | Rede | Quem / caminho | Se falhar |
|---|---|---|---|---|
| 07:33 | C 15 | YouTube | BUF se couber (2 em 24 h); senão pendente_api só sobe quando a janela de 15/12 rodar (12:00), isto é, 4 h 27 min tarde (janela_chrome.md passo 1: "já público se o horário passou") | Token vencido: não sobe. Sem alerta |
| 11:00 | Longo 15 (L-LISTA, 16:9) | YouTube | Quarto vídeo do dia no YouTube: Buffer só aceita 2/24 h, logo só API. Tem que ser subido ANTES (janela de 14/12 às 12:00), mas o longo só nasce na produção das 12:30 de 14/12, depois da janela. Impossível pontualmente | Sai tarde (janela de 15/12) ou não sai. Longo de 6-9 min é o mais pesado para o limite de 5 h |
| 12:07 | M 15 | YT/IG/FB | BUF/CHR. Colide com a própria janela (12:00-12:55) | Corrida janela x Buffer, risco de duplicar |
| 18:03 | H 15 | YT/IG/FB | BUF/CHR | idem |

## Perguntas 3 e 5: corridas, trava e as saídas dos scripts

Rodados (só leitura):
- `python -X utf8 kit/tem_trabalho.py fila --agora 2026-12-13T07:00` (antes): `agendar: ['2026-12-13_M','2026-12-13_C']`, `retentar` com 4 YouTube (10_M, 11_C, 11_H, 11_M), comentários 42, exit 10. Motivo: agendado_ok só lê `meta_ig_fb`/`ig_fb` (tem_trabalho.py:31), mas C e M de 13/12 gravaram `ig` e `fb` (agendado.json). Um vigia que obedeça isso reagenda IG/FB que já estão no Buffer, gerando post duplicado (hoje já existe commit ff94e5d "normaliza chaves do agendado", falta ver se vale para as pastas novas e se o código foi corrigido).
- Estado atual (14/12, `python -X utf8 kit/tem_trabalho.py fila`): `produzir: ['2026-12-14_H'] | agendar: ['2026-12-14_M'] | trava: False | retentar: - | comentários: 42`.
  - Ou seja: produz H de HOJE, e a rotina das 12:30 deveria produzir 15/12. A triagem só olha hoje e amanhã (tem_trabalho.py:83-92) com a regra "amanhã é da madrugada", que é a rotina antiga das 03:37 (05_CONTINUIDADE.md tabela) e não a de 12:30. Dois relógios, duas verdades.
- `python -X utf8 kit/guardrails.py fila/<pasta>` nas 4 pastas: **trava com FileNotFoundError** neste PC (ffprobe/ffmpeg não estão no PATH: `which ffprobe` vazio; guardrails.py:131-135 não trata). Consequência real: o Órion LOCAL (janela/publicação) não consegue rodar o portão; só a nuvem consegue. Rodei com ffprobe/loudness neutros (script no scratchpad, sem tocar no kit) e leio só os itens que não dependem de mídia:
  | pasta | passou? (sem mídia) | avisos que NÃO bloqueiam |
  |---|---|---|
  | 2026-12-13_C | só falhas de mídia (artefato do ffprobe) | abaixo_do_qa 6,4 (mín 7,0); horario ok |
  | 2026-12-13_M | idem | abaixo_do_qa 6,2; estilo_escolha; gemini_grave: citou erro grave |
  | 2026-12-13_H | idem | abaixo_do_qa 6,4; horario 19:09 x slot 18:06; horario_ig_fb 19:09 x 18:06; molde_valida; gemini_grave |
  | 2026-12-14_C | idem | abaixo_do_qa 6,0; horario 12:07 x slot 07:33; horario_ig_fb idem; gemini_grave |
  Resumo: nenhum dos 4 teria BLOQUEIO real por conteúdo/horário; o que sairia é exatamente o que está no ar, inclusive horários errados e nota do Gemini abaixo do mínimo. Para mídia (resolução, duração, loudness) não há leitura possível neste PC.
- Trava de produção (`_trava_producao.json`, 05_CONTINUIDADE.md:16): é só convenção de prompt. tem_trabalho só a usa para "não produzir hoje" (tem_trabalho.py:91); nada impede a rotina das 12:30 e uma "rodada extra" de produzirem a mesma pasta. Há agora dois arquivos de trava (`_trava_producao.json` e `_trava_extra.json`), com tipos diferentes e ninguém lê o segundo no código. O horário da trava é lido tirando o fuso (`.replace(tzinfo=None)`, tem_trabalho.py:77): "Z" (UTC) vira horário de Brasília, então a trava vale 3 h A MAIS que o previsto. Trava só some quando o agente consegue apagar: se o limite de 5 h mata o agente (caso de 13/12 13:23), a trava fica de pé até 5 h depois e bloqueia a recuperação.
- Corridas:
  1. Janela 12:00 x M 12:07 / 12:13 (Buffer) x IG/FB E-MUSICA 12:07: a janela publica "já" itens cujo horário passou; se o Buffer também tem o mesmo vídeo agendado, duplica. M de 13/12 foi pelo Buffer em IG/FB (sem áudio em alta) contra a regra E-MUSICA; se a janela "corrigir" depois, republica.
  2. Produção 12:30 x janela (12:00-12:55 + até o atraso): mesma conta, mesmo limite de 5 h. [FATO] o limite de 13:23 derrubou as duas. A janela pode ocupar 55 min de uso com o comentarista respondendo 42 comentários (pior item em custo) e consumir o orçamento da produção que roda 30 min depois.
  3. Duas rotinas na mesma pasta: `_trava_extra.json` reserva 15_M e 15_LC, a rotina das 12:30 de 14/12 vai fazer 15/12 inteiro (C, M, H, longo). Sem regra de quem ganha.
  4. Push concorrente na branch fila: histórico recente mostra commits de vigia, produção e extra no mesmo dia (`git -C fila log`: d1facc8, 0beeb5c, ff94e5d, 4c401ca, b3b76de). Nada no kit usa `git pull --rebase` com retry; na quarta vez que dois agentes empurrarem juntos, um perde o push (e o handover de 12/12 já registra um push de ~100 MB de intermediários indevidos).
  5. Janela x tarefa local x vigia: o vigia local foi morto por memória [FATO]; não há supervisor.

## (b) Top 10 riscos por gravidade (P = probabilidade, I = impacto, 1 a 5)

| # | Risco | P x I | Evidência | Correção mínima |
|---|---|---|---|---|
| 1 | Limite de 5 h da conta derruba produção + extra + janela + vigia ao mesmo tempo, sem sinal; trava presa | 5x5 | [FATO] 13/12 13:23; log da janela "5-hour limit, resets 5:30pm" (logs/janela_2026-12-13.log); handover 12/12 (1ª tentativa parou 12:25) | (1) Orçamento: nunca 2 rotinas pesadas na mesma janela de 5 h (escalonar: produção às 12:30 e janela às 15:30; ver melhoria 1). (2) Antes de qualquer rotina, ler a quota; se restar < X, só avisar. (3) Aviso por e-mail/Telegram a partir de um script de 1 linha "watchdog" externo |
| 2 | Nenhum alerta para o Lucas quando algo morre (limite, memória, PC off) | 5x5 | [FATO] vigia morto por memória; 05_CONTINUIDADE.md depende de SendUserMessage de um agente vivo | Watchdog fora do Claude (tarefa do Windows ou GitHub Actions, sem modelo) que lê a fila a cada 30 min e manda Telegram/e-mail se um slot passou sem `publicado` |
| 3 | yt_token vence a cada 7 dias (OAuth em modo teste); pendente_api e comentários fixados param | 5x4 | [FATO] 14/12 invalid_grant; yt_oauth.json de 05/12 20:40 (VERIFICADO); não há script de teste/renovação no repositório (`grep yt_token` só dá docs) | Publicar o app OAuth (modo "em produção", sem verificação para uso próprio) ou agenda de reautorização a cada 6 dias com aviso no dia 5; script `kit/yt_saude.py` que testa o refresh e avisa |
| 4 | IG/FB só pelo Chrome (E-MUSICA): PC off, Chrome fechado ou limite = nada sai nas duas redes | 4x5 | agendado.json 13_H e 14_C; janela_chrome.md:3b; [FATO] 13_H não saiu | Para todo IG/FB, agendar SEMPRE no Buffer com a trilha da casa no horário; a janela só "troca por áudio em alta" se vier a tempo (inverte o padrão: sair primeiro, melhorar depois) |
| 5 | Janela às 12h é tarde para o que ela cobre (YouTube pendente do dia seguinte e Chrome para slots 07:33, 11:00, 12:07) | 5x3 | design de janela_chrome.md + PAUTAS.md:6-8; slots em guardrails.py:46-54 | Subir pendente_api no MESMO dia da produção (PC liga e roda `kit/yt_sobe.py` às 13:30 ou 21:00), ou mover a janela para 21:00 (véspera) e deixar o resto para 12:00 |
| 6 | Horários errados passam (H 13/12 19:09; C 14/12 12:07) porque guardrails só avisa e só olha meta.horario | 4x3 | guardrails.py:547-554; rodado: AVISO horario | Transformar `horario` e `horario_ig_fb` em FALHA e comparar também com agendado.json |
| 7 | E-IDIOMA PT x buffer.py: nos dias PT o YouTube deve receber upload_pt.mp4 mas buffer.py só deixa EN no YouTube quando nasce_en | 4x3 | buffer.py:125-129; idioma.py bloco_idioma devolve "pt" em 14 e 15/12 (rodado), buffer.py não importa bloco_idioma. Commit b3b76de "14/12 C reagendado em PT" mostra que precisou ser contornado | Chamar `bloco_idioma(data)` em buffer.py e guardrails.py e inverter a regra nos dias PT |
| 8 | tem_trabalho: chaves `ig`/`fb` não reconhecidas; "amanhã é da madrugada" desatualizado; nenhuma rotina de nuvem usa o mesmo critério | 4x3 | tem_trabalho.py:31, 83-92; rodado | Normalizar chaves na leitura (aceitar `ig`/`fb`) e incluir `dia_alvo` explícito = D+1 na triagem da produção das 12:30 |
| 9 | Guardrails não roda no PC (sem ffprobe/ffmpeg) e quebra com traceback | 5x2 | `which ffprobe` vazio; guardrails.py:131-135 | Instalar ffmpeg no PC (winget) e fazer ffprobe falhar fechado com mensagem; senão a janela/Órion local nunca tem portão |
| 10 | Buffer: limite de 2 posts/24 h aceita no agendamento e pode falhar na hora; 3 YouTube em 24 h (13_M 12:13, 13_H 19:09, 14_C 12:07) já estão agendados; ninguém lê o status depois | 3x4 | agendado.json 13_M obs "conferir se publica"; buffer.py não checa a quota nem lê o status depois do horário | Script `kit/buffer.py conferir` rodado às 13:00 e 19:00 (sem modelo) que lista posts com status erro e grava em `falhas`; ver o alerta 3 |

Menções que ficaram de fora do top 10: `_trava_producao.json` com UTC (3 h a mais); `buffer_key` não existe neste PC (`ls ~/.pipo`: só gemini_key), então o Órion local não consegue usar Buffer como retry; produção das 12:30 faz 3 shorts + longo na segunda (4 vídeos, o pior caso de limite de 5 h); 05_CONTINUIDADE.md ainda descreve a rotina de 03:37 / vigia 09:23-15:23-20:23 e contradiz PAUTAS.md (E-MUSICA "pausado desde 13/12" na linha 6 x ativo na 19 e em tem_trabalho.py:32); comentários: 42 pendentes e a regra "responder todos" custa o mais caro da janela.

## (c) Alertas que faltam
Todos sem modelo (script ou tarefa que não gasta limite de 5 h), enviando para o celular do Lucas (Telegram/e-mail):
1. **Slot sem publicação**: 10 min depois de cada slot (07:43, 12:17/12:23, 18:13), checar a fila e as 3 redes (Buffer GraphQL `posts` com status; YouTube `videos.list` quando houver token; Meta Graph API). Não saiu = mensagem "13/12 H IG/FB não saiu".
2. **Token do YouTube**: testar refresh todo dia às 08:00; avisar no dia 5 e no 6 após a autorização (data em yt_oauth.json) e na falha (invalid_grant).
3. **Buffer**: posts em status erro/failed ou fora de `scheduled` no horário.
4. **Rotina que morreu**: cada rotina grava `heartbeat.json` (hora, pasta, estado); se faltar após o horário + folga, avisa. Cobre limite de 5 h, memória e PC off.
5. **Janela perdida**: tarefa do Windows que, ao fim de 13:05, confere se existe log do dia com "fim ... codigo 0"; senão avisa (hoje o único aviso é o próprio claude -p, que não roda quando o limite estoura: logs/janela_2026-12-13.log).
6. **PC fora do ar**: ping/heartbeat do PC às 11:50; sem ele, avisa para ligar.
7. **Limite de uso**: se o log de qualquer rotina contiver "5-hour limit", gerar a mensagem com a hora de reset.
8. **Trava presa**: `_trava_*.json` com mais de 2 h sem commit novo na fila.
9. **Gate mole**: média Gemini < 7,0 ou `gemini_grave` ou horário fora do slot = linha no resumo diário (hoje só AVISO que ninguém lê).
10. **FB com 0 plays** depois de 6 h (hoje é passo manual 4c da janela).

## Custo (pergunta 4)
Sessões/agentes por dia (estimativa pelo handover de 12/12 e pelo desenho):
- 08:00 pautas: 1 sessão (+ pesquisador se faltar tema).
- 12:00 janela: 1 sessão grande + comentarista (42 comentários pendentes, "todos com pergunta de volta") + Chrome. Pode passar de 55 min.
- 12:30 produção: por vídeo, roteirista opus (~102 mil tokens), decupagem, produtor sonnet (155 a 238 mil), QA-Claude novo (81 a 101 mil), QA-Gemini (API), 1+ rodada de correção. Medido no handover: ~0,68 milhão de tokens para 2 vídeos; 3 shorts ~1,0 milhão; segunda-feira com longo ~1,5 milhão ou mais. Total por dia: 12 a 16 agentes. Na segunda (3 + longo) cabe mal dentro de 5 h e já falhou duas vezes.
- Vigia local (3 execuções por dia), publicação em lote, semanal: mais 4 a 6 sessões, mas a maioria "0 agentes" se a triagem for confiável.
Onde cortar sem perder qualidade:
1. Roteirista opus só no H e no longo; C e M com sonnet (regras AN1-AN7 já estão em arquivos), economia ~ 1/3 do custo de roteiro.
2. QA-Claude como agente novo só quando o QA determinístico (kit/qa_check.py, gancho.py, contrato_roteiro.py) apontar dúvida; hoje QA só técnico (PAUTAS.md:6, item 3), então o agente é redundante em ~70% dos casos.
3. Não rodar rodada de correção por nota do Gemini (já decidido); tirar também a rodada por "gemini_grave" automática.
4. Longo uma vez por semana em rotina separada (segunda 12:30 só faz o longo; os 3 shorts de terça vão na quarta-feira 12:30 de véspera... melhor: tirar o longo da rotina de shorts).
5. Comentários: responder em lote barato (haiku) com revisão por amostragem, em vez de agente completo com Chrome; 42 pendentes é a bola de neve.

## (d) 5 melhorias de maior retorno
1. **Escalonar o uso e separar o que gasta modelo do que não gasta (esforço: 1 dia).** Janela às 15:30 (ou 21:00) em vez de 12:00 colada na produção; produção 12:30 só com 3 shorts; longo em rotina própria em outro bloco de 5 h; trava vira lock com TTL de 2 h e o agente grava heartbeat. Efeito: acaba a queda simultânea de 13/12 13:23.
2. **Watchdog sem modelo + alerta no celular (esforço: 0,5 a 1 dia).** Script Python em tarefa do Windows (e/ou GitHub Actions) a cada 30 min: lê `fila/*/agendado.json`, status do Buffer, token do YouTube, logs da janela e heartbeats; manda Telegram/e-mail. Cobre alertas 1 a 9 acima. É a melhoria que mais reduz silêncio e custa zero de limite.
3. **Tirar o YouTube e o IG/FB do PC (esforço: 1 a 2 dias).** (a) Publicar o app OAuth (sai do modo teste) e criar `kit/yt_sobe.py` com refresh e aviso; (b) IG/FB sempre agendados no Buffer com a trilha da casa e a janela só troca o áudio quando der; (c) `pendente_api` sobe no mesmo dia da produção, não na janela do dia seguinte.
4. **Gate duro (esforço: 2 a 4 h).** guardrails: horário e horario_ig_fb viram FALHA (e comparam com agendado.json); `abaixo_do_qa` e `gemini_grave` bloqueiam ou exigem `aprovado_lucas`; buffer.py respeita bloco_idioma; fail-closed claro quando ffprobe falta; instalar ffmpeg no PC.
5. **Triagem única e consistente (esforço: 2 a 3 h).** tem_trabalho aceita `ig`/`fb`, assume o relógio de 12:30 (alvo = D+1 com `--alvo`), lê as duas travas com UTC correto e é a ÚNICA fonte para produção, vigia e janela; um teste em kit/testes cobre os 4 casos que quebraram em 12 a 14/12.

## Anexos de evidência (comandos rodados)
- `python -X utf8 kit/tem_trabalho.py fila --agora 2026-12-13T07:00|12:30` e `--agora 2026-12-14T12:30`, e sem `--agora` (14/12): saídas acima.
- `python -X utf8 kit/guardrails.py fila/2026-12-13_C` (e M, H, 14_C): FileNotFoundError ffprobe (guardrails.py:132). Reexecução com ffprobe neutro: só avisos acima.
- `python kit/idioma.py bloco_idioma 2026-12-13|14|15` = en | pt | pt; `slots_do_dia` 13/14/15 = 12:13/08:37/18:06 e 12:07/07:33/18:03 (M, C, H); `slot_longo(15)` = 11:00.
- Tarefa do Windows "PipoPop - janela 12h": antes DisallowStartIfOnBatteries=True, WakeToRun=False, LogonType Interactive; agora False/True. Limite de execução PT1H (mata a 13:00 se atrasar).
- `logs/janela_2026-12-13.log`: início 13:08:55 (perdida), 13:10:40 (limite de 5 h, saiu com código 1).
- `~/.pipo` só tem gemini_key (sem buffer_key); `yt_oauth.json` 05/12 20:40; `yt_token.json` último refresh 12/12 17:51 antes de vencer [FATO].
