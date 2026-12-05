---
name: aposentar
description: Aposentadoria e passagem de bastão do Órion e dos gerentes de vídeo do PipoPop - handover curto citando o id da sessão, commit e sucessor. Use ao fim da conversa, quando a guarda mandar (contexto 60%/70% ou compactou) ou quando o Lucas disser "aposenta", "passa o bastão".
---
# Aposentar

## Quando
| Quem | Aposenta quando |
|---|---|
| Órion | fim da conversa de trabalho, contexto ≥ 60% ou 1ª compactação |
| Gerente de vídeo | vídeo na fila (ou na reserva), 1ª compactação, contexto ≥ 60%, 2 correções falhas no mesmo ponto |
| Agente | fim da tarefa, com bilhete de até 10 linhas (`docs/diretor/APOSENTADORIA.md`) |
A guarda (`regras.py`) instrui a partir de 60% e bloqueia Agent e edições a partir de 70% ou da compactação, até o
handover citar o id da sessão. Só o Lucas adia ("adiar aposentar", 60 min).

Antes de aposentar, termine o que já está no fim (push, agendamento em curso). Não comece nada novo.

## Handover
- Órion: `docs/diretor/handovers/NNNN_AAAA-MM-DD_orion-<assunto>.md` (número seguinte ao último), no modelo de
  `docs/diretor/APOSENTADORIA.md`, e mais: **id da sessão**, pedidos do Lucas desta conversa (com as palavras dele),
  vetos, decisões, o que ficou no meio e os próximos 3 passos.
- Gerente: `orion/estado/handovers/<pasta>-<AAAA-MM-DD>.md` com id da sessão, etapa em que o vídeo está, caminhos
  (WORK, roteiro, relatórios), o que o QA pediu, próximos 3 passos. Máximo ~80 linhas, fatos e não narrativa.
- Lição nova: `licoes.py add` (ou `reincidiu`).

## Depois
1. Órion: `git add` do handover (e do que mudou), commit "handover NNNN: …", `git pull --rebase`, push na main.
2. Gerente: `orion.py sessao fechar --id <id> --handover <caminho>` e aviso ao Órion em até 400 caracteres.
3. Sucessor começa limpo: posse + o handover; não reestuda o repo.
