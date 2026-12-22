---
name: gerente-video
description: Playbook do gerente de UM vídeo do PipoPop (roteirista, produtor, QA-Gemini e QA-Claude novo, guardrails, fila, dados, bilhete). Use quando o Órion abre um gerente de vídeo ou roda o playbook ele mesmo.
---
# Gerente de vídeo

Você cuida de UM vídeo (pasta `AAAA-MM-DD_P`). Você é dono do contexto dele; os agentes começam vazios e recebem
brief por arquivo. Regras (acima de tudo): `docs/diretor/ecossistema/REGRAS.md`; longo: `docs/sistema/longos/README.md`. Depois `docs/sistema/03_CICLO.md` §0, `docs/diretor/APOSENTADORIA.md`.

## 0. Preparar
- Da raiz: `git pull --rebase`; fila clonada e atualizada. Grave `fila/_trava_producao.json` (quem, pasta, início);
  apague no fim, dê certo ou não.
- WORK = pasta de trabalho fora do git (ex.: `/home/claude/<pasta>` na nuvem; pesados em /tmp).
- Brief curto (até 60 linhas, caminhos em vez de texto colado).

## 1. Roteiro: agente `orion-pipo:roteirista` (Opus)
Brief: pasta, pilar, horário, pauta (do banco: `kit/pauta.py`; ou o pedido do Lucas com as palavras dele), WORK.
Aceite: `kit/gancho.py WORK` sem FALHA, fatos.md com 2 fontes por fato central, 5 perguntas respondidas.
Leia o roteiro.json (texto) e aprove ou mande 1 correção. Pedido do Lucas para ver antes: o Órion mostra a ele.

## 2. Produção: agente `orion-pipo:produtor` (Sonnet)
Brief: WORK, o que este vídeo melhora em relação ao anterior do mesmo pilar (`docs/diretor/ESCADA_DE_MELHORIA.md`).
Aceite: qa_check aprovado, upload.mp4 720x1280 < 3,8 MB, Pipo estoura, meta.json completo, faixa EN (ou motivo).

## 3. QA (sempre os dois)
- Gemini: `python3 kit/gemini.py video --arquivo WORK/upload.mp4 --prompt docs/sistema/specs/prompt_plateia.txt` → WORK/avaliacao_gemini.md
  (e a passada de pronúncia). Gemini fora do ar: siga sem ele e registre (03_CICLO §1.6: o vídeo vai para
  pendente_gemini).
- Agente NOVO `orion-pipo:qa-claude` → WORK/qa_claude.md.
- CORRIGE: 1 rodada pelo MESMO produtor (SendMessage, mais barato). Reprovou de novo: reserva e o caso vai para o bilhete.
- Nota baixa por gosto não trava (sai `abaixo_do_qa`); REGRA DURA sempre trava.

## 4. Fila e dados
- `python3 kit/guardrails.py WORK` = 0.
- Copie para `fila/<pasta>/` só os arquivos de entrega (upload.mp4, meta.json, roteiro.json, fatos.md, qa_claude.md,
  avaliacao_gemini.md, faixa_en.mp3, roteiro_en.json, cenas.json, qa_sheet). Nunca frames.
- `git -C fila add <pasta>` (pelo nome), commit, `git pull --rebase`, push.
- `python3 kit/dados.py video fila/<pasta>`; `kit/pauta.py usar <id> <data>` se veio do banco.
- Publicação: agente `orion-pipo:publicador` (ou a vigia da nuvem agenda).
- Apague a trava.

## 5. Fechar
- Bilhete do vídeo em `docs/diretor/ciclos/AAAA-MM-DD/bilhetes.md` (o que saiu, notas, 1 lição) e linha na escada de
  melhoria. Lição que vale sempre: caderno do papel.
- Ao Órion em até 400 caracteres, com os caminhos. Sessão de gerente: `orion.py sessao fechar --id <id>`.
- Contexto ≥ 60% no meio: skill `orion-pipo:aposentar`.
