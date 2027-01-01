# Proposta de organização do pipo-canal

Situação: proposta, 01/01/2027. Segue o `NORTE_PARA_DUET.md` do Órion. Nada aqui foi movido: cada lote só anda com o sim do Lucas, e o Órion confere antes de juntar ao `main`.

Junto desta proposta:
- `MAPA.md`: cada pasta e documento com situação, data e quem chama.
- `CHAMADAS_POR_CAMINHO.md`: quem chama cada caminho, com arquivo e linha (programas, testes, textos de rotina, skills e rotinas ligadas na nuvem).

## O que conferi

A tabela da parte 3 do norte bate com o que achei nos programas. Achei mais quatro coisas que mudam a ordem dos lotes:

1. **As skills pipo-diretor e pipo-producao mandam ler documentos que o norte quer arquivar.** A posse do Diretor manda ler `docs/sistema/02_GUARDRAILS.md`, seguir `03_CICLO.md` e usar `APOSENTADORIA.md`, `05_CONTINUIDADE.md`, `04_MELHORA_CONTINUA.md`, `06_CRESCIMENTO.md` e o `PLACAR.md`. A de produção cita `03_CICLO.md`, `04_FORMATO_2D.md` e os pilares M, H e C, que não existem mais. Arquivar esses documentos sem mexer nas skills deixa a skill apontando para o vazio. As skills moram na conta do Lucas, fora do repositório.
2. **A rotina semanal escreve no `docs/BASE_CONHECIMENTO.md`** (passo 10, "BASE_CONHECIMENTO com data") e lê `docs/diretor/cadernos/`. Juntar as bases (lote 3) pede mudar o texto dessa rotina junto, e só o Lucas muda texto de rotina.
3. **Dois lembretes de uma vez leem caminhos de `docs/`:** 02/01 lê `modelo_receita/CICLO_2026-12-28.md`, `PADRAO.md` e `previsao_2026-12-25.json`; 05/01 lê `docs/diretor/series/repost_gancho.md`. O lote 4 só depois dos dois, e `series/` fica onde está.
4. **`kit/estado.py` cita o `PLACAR.md`** na lista "sob demanda" que ele grava no `ESTADO.md`. Não lê o arquivo, mas manda o Diretor ler. Arquivar o placar pede trocar essa linha, e `kit/` é do Órion.

Rotinas ligadas hoje que tocam o repositório: vigia (todo dia 10h17), semanal (domingo 21h47), backlog técnico (sábado 22h30) e os dois lembretes acima. Produção, segunda tentativa e pautas estão desligadas. Nenhum lote mexe nos caminhos que a vigia usa.

## Estrutura

Fico com a árvore da parte 2 do norte: raiz igual, limpeza por dentro de `docs/`. As pastas "futuro" só nascem no lote que corrige quem as chama. A única pasta nova nos lotes 1 a 3 é `docs/arquivo/`.

`docs/arquivo/` guarda o caminho antigo por baixo, para quem procura achar: `docs/diretor/ciclos/` vira `docs/arquivo/diretor/ciclos/`. Cada lote grava uma linha em `docs/arquivo/LEIA.md`: o quê, de onde, a data e o motivo.

## Lote 1: arquivar o que ninguém chama

Critério: nenhum programa, teste, skill, rotina ou texto de rotina chama. Só documentos antigos e o `orion/` citam.

| de | para | por quê | quem cita |
|---|---|---|---|
| `docs/diretor/ciclos/` (54) | `docs/arquivo/diretor/ciclos/` | parado desde 08/12, fase dos pilares | handovers antigos, `orion/`, specs G1 e G6 (texto) |
| `docs/diretor/briefs_0812/` | `docs/arquivo/diretor/briefs_0812/` | briefs de um dia | ninguém |
| `docs/diretor/revisor_eua/` | `docs/arquivo/diretor/revisor_eua/` | canal para os EUA acabou | ninguém |
| `docs/diretor/pesquisa_longos_ingles/` | `docs/arquivo/diretor/pesquisa_longos_ingles/` | idem | documentos antigos |
| `docs/diretor/pesquisa_0812.md`, `pesquisa_1112.md`, `RESGATE_PESQUISA.md`, `REVISAO_LUCAS_2026-11-24.md`, `MELHORIAS.md` | `docs/arquivo/diretor/` | pesquisa e revisão de novembro e dezembro | documentos antigos |
| `docs/decisoes_pendentes.md` | `docs/arquivo/` | ele mesmo se diz histórico, 21/11 | ninguém |
| `docs/sistema/01_ORGANOGRAMA.md`, `BRIEFING_v3.md`, `COMO_TRABALHAMOS.md` | `docs/arquivo/sistema/` | novembro, fase 3D | documentos antigos |
| handovers de antes de 02/12 (16 arquivos) | `docs/arquivo/diretor/handovers/` | mais de 30 dias | handovers entre si |
| `episodios/`, `referencias/` | `docs/arquivo/raiz/` | fase 3D, parados desde novembro | documentos antigos e `orion/` |

