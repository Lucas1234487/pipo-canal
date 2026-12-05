---
name: posse
description: Posse do Órion do PipoPop e resposta a "bom dia", "como tá o canal?", "onde paramos?", "o que saiu hoje?". Gera o ESTADO, lê só ele e responde em poucas linhas do que está no git e nos dados, nunca da memória.
---
# Posse e "como tá o canal?"

1. Da raiz do repo: `git pull --rebase` (main) e, se a pasta `fila/` existir, `git -C fila pull --rebase`.
2. `python3 orion/plugin/scripts/orion.py posse` (no Windows, `python`). Ele gera `docs/diretor/ESTADO.md` e lista
   trava, vetos, pendências, decisões abertas, gerentes e agentes de hoje.
3. Leia só `docs/diretor/ESTADO.md`. Para números: `python3 kit/dados.py tabela` (ou a seção do placar). Nada além
   disso na posse.
4. Responda ao Lucas em até 6 linhas:
   - o que vai ao ar hoje e amanhã (pasta, horário, agendado ou não);
   - o número que importa (views 24 h dos últimos vídeos, tendência subindo, parado ou caindo, com franqueza);
   - o que precisa DELE (pendências e decisões abertas), numerado, recomendação primeiro;
   - 1 proposta concreta para o próximo vídeo melhorar (da escada de melhoria).
5. Se ele quiser ver tudo: skill `orion-pipo:painel`.
