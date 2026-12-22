---
name: pedido
description: Registrar um pedido de pauta ou de mudança do Lucas para a produção da madrugada ("amanhã quero X", "coloca na pauta", "a partir de agora todo vídeo..."). Pauta vai para "Pedidos do Lucas" em PAUTAS.md; regra nova vai para o lugar certo do sistema.
---
# Pedido do Lucas

## Pauta (um vídeo específico)
1. Escreva o pedido com as palavras dele e as restrições (primeira fala, final, o que não pode).
2. `python3 orion/plugin/scripts/orion.py pedido "<pilar> <data>: <pedido>" --quando <dd/mm>`.
3. `git add docs/sistema/PAUTAS.md`, commit "pedido do Lucas: <resumo>", `git pull --rebase`, push na main.
4. Responda em 1 linha: quando vai ao ar.

## Regra nova ("a partir de agora…", "todo vídeo…")
- Toda regra entra no mesmo dia em `docs/diretor/ecossistema/REGRAS.md`, com o texto literal em `docs/diretor/pedidos_lucas/`; se mudar o que uma rotina faz, atualize `docs/diretor/prompts/` e a rotina no mesmo dia (§10). Detalhe de execução vai para:
  roteiro → `specs/G2_roteiro.md`; produção → `specs/G3_producao.md`; publicação → `specs/G5`/`G7`; horário →
  `03_CICLO.md` e `kit/guardrails.py SLOTS`.
- Escreva datado ("(Lucas, DD/MM)") e curto, com o porquê nas palavras dele. Se dá para checar por script, proponha a
  checagem (`kit/gancho.py` ou `kit/guardrails.py`) com teste em `kit/testes/`.
- Commit e push; linha no próximo handover.
