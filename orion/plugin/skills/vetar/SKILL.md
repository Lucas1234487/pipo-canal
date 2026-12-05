---
name: vetar
description: Veto do Lucas a um vídeo ("segura", "não posta", "tira esse do ar"). Grava segurar.json na pasta da fila e, se já agendado ou publicado, tira da fila de cada rede ou deixa privado. Rode na hora, antes de qualquer outra coisa.
---
# Vetar

1. Descubra a pasta (`AAAA-MM-DD_P`); se ambíguo, 1 pergunta com as opções.
2. `git -C fila pull --rebase` e `python3 orion/plugin/scripts/orion.py vetar <pasta> "<motivo nas palavras dele>"`.
3. `git -C fila add <pasta>/segurar.json`, commit "segurar <pasta>", push.
4. Se o script disse JÁ AGENDADO: em cada rede do agendado.json, apague o post agendado (Metricool ou Buffer) ou, no
   Studio pelo Chrome pessoal, mude para privado. Tela de login: não feche a aba, avise e espere.
5. A nota e o motivo dele valem mais que qualquer QA: `orion.py avaliar <pasta> "<motivo>"` e lição no caderno do papel
   responsável.
6. Responda em 2 linhas: segurado onde, o que falta (se faltou Chrome).
Desfazer: `orion.py liberar <pasta>` com o OK dele.
