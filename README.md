# PipoPop

Canal de vídeos em português, animados por código e feitos por agentes: YouTube @pipopo.88 (longos e shorts), Instagram @pipo.pop88, página do Facebook PipoPop e TikTok. O YouTube leva faixa de áudio em inglês. O Lucas decide o que é drástico; o Diretor toca o resto.

## Comece aqui
1. `docs/diretor/ecossistema/REGRAS.md`: a regra única. Vale acima de qualquer outro documento, skill ou código.
2. `docs/sistema/longos/README.md`: como se faz longo e corte.
3. `docs/diretor/ESTRATEGIA_REDES.md`: horário e papel de cada rede.
4. O último arquivo de `docs/diretor/handovers/` e os de `docs/diretor/recados/`: o que mudou e o que foi combinado.
5. `python3 kit/estado.py fila` gera `docs/diretor/ESTADO.md` (não se edita à mão).

O índice completo está em `docs/sistema/00_LEIA_PRIMEIRO.md`.

## Onde mora cada coisa
| O quê | Onde |
|---|---|
| Programas do dia a dia e testes | `kit/`, `kit/testes/` |
| Motor 2D | `kit2d/` |
| Marca, som, modelos | `assets/` |
| Dados que os programas leem e gravam | `dados/` |
| Vídeos prontos e publicados | ramo `fila`, uma pasta por vídeo (`AAAA-MM-DD_XX`), com `meta.json` e `agendado.json` |
| Regras, estratégia, decisões, handovers | `docs/diretor/` |
| Manual de produção (roteiro, specs, longos) | `docs/sistema/` |
| Estudos dos modelos de previsão | `docs/diretor/modelo_receita/` |
| Pesquisa | `docs/pesquisa/` |
| Provas de estilo visual | `testes/` |
| Recados entre quem mexe no repositório | `docs/orion/` |
| O que venceu | `docs/arquivo/` (ver `docs/arquivo/LEIA.md`) |

O Órion atual trabalha fora deste repositório e fala com quem mexe aqui por `docs/orion/`. A pasta `orion/` é o Órion anterior, só da Pipo, e não está instalada no PC novo.

## Comandos que mais aparecem
| Comando | O que faz |
|---|---|
| `python3 kit/guardrails.py <pasta>` | portão de cada vídeo antes de agendar (saída 1 = não agenda) |
| `python3 kit/guardrail.py ...` | revisão da semana (programa diferente do de cima) |
| `python3 kit/calendario.py --dias 7` | buracos no calendário por rede |
| `python3 kit/tem_trabalho.py fila` | triagem da vigia: o que está sem sair |
| `python3 kit/cortes.py lista` | cortes dos longos e as datas |
| `python3 kit/dados.py video/post/metrica/tabela/analise` | base de dados do canal |
| `python3 kit/buffer.py ...` | publicação de reserva pelo Buffer |
| `python3 kit/gemini.py ...` | Gemini (pesquisa e QA de vídeo) |

No Windows, rode com `python -X utf8`.

## Rotinas
O texto de cada rotina da nuvem é cópia de um arquivo de `docs/diretor/prompts/`, e o horário está lá. Mudou a regra, muda a rotina no mesmo dia; só o Lucas muda o texto da rotina.

## Segredos
Nunca no git: chave, senha, e-mail, telefone ou documento. As rotinas sabem onde buscar as chaves.

_Histórico: o canal começou em 3D em 21/11/2026, virou 2D em 24/11, teve uma fase em inglês em dezembro e, desde 19/12, é em português com longos. O que era dessas fases está em `docs/arquivo/`._
