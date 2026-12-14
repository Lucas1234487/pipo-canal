# Auditoria 1 de 12/12: consistência das regras (auditor independente; nada foi consertado, commitado ou publicado)

Escopo lido: PAUTAS.md (pedidos de 12/12), nucleo.md, juiz.md, decupagem.md, textos_por_rede.md, nucleo_longo.md, cartão spot-the-clue, QA_claude.md, EXPERIMENTOS.md, longos/README.md, prompts/*.md, aval/README.md, guardrails.py, idioma.py, funil.py, story_loop.py, biblioteca.py, decupagem.py, gancho.py, contrato_roteiro.py, tem_trabalho.py, fila/ de 13 e 14/12.
LIMITE DA AUDITORIA: a ferramenta RemoteTrigger NÃO está disponível para este auditor; os prompts na nuvem (trig_01YFehW6mXcaBeE2VLdHBV1o e trig_01CdrBhPJ5S23v5HiwEL9G4A) NÃO foram lidos. Tudo sobre horários da nuvem vem dos docs (PAUTAS.md, aval/README.md, janela_chrome.md, rodada_validacao_1212.md). Alguém precisa conferir se o prompt da nuvem (12:30 / 08:00) bate com o que está abaixo.

## (a) Top 10 problemas por gravidade

### 1. O portão do longo reprova o longo de 6 a 9 min (a regra nova de 12/12 não chegou ao código que barra)
- kit/guardrails.py:278 `LIMITES_LONGO["duracao"] = (480.0, 720.0)` (8 a 12 min) e :321 FALHA `duracao:`; kit/gancho.py:86 `PALAVRAS_LONGO = (1000, 2100)` (FALHA fora disso, "8 a 12 min"). Só kit/decupagem.py:65 `DUR_LONGO = (360, 540)` foi mudado.
- Consequência: o 1º longo (15_LC), se tiver 6:00 a 7:59, leva FALHA no guardrails; se tiver 9:01 a 12:00, FALHA na decupagem. Só passa entre 8:00 e 9:00. Um roteiro de 6 min (LX2: ~850 a 950 palavras) leva FALHA do gancho por ter < 1000 palavras. O produtor vai "corrigir" o portão ou esticar o vídeo (o contrário do que o Lucas pediu: "nunca esticado").
- Correção mínima: guardrails.py:278 -> `(360.0, 540.0)`; gancho.py:86 -> `(800, 1450)`; textos "8 a 12 min" em guardrails.py:~273/282, gancho.py:87/~118, longos/README.md linhas 24-26, espinha_longo.md:41. Teste: test_portao_longo.py com 400 s deve passar e 100 s falhar (hoje usa 480 s, que passa por acaso).

### 2. Os 2 formatos de longo do Lucas (L-LISTA, L-ENSAIO) não existem para o contrato; o portão exige gênero do índice antigo
- contrato_roteiro.py (checa_longo, ~l.173-181): `contrato_longo.genero` tem de estar em cartoes_longo/INDICE.md (22 gêneros "cenário"; não há `l-lista` nem `l-ensaio`; ls de cartoes_longo/ confirma). tipo `oC`. kit/decupagem.py exige 4 a 6 capítulos de conteúdo (CAPS_CONTEUDO) enquanto L-LISTA tem "8 a 12 itens"; valida_longo também exige `capitulos.json` + `decupagem_capNN.json` com Pipo/cast/cenário, que a "virada sem cenário" dispensa.
- Consequência: o produtor do 15_LC escolhe um gênero falso (ex.: unbelievable-coincidences) só para passar, ou o portão trava e a rodada "para depois de 2 tentativas". A regra "sem cenário" também colide com o motor decupagem (cast igual, `lugar` etc.).
- Correção mínima: criar cartoes_longo/l-lista.md e l-ensaio.md, linhas no INDICE.md (tipo oC) e aceitar em decupagem.valida_capitulos que cada capítulo agrupe 2 a 3 itens da lista (ou registrar que "8 a 12 itens = 4 a 6 capítulos de 2 itens").

### 3. IG/FB dos vídeos de 13 e 14/12 ficam presos em "espera Chrome" e a janela das 12h não os publica
- fila/2026-12-13_H/agendado.json e 2026-12-14_C/agendado.json: `"ig_fb": {"publicado": false, "motivo": "E-MUSICA: espera Chrome"}`. EXPERIMENTOS.md:29 pausou o E-MUSICA, mas textos_por_rede.md:38 ainda manda esperar o Chrome e PAUTAS.md:19 (11/12) idem. docs/diretor/prompts/janela_chrome.md (passos 1 a 6) NÃO tem passo "publicar IG/FB marcado `ig_fb.publicado=false`"; o passo 4c só republica FB com 0 plays DEPOIS de publicado.
- Consequência: H 13/12 (IG/FB 19:09 de 13/12) e C 14/12 (IG/FB 12:07 de 14/12, parte 2 do Spot the clue) não vão ao ar no Instagram/Facebook; a janela de 13/12 é 12-13h e o H de 19:09 já passou do horário da pasta; e a parte 2 pode sair sem a parte 1 no IG. Ninguém é dono disso.
- Correção mínima: em janela_chrome.md, novo passo 1b: "toda pasta com `ig_fb.publicado=false` e horário já passado ou até 18h: sobe `upload_pt.mp4` no Meta Business Suite e marca `publicado:true`"; e apagar/atualizar textos_por_rede.md:38-39 e PAUTAS.md:19 ("E-MUSICA pausado: IG/FB vão pelo Buffer com a cama"). Rever os 2 agendado.json de hoje à mão.

### 4. Vídeos de 13 e 14/12 saíram em slots ERRADOS da grade CEDO e o portão só dá AVISO
- 2026-12-13_H: YouTube e IG/FB 19:09 (grade ORIGINAL de domingo); a CEDO diz H dom 18:06. 2026-12-14_C (parte 2): 12:07; a CEDO diz C seg 07:33 e 12:07 é o slot do M de 14/12 (que ainda será produzido): 2 vídeos no mesmo minuto. guardrails.py:~552-557 `horario` fora do slot = só `R.aviso`.
- Consequência: a grade CEDO (experimento "todos, 13/12 em diante") nasce contaminada; o E-grade não separa; 2 posts no mesmo horário.
- Correção mínima: guardrails.py (bloco `horario`, ~l.552): trocar `R.aviso` por `R.falha` para vídeo com data >= CEDO_DESDE (exceto `meta.horario_motivo` escrito). Reagendar 13_H e 14_C à mão.

### 5. E-IDIOMA começa em 14/12 e o 14_C já saiu EN; o resto do dia 14/12 está definido por duas rotinas diferentes
- idioma.bloco_idioma: 14-15/12 = PT no YouTube. fila/2026-12-14_C/meta.json: `experimento_idioma: None`, YouTube via Buffer em EN. rodada_validacao_1212.md manda o 14_M ser "PT com cama". Mas o aval/produção das 12:30 de 13/12 "faz o DIA SEGUINTE" (14/12) e o 14_M da validação está pendente: duas rotinas (validação + produção 12:30) disputam 14_M, com trava.
- Consequência: o bloco PT 14-15 tem um vídeo EN dentro (dado sujo), ou o 14_M é produzido 2 vezes (gasto).
- Correção mínima: no prompt/trava, declarar "se a pasta já existe ou a trava está ativa, a produção 12:30 não refaz"; e marcar 14_C como `experimento_idioma: "en"` (fora do bloco) no EXPERIMENTOS.md.

### 6. Regras de 12/12 que mudam a mesma coisa em arquivos diferentes e se contradizem
- (a) **Narrador:** nucleo.md I2 "Varie entre vídeos" (só exceção de série) x specs/G2_roteiro.md:8 "Voz do narrador variada ... Não repita a mesma voz" x longos/README.md (Original) "Narrador com voz variada pelo tema" x nucleo_longo.md:64 exemplo com `en-US-ChristopherNeural` (o LN1 manda Andrew) x fila/13_C (Christopher) e 13_H (Andrew). O Lucas disse "1 narrador fixo do canal"; só os longos e as séries foram fixados. Nenhum código cobra: contrato_roteiro.py:184-189 só confere "está na lista de VOZES".
- (b) **Loop x cartão final:** nucleo L1 "sem cartão final" x F7 "cartão NEXT MONDAY nos últimos 1,5 s" x F6 "pula + pisca + estouro no último ~1 s" x F3 "gesto + pergunta nos últimos 1,5 s" x "último quadro repete o quadro 0". Quatro coisas disputam o último segundo de um short de 20 s.
- (c) **Story loop:** espinha_20s.md ("opcional no C/M; o juiz cobra o item 15 só quando o campo existe") x story_loop.py:14 `FASE_FALHA=True` (FALHA no C/M sem loop) x juiz.md (8 itens, não tem item de story loop).
- (d) **Spot the clue (mesmo arquivo):** linha 11 "A Pipo estoura quando a pista aparece" x bloco IMPARCIALIDADE "A Pipo não estoura na pista"; linha 6 a promessa "One detail gives it away" e "Answer in part 2" (a regra G4/nucleo proíbe "part N" falado; aqui está só na tarja, ok) mas o teste "o juiz lê a parte 1 sem saber o culpado" não existe em juiz.md.
- (e) **AN2b x espinha_20s:** mito >= 40% (8 s de 20) com 2-3 provas + virada x espinha E20 (Ki 0-2, Shō 2-9, Ten 9-18) x "pico até 10 s" do juiz item 3 x AN9 (C = história com personagem) x 66 palavras: não cabe e ninguém disse qual cede.
- Correção mínima: escolher UMA hierarquia no nucleo.md ("F6 vence: o último 1 s é só assinatura; a pergunta F3 vai antes e F7 aparece em tarja pequena nos 2 s anteriores"), apagar G2_roteiro.md:8 e o "voz variada" do README dos longos, trocar o exemplo de nucleo_longo.md:64 para Andrew, e atualizar espinha_20s.md.

### 7. Documentos que ainda mandam esperar o Chrome / rotina da madrugada (regras antigas contradizendo as de 12/12)
- PAUTAS.md:19 (11/12 "ADIANTAR até sábado ... lote 2 e E-MUSICA: kit/batida.py antes do render; IG/FB 'espera Chrome'") e :21 (E-APRES, E-FUNIL) ainda no topo de "Pedidos do Lucas (prioridade)". textos_por_rede.md:31-39 (E-FUNIL e E-MUSICA como se estivessem ativos). EXPERIMENTOS.md:28 (E-MUSICA "TODOS os vídeos") só é desmentido na linha 29. orion/ARQUITETURA.md:23 e rodada_validacao_1212.md:21 ainda falam "produção 03:37"; tem_trabalho.py:~83 "amanhã é da madrugada". ESTADO.md repete o pedido 12/12.
- Consequência: o agente de produção lê PAUTAS.md em primeiro lugar e pode rodar `kit/batida.py` e marcar `e_musica.ig = em_alta` (foi exatamente o que aconteceu em 13_H e 14_C: `e_musica.ig: em_alta`). Isso gera o problema 3.
- Correção mínima: mover PAUTAS.md:19 e :21 para "Pedidos atendidos/pausados"; no topo de textos_por_rede.md "E-FUNIL e E-MUSICA PAUSADOS desde 13/12"; guardrails: FALHA se `meta.e_musica.ig == "em_alta"` com data >= 2026-12-13.

### 8. Buffer 2 posts/24 h no YouTube: o 3º post do dia depende do PC ligado e sai depois do horário
- Grade CEDO D+1 07:33, 12:07, 18:03 + H do dia anterior 18:03: toda janela móvel de 24 h tem 3 posts; o 3º vira `pendente_api` TODO DIA. janela_chrome.md passo 1 (12:00-13:00) sobe pela API "privado + publishAt, ou público se o horário passou". Se o pendente for o C 07:33 (ou M 12:07 se a janela atrasar), ele sai às 12h (horário errado, sem slot). PAUTAS.md:17 diz que a API vai "no mesmo dia" (nuvem), janela_chrome.md diz que quem sobe é o PC local; yt_token.json mora no PC (memória do projeto) e 13_C foi agendado por api_direta numa sessão que tinha o token (rodada de validação local). O prompt da nuvem pode não ter o token.
- Também: se o PC estiver desligado ou o Chrome fechado às 12h, "janela perdida", sem retry até o dia seguinte; o pendente do dia sai atrasado 24 h (viola a grade) ou nunca. Não há alarme no handover se `pendente_api` envelhecer.
- Correção mínima: (1) decidir e escrever em UM lugar qual pilar é o pendente (sugestão: sempre o H 18:03, que a janela das 12h ainda alcança); (2) guardrails/`kit/buffer.py`: ao agendar, se já há 2 YT nas 24 h em volta, gravar `youtube.via="pendente_api"` com horário e pilar, nunca agendar o C como pendente; (3) kit/tem_trabalho.py: acrescentar à triagem "pendente_api com horário < agora" como alerta no ESTADO.

### 9. Aval 1x/dia: o fluxo existe só no papel (nenhuma rotina grava, lê ou barra) e a 1ª aplicação colide com o que já está na fila
- docs/diretor/aval/ só tem o README (nenhum AAAA-MM-DD.md). Nenhum arquivo do kit/ lê `aval` (grep em kit/: só nomes de "avaliacao"). A produção 12:30 "lê o arquivo", mas `pendente` segue como `ok`: com Lucas sem responder, "segue sozinha" (o que o próprio Lucas reprovou hoje). A nova semente é a rodada de pautas 08:00 de 13/12 -> aval de 14/12, mas 14/12 já tem o C (parte 2) e o 14_M da validação; e 13/12 não tem aval (os vídeos foram feitos antes). O ep. 2 do Spot the clue "no próximo dia com H livre" não está no aval.
- Também: a produção às 12:30 do dia D faz D+1 e o C de D+1 sai 07:33; o aval do Lucas (até 12:00) tem 19 h de folga; mas a tabela do aval cria `troca` -> "refaz o tema", e não diz quem refaz quando a troca chega depois das 12:30 (o vídeo já foi produzido e agendado nas 3 redes).
- Correção mínima: kit/aval.py (novo) com `le(dia)` e `checa(pasta)`: o guardrails dá FALHA se o tema do roteiro.json não consta no aval do dia com status ok/pendente, e FALHA com `troca` não atendida; e 1 linha em aval/README.md: "troca depois das 12:30 = veto (segurar.json) + reproduzir".

### 10. Trava de produção com fuso errado e o vigia parado nas regras antigas (testes velhos escondem isso)
- kit/tem_trabalho.py:69 `fromisoformat(...["inicio"]).replace(tzinfo=None)`: a trava de hoje (`"2026-12-12T20:53:00Z"`) vira "20:53" local em vez de 17:53 BRT; `trava_ativa` dura 5 h mas conta a partir de 20:53 -> fica ativa até 01:53 BRT (8 h reais). Se a rotina das 03:37 ou a das 12:30 depender da trava, uma trava "Z" bloqueia 3 h a mais; trava "-03:00" (como no doc) funciona. Três formatos convivem.
- test_guardas.py::test_vigia_manha_produz_pilar_faltando e test_idioma.py::test_vigia_usa_braco_tarde e 4 testes de slots esperam a grade de 07/12 (20/21/22h); a grade CEDO os deixou vermelhos sem que ninguém notasse, logo não há teste que proteja `slots_do_dia`/`slot_longo` da grade nova (só o 'terça 11:00' passa).
- Correção mínima: tem_trabalho.py:69 usar `astimezone(ZoneInfo("America/Sao_Paulo"))` antes de `replace(tzinfo=None)`; atualizar os 6 testes para a grade CEDO (`slots_do_dia(date(2026,12,14)) == ["12:07","07:33","18:03"]`, sábado `["12:13","08:37","18:06"]`).

## Outros achados (menores)
- Duração: guardrails LIMITES duracao C/M 15-30 s e H 45-75 s; AN2b/AN9/F6/F7 empilham elementos num C de 20 s. Nenhum teste mede se cabe (66 palavras EN).
- `--todas` do guardrails ignora pastas de longo (regex `_[MHC]$`).
- nucleo_longo.md "Vale/Adaptados/Suspensos" não diz se F6 (assinatura "em todo vídeo, short e longo") vale no longo; LF2 diz "gesto na direção do elemento de vídeo", F6 diz "pula+pisca"; decupagem.py:506 exige `gesto_final` mas não que seja pula+pisca.
- juiz.md item 3 ("pico até 10 s") x AN2b (mito 40%, virada tardia): o juiz reprova o que a AN2b pede.
- longos/README.md: a tabela "Grade (3 por semana)" e "Original (terça e sexta)" continuam inteiras ("suspensas" só numa linha); a grade 16:9 8-12 min está repetida em 5 lugares.
- A "régua é o público" (AN7) coexiste com `nota_gemini_min=7.0` e `NOTA_DISPENSA_QA=7.5` em guardrails.py: nota baixa vira AVISO/gatilho de QA; QA_claude.md diz "nota do Gemini não trava". Coerente se QA só técnico, mas o gatilho `gatilhos_qa` ainda chama o QA por nota < 7,5 (custo).
- 13_H e 14_C: o Lucas pediu "vai ao ar para comparar" mesmo reprovados; sem `segurar.json` OK, mas nenhuma marca no meta.json (`reprovado_lucas`) impede que entrem na média do placar como se fossem exemplos de regra nova.
- idioma E-IDIOMA: "dia de bloco PT o YouTube recebe upload_pt.mp4 COM a cama" mas o produtor das 13/12 não sabe a cama (E-MUSICA pausado) - confirmar que o compose coloca a cama em `upload_pt.mp4` quando `e_musica.ig` está ausente.

## (b) Regras de 12/12 SEM DENTE (escritas, mas nenhum código ou checagem barra)

| Regra | Existe checagem que BARRA? | Checagem mínima proposta (arquivo e função) |
|---|---|---|
| AN1 (1º segundo estranho) | Parcial: gancho.py 1ª frase/2ª pessoa; guardrails `quadro1` exige texto de 3+ palavras até 0,3 s (isso até contradiz G1 "nunca infográfico"). A "cena mais estranha" não. | Campo `roteiro.json.quadro0_estranho` (1 frase) e FALHA se vazio (gancho.py `checa`). O juiz continua dizendo se é estranho. |
| AN2 (mito -> verdade) | NÃO | gancho.py: C com `"formato": "mito_verdade"` exige `mito` (1ª fala afirma), `verdade` e `prova_crenca`; FALHA se falta. |
| AN2b (mito >= 40%, 2-3 provas) | NÃO | roteiro.json `mito: {ate_s, provas: [..]}` e checar `ate_s / duração >= 0,4` e `len(provas) >= 2` (gancho.py, nova função `checa_mito`). |
| AN3 (situação inusitada) | NÃO (só o juiz) | Aceitar só no juiz; nada automático é viável. |
| AN4 (polêmica leve, pergunta abre 2 lados) | NÃO | M com `"polemica": true` exige `lados: [a, b]` no roteiro e a pergunta final ligada (gancho.py). |
| AN5 (React, direito autoral) | NÃO | `react` no contrato: `midia_licenca` obrigatória (kit/licencas.py `validar`) ou `recriado_2d: true`; trecho de viral <= 5 s e crédito em `descricao` (guardrails.py). |
| AN6 (gaveta por rede) | Parcial: guardrails exige `titulo_pt`/`descricao_pt` | Nada por rede para "chamada final": guardrails `textos_por_rede` com `comentario_fixado_pt` e `comentario_fixado` diferentes. |
| AN7 (régua é o público) | N/A (decisão de processo); `nota_gemini_min` e `NOTA_DISPENSA_QA` seguem no guardrails.py. | Documentar no handover; remover `NOTA_DISPENSA_QA` quando o Lucas confirmar. |
| AN8 (`pra_quem`) | NÃO. contrato_roteiro.py:91 cobra `pra_quem_manda` (campo do contrato antigo), NÃO `pra_quem` raiz; 13_C, 13_H e 14_C (feitos hoje) não têm `pra_quem` e passam. | contrato_roteiro.CAMPOS: trocar/aceitar `pra_quem` e FALHA se vazio, para datas >= 2026-12-13; e conferir que ele aparece no título ou no 1º/2º trecho de fala. |
| AN9 (C é história, nada de lista) | NÃO | roteiro C: `personagem` e `virada` no `story_loop`; FALHA se C sem personagem em `elenco` (decupagem tem `elenco`). |
| P0 (Pipo não fala) | SIM (`contrato_roteiro._pipo_fala`) | OK. |
| P1 (Pipo curiosa e cética) | NÃO | decupagem: `pipo.reacao` nos trechos MITO/PROVA/VERDADE com os valores `duvida/aproxima/espanta` (decupagem.py `checa_pasta`, lista fechada). |
| F6 (assinatura pula+pisca+estouro) | NÃO. decupagem.py:515 só exige `gesto_final` (qualquer um); nenhum teste procura `pula`/`pisca`/`estouro` | decupagem.py: FALHA se `pipo.gesto_final != ["pula","pisca"]` (ou a string) e `sfx` do último trecho sem `estouro`; vale também no longo. |
| F7 (próximo episódio em série) | NÃO | guardrails/gancho: se `meta.serie` existe, `roteiro.tela_final.proximo` obrigatório com "NEXT/SEGUNDA". |
| Biblioteca fixa de lugares | NÃO. kit/biblioteca.py só LISTA (nenhuma `valida`); decupagem.py não confere `lugar` contra o catálogo, nem `lugar_novo_motivo`, nem "1 por semana". test_biblioteca.py só testa a leitura. | kit/biblioteca.py `valida(decupagem, semana)`: FALHA se `lugar` fora do catálogo e sem `lugar_novo_motivo`; contar `dados/` por semana ISO e FALHA no 2º. Chamar de decupagem.checa_pasta. |
| Centro livre, sem barras laterais | NÃO (QA_claude.md e decupagem.md só dizem "proibido"; qa_check.py não olha as colunas laterais) | qa_check.py: medir luminância/variância nas faixas x<8% e x>92% de 5 quadros do upload.mp4 vs o centro; AVISO/FALHA se faixa chapada em >= 80% dos quadros. Mínimo: FALHA se `decupagem.json` tiver elemento `tipo` faixa/cortina/vinheta. |
| Spot the clue imparcial | NÃO. Nenhum código lê o cartão; não existe `culpado sorteado` (grep sem resultado), nem `tempo_de_tela` por suspeito, nem narrador sem "look closer". verbo_proibido (F4) só cobre verbos de pedido. | contrato_roteiro: para `serie.id` clue-*, FALHA se `culpado` não está em `sorteio` (seed gravada) e FALHA em falas com regex ("you'll think", "look closer", "notice", "but wait"); decupagem: tempo de tela dos 3 suspeitos +-1 s e `pista_decisiva` 1 aparição. Juiz: item de "quem foi?" às cegas. |
| `pra_quem` / identificação | ver AN8 | |
| Aval 1x/dia | NÃO | Ver problema 9 (kit/aval.py). |
| Teste "eu acreditava" (prova de crença) | NÃO. kit/pauta.py checa só `tendencia` e `atencao`; nada de `prova_crenca` | pauta.py: C/M com `"mito"` exige `pauta.prova_crenca: {tipo, numero|fonte}` (busca, views, ditado); FALHA se vazio. |
| Charme | NÃO. `pipo_charme` não existe em nenhum .py; sem teto de 1/semana, sem checagem de criança no elenco, sem lista de termos sexuais em título/descrição, sem "coluna charme" lida, sem `poses` no kit2d (a 1ª vez cria). | guardrails.py: se `meta.pipo_charme`: contar na semana ISO (dados/videos.jsonl) <= 1, FALHA se `elenco` tem criança, FALHA em termos (lista curta) em titulo/descricao, FALHA se o aval daquele tema não está `ok`. |
| Story loop | SIM agora (story_loop.py FASE_FALHA=True, FALHA nos 3 pilares). Mas: chamado só por gancho.py; checa campos não vazios, não se o loop FECHA antes do fim nem se `novo_gancho` abre o seguinte; e espinha_20s.md ainda diz "opcional". | story_loop.py: conferir `ate_s` crescente e < duração; `novo_gancho` do último = 1ª fala (loop L2). |
| QA só técnico | Parcial: o texto do QA_claude.md mudou, mas guardrails.py:~655-663 ainda trata REPROVA como `abaixo_do_qa` e gatilho por nota < 7,5; o qa_claude.md não é validado contra "sugestões não travam". | guardrails.py: se o qa_claude.md trouxer CORRIGE sem item da lista dura, tratar como APROVA com aviso (regex de "gosto"). |
| 1 longo/semana (terça) | SIM (`LONGOS = {1: ...}` e slot_longo; teste no test_idioma) | Falta: bloquear 2º longo na mesma semana ISO (guardrails.checa_longo). |
| Grade CEDO | Só AVISO (problema 4). | R.falha para datas >= 2026-12-13. |
| Narrador fixo (longos e séries) | NÃO | contrato_longo.narrador == idioma.VOZ_PADRAO["en"]; em roteiro com `serie`, `voz == VOZ_PADRAO` (gancho.py/contrato_roteiro.py). |
| E-IDIOMA | Parcial: `meta.experimento_idioma` não é exigido; idioma.bloco_idioma existe. | guardrails: dia de bloco PT e `experimento_idioma != "pt"` -> FALHA para YouTube. |
| Janela do Chrome | Sem checagem; o agendado.json não tem campo de "passo da janela feito" | Cada passo grava `janela.<passo>: data` no agendado.json; vigia alerta se `publicado:false` com mais de 24 h. |
| Meta inscritos (convite na descrição/fixado) | NÃO | guardrails: `descricao` e `comentario_fixado` do YouTube contêm "subscribe" (palavra) e NÃO no roteiro (F4). |

## (c) Resultado dos testes (python -X utf8, cada função test_* chamada; 19 arquivos em kit/testes)

Passam inteiros: test_batida (4), test_biblioteca (2), test_compilado_cortes (13), test_decupagem (16), test_formato (7), test_funil (6), test_legenda (21), test_licencas (4), test_longo (16), test_pauta (5), test_pronuncia (8), test_story_loop (7), test_texto_humano (4).

Falham / não rodam:
| Arquivo | Resultado | Causa | Classe |
|---|---|---|---|
| test_contrato_roteiro | 12 ok, 1 FALHA: `test_gancho_chama_a_checagem` ("M sem story_loop") | story_loop.py:14 `FASE_FALHA=True` desde c46a881: o fixture do teste não tem `story_loop`; o commit atualizou só test_story_loop.py | TESTE DESATUALIZADO pela regra de 12/12 (o código está certo) |
| test_guardas | 41 ok, 1 FALHA: `test_vigia_manha_produz_pilar_faltando` | espera a grade EUA de 07/12 (M 20h, C 21h, H 22h); `slots_do_dia` hoje devolve a grade ORIGINAL/CEDO | TESTE ANTIGO (desde 08/12) |
| test_idioma | 17 ok, 7 FALHAS: `test_generos_lidos_do_indice` (espera `set(g)==_TOP22_RESERVA`; o INDICE real tem 24 gêneros: + spot-the-clue e logic-puzzle), `test_gancho_en_passa_e_cobra_voz` (story_loop FALHA no fixture), `test_slots_novos_e_teste_de_horario` (grade de 07/12; o commit d3e1db9 corrigiu só as linhas de slot_longo), `test_vigia_usa_braco_tarde`, `test_braco_errado_e_slot_errado_avisam`, `test_sem_shorts_falha_e_ig_fb_fora_da_noite_avisa`, `test_video_en_completo_passa_nas_checagens_de_idioma` (grade/horário de 07/12 e pasta fake sem upload.mp4) | 4 por grade antiga, 1 por story_loop, 1 por catálogo de gêneros crescido (spot-the-clue de 11/12) | TODOS TESTES DESATUALIZADOS; nenhum é bug do código. Mas por isso nada protege a grade CEDO (problema 10) |
| test_portao_longo | 2 ok, 7 FALHAS (`FileNotFoundError` em ffprobe/ffmpeg) | este PC não tem ffmpeg/ffprobe no PATH (só roda na nuvem) | AMBIENTE; porém ainda usa 480 s (8 min): não prova o 6 a 9 min (problema 1) |
| test_gemini | não importa: `No module named 'pytest'` | AMBIENTE | não é bug |
| test_musica_ambiente | não importa: `No module named 'cairo'` (pycairo) | AMBIENTE (conhecido: PC sem pycairo) | não é bug |

Resumo: 0 bugs do código achados por testes; 9 testes desatualizados (3 pelo story loop de 12/12, 5 pela grade CEDO/EUA, 1 pelo catálogo), 7 que só rodam na nuvem (ffmpeg), 2 arquivos sem dependência. Os bugs de verdade estão nos problemas 1 a 10, que NENHUM teste cobre.
