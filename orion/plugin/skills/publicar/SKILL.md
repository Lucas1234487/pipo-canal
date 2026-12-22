---
name: publicar
description: Publicar ou agendar a fila do PipoPop ("publica a fila", "agenda os de amanhã", "sobe no Instagram", "a rede X falhou"). Dispara o agente publicador com guardrails antes, pela cadeia de REGRAS §9.1 (API do Órion local, Buffer de reserva, Chrome por último).
---
# Publicar

1. `python3 kit/tem_trabalho.py fila` mostra o que falta agendar e os retries.
2. Agente `orion-pipo:publicador` com: as pastas, se o Chrome pessoal do Lucas está aberto e conectado (pergunte se não
   souber), e o que ele pediu (ex.: "só Instagram").
3. Pasta com `segurar.json` nunca vai. Guardrails = 1 não vai (vai para o relatório).
4. Comentário fixado e faixa EN que ficaram para depois vão para `docs/diretor/redes/comentarios_pendentes.json`.
5. Ao Lucas em até 4 linhas: o que foi agendado e quando, o que falhou, o que precisa dele (login, Chrome).
