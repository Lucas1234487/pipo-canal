# Arquitetura do Órion do PipoPop

## De onde veio
O Órion nasceu como orquestrador do dia de trabalho de programação (gerentes por frente, especialistas, guardas,
aposentadoria, lições, painel). Em 05/12/2026 o Lucas mudou o escopo: o Órion agora existe para fazer vídeos do
PipoPop. Do Órion antigo ficou **o método**; nada do conteúdo de trabalho veio junto (sem cards, PRs, pessoas, chats,
e-mails ou estado da empresa).

| Peça do método | No PipoPop |
|---|---|
| Orquestrador que renasce com estado compacto | Órion lê `docs/diretor/ESTADO.md` (gerado por `kit/estado.py`) |
| Gerente de frente dono do contexto | Gerente de vídeo, 1 por vídeo; Gerente do canal para publicação e métricas |
| Especialistas limpos a cada etapa | roteirista, produtor, qa-claude, publicador, analista, comentarista, pesquisador |
| Verificador novo, que não fez o trabalho | qa-claude novo a cada vídeo + QA-Gemini (outra família de modelo) |
| Guardas determinísticas com teste | `plugin/hooks/guard.py` e `regras.py`, testadas em `plugin/scripts/testes.py` |
| Aposentadoria por contexto | `regras.py`: 60% instrui, 70% ou compactou bloqueia até o handover |
| Base de lições com reincidência | `plugin/scripts/licoes.py`, estado em `orion/estado/licoes.json` |
| Agentes ao vivo no painel | `plugin/hooks/vivo.py` grava, `plugin/scripts/painel.py` mostra |
| Quadro | o próprio repo: fila, `dados/`, ESTADO, DECISOES_LUCAS, PENDENTE_LUCAS; `orion.py` só registra sessões e vetos |
| Júri de 3 modelos | descartado (caro); disputa de gosto se resolve com dado (EXPERIMENTOS) ou com o Lucas |

## Dois jeitos de o canal andar
1. **Sozinho (nuvem)**: as tarefas agendadas do Diretor (produção 03:37, vigia, semanal domingo 21:47) seguem como
   estão em `docs/sistema/03_CICLO.md`. O Órion não muda essas tarefas sem o OK do Lucas.
2. **Com o Lucas (Órion)**: ele pede na conversa, o Órion delega e o resultado entra na mesma fila, nos mesmos dados e
   nos mesmos handovers. Pedido para amanhã vira "Pedidos do Lucas" em `docs/sistema/PAUTAS.md`, que a produção da
   madrugada lê primeiro.

## Fluxo de um vídeo pedido na conversa
```
Lucas: "faz um C sobre X"
 → Órion: posse, confere trava e se o pilar/dia já tem pasta; escolhe pasta AAAA-MM-DD_P e horário (guardrails.SLOTS)
 → Gerente de vídeo (skill gerente-video)
     1. roteirista (Opus) → roteiro.json, fatos.md (2 fontes), roteiro_en.json; kit/gancho.py sem FALHA
     2. Órion mostra o roteiro ao Lucas só se ele pediu para ver; senão o gerente aprova pelas 5 perguntas (06_CRESCIMENTO)
     3. produtor (Sonnet) → cenas, som, render, compose, qa_check, upload.mp4, faixa EN, meta.json
     4. QA: kit/gemini.py (plateia + pronúncia) e qa-claude NOVO → CORRIGE volta 1 vez ao produtor (SendMessage)
     5. kit/guardrails.py = 0 → pasta na branch fila, kit/dados.py video, bilhete
 → publicação (skill publicar): API do Órion local (YouTube e Instagram) → Buffer → Chrome pessoal; kit/dados.py post
 → Órion: 3 linhas ao Lucas (o que saiu, horário, o que não deu)
```

## Por que gerente é sessão e não subagente
Subagente não abre subagente. Quando o app oferece abrir sessão (`start_session`), o gerente vira uma sessão
"Gerente <pasta>" com o brief da skill `gerente-video`, e ele dispara os agentes. Quando não oferece, o Órion roda o
mesmo playbook, mas cada etapa pesada continua num agente, e o Órion só guarda caminhos de arquivo. Em lote (3 vídeos),
um vídeo por vez.

## Estado do Órion (`orion/estado/`, fora do git, exceto as lições)
| Arquivo | Conteúdo | Quem escreve |
|---|---|---|
| `licoes.json` | lições do Órion (ativa, garantida, aposentada; reincidências) | `licoes.py` |
| `sessoes.json` | gerentes abertos: papel, pasta, id, status, handover | `orion.py sessao` |
| `vivo.json` | agentes rodando e terminados hoje | `hooks/vivo.py` |
| `guardas-estado.json` | contexto por sessão, compactação, adiamento, agentes do dia | hooks |
| `guard-log.jsonl` | toda decisão das guardas | hooks |
| `handovers/` | handovers de gerente (o do Órion vai para `docs/diretor/handovers/`) | skill aposentar |

Limites em `orion/config.json`. Painel gerado em `orion/painel/index.html` (`painel.py`).

## Guardas
| Gancho | Evento | O que faz |
|---|---|---|
| `guard.py agente` | PreToolUse Agent/Task | Haiku nega; Fable pergunta; agente pronto sem `model` nega; passou do teto de agentes do dia pergunta |
| `guard.py shell` | PreToolUse Bash/PowerShell | `git add -A/./-u`, `commit -a`, push forçado, segredo no comando, `git add` de arquivo de segredo, `buffer.py agendar` sem `--pasta`, apagar vídeo da fila: nega |
| `guard.py escrita` | PreToolUse Write/Edit | conteúdo com cara de chave fora de `~/.pipo/`: nega |
| `guard.py chrome` | PreToolUse Chrome | site de trabalho: nega; fechar aba: pergunta (login fica aberto) |
| `guard.py envio` | PreToolUse Gmail | e-mail em nome do Lucas: pergunta |
| `regras.py inicio` | SessionStart | injeta lições ativas, gerentes ativos e a ordem de posse; marca compactação |
| `regras.py prompt` | UserPromptSubmit | ordem de aposentar; "adiar aposentar"; lembrete de veto e de lição |
| `regras.py pre` | PreToolUse trabalho | ≥ 70% ou compactou sem handover: nega Agent e edição fora dos handovers |
| `regras.py stop` | Stop | ≥ 70% sem handover: o turno continua até o handover |
| `vivo.py` | SubagentStart/Stop | agentes ao vivo para o painel (nunca bloqueia) |

Toda guarda falha fechada na dúvida de segurança (segredo, apagar vídeo) e aberta no resto (nunca trava o canal por
erro do próprio gancho).
