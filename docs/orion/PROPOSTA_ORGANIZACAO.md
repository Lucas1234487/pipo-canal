# Proposta de organização do pipo-canal

Situação: aprovada pelo Lucas com ajustes em 01/01/2027, às 17h52, e conferida pelo Órion no que toca o lote 1, às 17h57. Lote 1 marcado para sábado 02/01/2027, das 13h30 às 18h (Brasília), no ramo `organizacao/lote-1`. Este ramo fica como registro da proposta. Nada foi movido ainda.

## Decisões do Lucas (01/01/2027)

- Aprovado com ajustes.
- Saem do lote 1: `pesquisa_longos_ingles/`, `REVISAO_LUCAS_2026-11-24.md`, `RESGATE_PESQUISA.md` e `MELHORIAS.md` (ou entram com os links corrigidos no mesmo lote). Escolhi tirar: ficam no lugar.
- Entra a skill pipo-publicacao entre as que serão reescritas.
- Cada lote entra no `main` como um merge único.
- `orion/` e `orion-video/`: arquivar.
- `episodios/` e `referencias/`: arquivar no lote 1.
- Skills pipo-diretor, pipo-producao e pipo-publicacao: reescrever as três.
- Base viva: manter o nome `docs/BASE_CONHECIMENTO.md`.
- Ramos velhos: só listar.
- O Órion confere o mapa e as chamadas antes do lote 1.

Junto desta proposta:
- `MAPA.md`: cada pasta e documento com situação, data e quem chama.
- `CHAMADAS_POR_CAMINHO.md`: quem chama cada caminho, com arquivo e linha (programas, testes, textos de rotina, skills e rotinas ligadas na nuvem).

## O que conferi

A tabela da parte 3 do norte bate com o que achei nos programas. Achei mais quatro coisas que mudam a ordem dos lotes:

1. **As skills pipo-diretor, pipo-producao e pipo-publicacao mandam ler documentos que o norte quer arquivar.** A posse do Diretor manda ler `docs/sistema/02_GUARDRAILS.md`, seguir `03_CICLO.md` e usar `APOSENTADORIA.md`, `05_CONTINUIDADE.md`, `04_MELHORA_CONTINUA.md`, `06_CRESCIMENTO.md` e o `PLACAR.md`. A de produção cita `03_CICLO.md`, `04_FORMATO_2D.md` e os pilares M, H e C, que não existem mais. A de publicação cita `03_CICLO.md`, `specs/G6_metricas.md`, `specs/G7_redes.md` e `fila/social/`. Arquivar esses documentos sem mexer nas skills deixa a skill apontando para o vazio. As skills moram na conta do Lucas, fora do repositório.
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
| `docs/diretor/pesquisa_0812.md`, `pesquisa_1112.md` | `docs/arquivo/diretor/` | pesquisa de dezembro | um documento antigo |
| `docs/decisoes_pendentes.md` | `docs/arquivo/` | ele mesmo se diz histórico, 21/11 | ninguém |
| `docs/sistema/01_ORGANOGRAMA.md`, `BRIEFING_v3.md`, `COMO_TRABALHAMOS.md` | `docs/arquivo/sistema/` | novembro, fase 3D | documentos antigos |
| handovers de antes de 02/12 (16 arquivos) | `docs/arquivo/diretor/handovers/` | mais de 30 dias | handovers entre si |
| `episodios/`, `referencias/` | `docs/arquivo/raiz/` | fase 3D, parados desde novembro | documentos antigos e `orion/` |
| `orion-video/` | `docs/arquivo/raiz/` | estudo de novembro e dezembro | `kit2d/estilos/__init__.py` (só comentário), dois documentos |
| `orion/` (condicional) | `docs/arquivo/raiz/` | Órion anterior, não instalado no PC novo | ver abaixo |

Fica fora do lote 1, mesmo parado: `generos_eua/` (o `contrato_roteiro.py` a cita como reserva), `PLACAR.md`, `APOSENTADORIA.md`, `02_GUARDRAILS.md`, `03_CICLO.md`, `05_CONTINUIDADE.md` e `BRIEFING_DIRETOR.md` (as skills chamam), e os quatro que o Lucas tirou (`pesquisa_longos_ingles/`, `REVISAO_LUCAS_2026-11-24.md`, `RESGATE_PESQUISA.md`, `MELHORIAS.md`), citados por documentos vivos.

**Condição do `orion/` (conferência do Órion):** no PC novo não afeta. No PC antigo pode afetar: a janela diária das 12h (`docs/diretor/prompts/janela_chrome.md`) usa o agente `orion-pipo:comentarista`, que vem do `orion/`. Se o Lucas confirmar que o PC antigo está desligado, `orion/` entra no lote 1. Se não, fica de fora, junto com as linhas de link dele abaixo.

Links a corrigir no mesmo lote, no commit separado do `git mv` (só documentos; nada em `kit/`, `kit2d/`, `prompts/`, `recados/` ou `redes/`):

