---
name: licoes
description: Base de lições do Órion do PipoPop - registrar reclamação ou correção do Lucas na hora, marcar reincidência, garantir com guarda e teste. Use quando o Lucas disser "já falei", "de novo isso", "não devia ter que avisar" ou corrigir o processo.
---
# Lições

- Nova: `python3 orion/plugin/scripts/licoes.py add --tema <t> --problema "<o que deu errado>" --regra "<o que fazer>" --citacao "<palavras dele>"`.
- Já existia: `licoes.py reincidiu --id Lxxx` (volta a ativa e sobe na lista). Reincidiu 2x: proponha guarda.
- Virou guarda com teste: `licoes.py garantir --id Lxxx --guarda "<gancho>" --teste "<caso em testes.py>"`.
- Ver: `licoes.py listar --status todas`.
Lição sobre como fazer vídeo também vai, na mesma rodada, para o caderno do papel (`docs/diretor/cadernos/`), que é o
que o Diretor da nuvem lê. Commit de `orion/estado/licoes.json` junto do próximo handover.