Fica fora do lote 1, mesmo parado: `generos_eua/` (o `contrato_roteiro.py` a cita como reserva), `PLACAR.md`, `APOSENTADORIA.md`, `02_GUARDRAILS.md`, `03_CICLO.md`, `05_CONTINUIDADE.md` e `BRIEFING_DIRETOR.md` (as skills chamam), `orion/` e `orion-video/` (decisão do Lucas, abaixo).

Handovers: `kit/estado.py` pega o último arquivo de `docs/diretor/handovers/*.md` em ordem de nome. Tirar os antigos não muda qual é o último.

Desfazer: um `git revert` do commit do lote. Cada lote faz só `git mv` num commit e as correções de link em outro, como o norte pede.

## Lote 2: README e LEIA_PRIMEIRO novos

- `README.md`: curto. O que é, por onde começar (`REGRAS.md`, depois o último handover), onde mora cada coisa, a lista das rotinas ligadas sem horário escrito (o horário mora em `prompts/`, para não vencer de novo). A skill pipo-diretor manda "comece pelo README.md", então ele precisa estar certo.
- `docs/sistema/00_LEIA_PRIMEIRO.md`: vira um índice de uma tela, sem mandar ler o `02_GUARDRAILS.md`.
- No topo de cada documento vivo de `docs/sistema/` e `docs/diretor/`: situação, data e quem o substitui. Os que já se declaram vencidos (`02_GUARDRAILS.md`, `09_BANCO_DE_PAUTAS.md` e a parte de pedidos de `PAUTAS.md`) já dizem para onde ir; os que contam a fase antiga sem avisar (`ARQUITETURA.md`, `FUNCOES.md`, `03_CICLO.md`) ganham essa linha. Todos ficam no lugar até as skills mudarem.
- O `docs/diretor/ESTADO.md` é gerado pelo `kit/estado.py` e ainda diz que o canal nasce em inglês. Esse texto está escrito no próprio `kit/estado.py` (linhas 51 e 52), então não se corrige no documento. Fica como aviso para o Órion, porque `kit/` é dele.

Desfazer: um revert. Ninguém lê esses arquivos por programa.

## Lote 3: uma base viva

Hoje são três: `docs/BASE_CONHECIMENTO.md` (22/11, a semanal escreve nele), `docs/biblia_do_canal.md` e `docs/biblia/` (8 arquivos; o `kit/gemini.py` cita `biblia/05_gemini.md` num comentário). E o ofício da Pipo no orion-vida já reúne as lições.

Proposta: manter `docs/BASE_CONHECIMENTO.md` como o nome vivo, porque a semanal já escreve nele, e reescrevê-lo como índice curto que aponta para `REGRAS.md`, `ESTRATEGIA_REDES.md`, `modelo_receita/` e o ofício. `biblia_do_canal.md` e `biblia/` vão para o arquivo. Junto: trocar o comentário do `gemini.py` (do Órion) e o `G2_roteiro.md`, `G1_pesquisa.md` e `QA_claude.md`, que citam a bíblia.

Também neste lote, se o Lucas quiser: os números repetidos de `docs/sistema/` (dois 04 e dois 05) viram um índice só.

Desfazer: um revert, mais devolver o texto antigo das specs.

## Lote 4: `modelo_receita/` para `modelos/`

Não agora. Espera o lembrete de 02/01, a prova dos três modelos que espera o PC novo e o fim do calendário cheio (11/01). Mexe em `kit/padrao.py` e `kit/guardrails.py` (comentários) e nos programas de `modelo_receita/codigo/`, que acham `dados/` pela posição. Pelo norte, a parte de `kit/` é do Órion. Faço o plano de arquivo por arquivo quando chegar a vez.

## Ordem

1. Lucas aprova o norte e esta proposta (ou corta itens).
2. Lote 1, num ramo próprio, com `docs/orion/EM_USO.md` no `main` enquanto durar, fora dos horários das rotinas.
3. Órion confere e junta. Depois lote 2, depois lote 3, um por vez.
4. As skills pipo-diretor e pipo-producao são atualizadas antes de arquivar o que elas chamam (lotes 2 e 3).
5. Lote 4 depois de 11/01.

## Decisões do Lucas

1. Aprovar o norte do Órion e esta proposta, inteira ou por lote.
2. `orion/` e `orion-video/`: arquivar em `docs/arquivo/raiz/` (recomendo) ou apagar. O ofício cita as lições do `orion/` como fonte, então arquivar é mais seguro que apagar.
3. `episodios/` e `referencias/`: arquivar junto no lote 1 (recomendo) ou deixar.
4. Skills pipo-diretor e pipo-producao: reescrever as duas para a regra atual (recomendo, elas ainda falam de pilares M, H e C) ou deixar como estão e manter os documentos que elas chamam no lugar.
5. Texto da rotina semanal: manter o nome `BASE_CONHECIMENTO.md` (recomendo, não precisa mudar a rotina) ou trocar.
6. Ramos velhos (`render/*`, `render-out/*`, `kaggle-teste`, `pc-antigo-*`, `claude/*` de sessões antigas, `orion-video`): só listar por enquanto, ou apagar os que o Órion confirmar.
