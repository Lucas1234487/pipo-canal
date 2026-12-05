---
name: semanal
description: Visão da semana do PipoPop com o Lucas ("como foi a semana?", "o canal tá crescendo?", "o que mudar?"). Analista para os números, pesquisador se faltar pauta, melhorias para o próprio Órion, e no máximo 1 mudança da semana.
---
# Semanal com o Lucas

A revisão semanal rígida é da tarefa agendada de domingo 21:47 (`docs/sistema/04_MELHORA_CONTINUA.md`). Aqui é a
versão conversada:
1. Leia o último boletim/análise em `docs/diretor/` (se a semanal já rodou, use; não refaça).
2. Se não rodou: agente `orion-pipo:analista` (números e experimentos) e, se o banco estiver baixo,
   `orion-pipo:pesquisador`.
3. Agente `orion-pipo:melhorias` só se houver reclamação de processo ou lições reincidindo.
4. Ao Lucas em até 8 linhas: crescendo ou não (com o número), o melhor e o pior vídeo e por quê, 1 mudança proposta
   para a semana (recomendação primeiro), decisões que só ele toma.
5. Mudança aprovada: escreva na BASE/EXPERIMENTOS com data, commit e push.