| arquivo | cita |
|---|---|
| `README.md` | `orion/` |
| `README.md` | `BRIEFING_v3.md`, `COMO_TRABALHAMOS.md` |
| `docs/sistema/00_LEIA_PRIMEIRO.md` | `01_ORGANOGRAMA.md`, `BRIEFING_v3.md`, `COMO_TRABALHAMOS.md` |
| `docs/sistema/03_CICLO.md` | `BRIEFING_v3` (linha 27) |
| `docs/diretor/DECISOES_LUCAS.md` | `orion-video/` (linha 9). O `kit/estado.py` lê as linhas dessa tabela: troco só o caminho, sem mexer nas colunas nem no status |
| `docs/biblia_do_canal.md`, `docs/diretor/ecossistema/revisao_2212/relatorio.md` | `decisoes_pendentes.md` |
| `docs/sistema/10_ESTILOS_VISUAIS.md` | `orion-video/` |
| `docs/sistema/specs/G1_pesquisa.md`, `G6_metricas.md` | `docs/diretor/ciclos/` |
| `docs/sistema/ARQUITETURA.md`, `docs/diretor/FUNCOES.md`, `APOSENTADORIA.md`, `BRIEFING_DIRETOR.md`, `docs/biblia/05_gemini.md` | `ciclos/` ou `01_ORGANOGRAMA.md` |
| `docs/BASE_CONHECIMENTO.md`, `docs/diretor/FUNCOES.md` | `referencias/` |
| `docs/diretor/auditoria_1212/1_consistencia.md`, `docs/diretor/ecossistema/revisao_2212/relatorio.md` | `orion/` (registros antigos: troco só o caminho; só se `orion/` entrar) |
| `docs/diretor/ecossistema/revisao_2212/relatorio.md` | `BRIEFING_v3` |

Handovers e os próprios arquivos arquivados não são corrigidos: são registro do que foi.

O comentário de `kit2d/estilos/__init__.py` que cita `orion-video/` fica como está: `kit2d/` é do Órion, e o comentário não quebra nada. Aviso no recado do lote.

Handovers: `kit/estado.py` pega o último arquivo de `docs/diretor/handovers/*.md` em ordem de nome. Tirar os antigos não muda qual é o último.

Desfazer: um `git revert -m 1` do merge do lote. Dentro do ramo, `git mv` num commit e as correções de link em outro, como o norte pede; no `main`, o lote entra como um merge único.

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
4. As skills pipo-diretor, pipo-producao e pipo-publicacao são reescritas para a regra atual antes de arquivar o que elas chamam (lotes 2 e 3). Eu preparo o texto novo; quem salva a skill é o Lucas.
5. Lote 4 depois de 11/01.

## Como roda o lote 1 (sábado 02/01, 13h30 a 18h)

1. Atualizar com o `main` e criar `docs/orion/EM_USO.md` no `main`: quem, pastas do lote, início e fim previsto. Só esse arquivo vai direto ao `main`.
2. Ramo `organizacao/lote-1` a partir do `main` mais novo.
3. Commit 1: só `git mv` para `docs/arquivo/` e a linha de cada item em `docs/arquivo/LEIA.md`.
4. Commit 2: só as correções de link da tabela acima.
5. Conferir: busca de texto sem nenhum caminho antigo fora de `docs/arquivo/` e dos handovers; `kit/testes/` igual a antes; `python3 kit/estado.py fila`, `python3 kit/calendario.py --dias 7` e `python3 kit/tem_trabalho.py fila` respondendo igual.
6. Um merge único no `main`, apagando o `EM_USO.md` no mesmo envio. Deu conflito: paro e pergunto.
7. Se a janela acabar antes do passo 6, nada entra no `main`; apago o `EM_USO.md` e aviso.

## Conferência do Órion (01/01, 17h57)

Tabela do lote 1 conferida: nenhum programa depende dos alvos. Pedidos dele já incorporados acima: três links a mais, a condição do `orion/`, o ramo `organizacao/lote-1` e a janela de sábado.

## O que ele tinha para conferir

1. A tabela do lote 1 contra `CHAMADAS_POR_CAMINHO.md` e contra o que o computador que publica chama, que eu não vejo daqui.
2. Se arquivar `orion/` afeta alguma coisa no PC novo (o norte diz que ele não está instalado lá).
3. O nome do ramo: usei o desta sessão; posso abrir o lote 1 em `organizacao/lote-1`, como o norte pede.
4. A data e a hora do lote 1, fora das rotinas (10h17 todo dia, sábado 22h30, domingo 21h47), com `docs/orion/EM_USO.md` no `main` enquanto durar.

## Lote 1 feito, esperando a conferência (01/01/2027, 18h)

O Lucas pediu o lote 1 no mesmo dia, sem `orion/`. Está no ramo `organizacao/lote-1`, ainda não juntado ao `main`.

- `main`: só o `docs/orion/EM_USO.md` (dda73bb).
- `a06acc4`: só `git mv` para `docs/arquivo/` (321 arquivos) e o `docs/arquivo/LEIA.md`.
- `508ead8`: só links, em 15 documentos. Incluí os quatro que o Órion apontou e mais três que a busca achou (`README.md`, `BRIEFING_DIRETOR.md`, `00_LEIA_PRIMEIRO.md`).
- `f21b3fc`: apaga o `EM_USO.md`, para ele sair no merge.
- Ficou de fora: `orion/` (espera saber do PC antigo) e o comentário de `kit2d/estilos/__init__.py` que cita `orion-video/`, porque `kit2d/` não se toca neste lote.
- Conferido: `kit/testes/` igual antes e depois (337 passaram, 1 erro de coleta por falta do cairo nos dois); `kit/estado.py`, `kit/calendario.py --dias 7` e `kit/tem_trabalho.py` com saída igual (sem clone da `fila`, com pasta vazia); nenhum caminho antigo fora de `docs/arquivo/`, dos handovers e de `docs/orion/`.
- Juntar: um merge único (`git merge --no-ff organizacao/lote-1`). Desfazer: `git revert -m 1` do merge.
