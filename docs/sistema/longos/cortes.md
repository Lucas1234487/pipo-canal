# Cortes dos longos (decisão 20; item 3 do A FAZER dos longos, parte 2)

> **19/12 (Lucas): as datas mudaram.** 6 cortes marcados, 5 publicados; alta rotatividade: 2 no dia do longo e o resto até +3; normal: 1 no dia e o resto até +6, um por dia; meta de 20 por semana e piso de 2 por dia; o 1º corte só depois do longo público; cena final de 3 s chamando para seguir e para o produto do momento (REGRAS §5.2). O item 4 abaixo ("1º em +3, nunca 2 no mesmo dia") e a publicação "YouTube em EN com faixa PT" estão superados: ver `README.md` (seção de 19/12) e `kit/cortes.py`.

> **02/01/2027 (Lucas): publica 3 por longo, não 5,** todos com cena própria em pé, nas datas da REGRAS §5.7.

> **02/01/2027: antes de produzir, `python3 kit/aprender.py cortes <pasta do longo>`** (REGRAS §15). Cada candidato leva também `topo` (frase escrita no alto) e `cena_propria` (true se a abertura é cena nossa em pé). Corte com imagem só recortada do longo, ou que abre dizendo lugar e data, volta para arrumar a abertura.

Projeto de 07/12. Base: `README.md` desta pasta ("Cortes dos longos"), `juiz_longo.md` ("Marcação dos cortes"), `decisoes_sabatina_0712.md` item 20 e `motor_16x9.md`.

## Decisão
1. **Quem marca:** dois revisores em contextos separados, depois do longo APROVADO: um com `juiz_longo.md` (revisor `"longo"`) e um com `juiz.md` de short (revisor `"short"`). Cada um marca de 1 a 3 trechos, sem ver a marcação do outro.
2. **Formato da marcação** (em `WORK/capitulos.json` → `cortes_candidatos`, uma entrada por marcação):
```json
{"id": "k1", "de": "C2T3", "ate": "C2T9", "revisor": "longo",
 "por_que": "a virada do capítulo 2 se sustenta sozinha",
 "abertura": "What if the Earth stopped for one second?",
 "fecho": "And that's only the first second."}
```
   - `de`/`ate` = ids de trecho da decupagem (`CnTk`), inclusive; `abertura` = sugestão da 1ª fala/quadro do corte (o corte ganha abertura própria); `fecho` = onde o loop pode emendar. `id`, `de`, `ate`, `revisor`, `por_que` são obrigatórios.
   - **Já validado** por `kit/decupagem.py` (`valida_longo`): trechos existem, `de` antes de `ate`, revisor `longo|short`, ids únicos, duração fora de 15 a 60 s = aviso, marcação de um revisor só = aviso.
   - **Consenso:** marcações dos dois revisores que se sobrepõem em ≥ 50% viram 1 corte com prioridade alta.
   - Regras de corte: o trecho começa numa fronteira de fala (o áudio é cortado por fala) e **não contém o payoff do loop grande** (o capítulo final): o corte não estraga o longo.
3. **Onde fica salvo:** a marcação nasce no `capitulos.json` do longo (fonte) e vai para a base **`dados/cortes.jsonl`** (1 linha por corte), na publicação do longo:
```json
{"corte": "2026-12-15_oC#k1", "longo": "2026-12-15_oC", "de": "C2T3", "ate": "C2T9", "inicio_s": 151.2, "fim_s": 196.8,
 "revisores": ["longo", "short"], "consenso": true, "status": "candidato", "data_alvo": "2026-12-19",
 "redes": null, "short": null, "related_video": "<id do longo no YouTube>"}
```
   `status`: `candidato` → `aprovado` (Diretor) → `na_fila` → `publicado` | `descartado`. `redes` e o "sim" são do Diretor.
4. **Fila com data:** `data_alvo` = data do longo + 3 a 7 dias (o primeiro corte em +3, os seguintes espaçados ≥ 2 dias; nunca 2 cortes do mesmo longo no mesmo dia). O corte ocupa um slot de SHORT (a grade dos longos não muda); quem escolhe o slot é o Diretor. Aprovado, o corte vira a pasta `fila/AAAA-MM-DD_K<n>/` com `corte.json` (longo de origem, `de`/`ate`, abertura, loop, gesto) e segue o ciclo normal de um short (QA, guardrails, agendamento).
5. **Redesenho vertical** (custo de render, não de tokens): como o mundo do 16:9 tem altura de 1920 px (`motor_16x9.md`), o vertical é uma janela de 1080 px de largura do MESMO mundo, com zoom 1. Por trecho, o `cx` da câmera vai para o `foco_espectador` (média ponderada com os personagens em cena, presa dentro do cenário); a régua não muda.
   - mídia pronta: `fundo_foto` recalcula o "cover" para 1080x1920 e o foco do Ken Burns segue o `foco_espectador`; vídeo pronto recorta no foco;
   - legenda e pílulas: zonas do vertical (o compose no formato 9:16);
   - novo só: a **abertura própria** (1 fala do narrador + quadro do momento mais forte, ~1 a 2 s), a **frase-ponte do loop** e o **gesto final da Pipo** (L1, F3 dos shorts);
   - áudio: as falas originais do trecho vêm do `aud_en/` do longo (cortadas por fala), mais o TTS só das falas novas; PT pelo `roteiro_pt.json` do longo, recortado.
6. **Publicação:** YouTube em EN com faixa PT e "Related video" para o longo; Instagram/Facebook com a versão PT.

## Passos
1. `juiz_longo.md`: os dois revisores escrevem em `cortes_candidatos` (formato acima) — o validador já existe.
2. `kit/cortes.py` (novo): `registra WORK` (capitulos.json → `dados/cortes.jsonl`, calcula `inicio_s`/`fim_s`, consenso, `data_alvo`); `lista [--status candidato]` (para o Diretor); `aprova <corte> [--redes yt,ig,fb] [--data AAAA-MM-DD]`; `gera <corte>` (cria a pasta da fila com `corte.json` e o `cenas.json` vertical a partir da decupagem 16:9).
3. Roteirista curto (~1.500 tokens de instrução): abertura própria + frase-ponte do loop + gesto final, a partir de `corte.json`; juiz de short.
4. Render vertical na nuvem (kit2d no formato 9:16, depois do passo 2 do `motor_16x9.md`) e o ciclo de QA de short.
5. Guardrail: corte sem "Related video" para o longo = aviso; corte com trecho do capítulo final = falha.

## Arquivos a mudar
`kit/cortes.py` (novo) + teste, `dados/cortes.jsonl` (novo, criado pelo `registra`), `kit/decupagem.py` (**feito**: validação da marcação; falta a regra "não contém o capítulo final"), `docs/sistema/roteiro/juiz_longo.md` (formato com `id`/`abertura`/`fecho`), `kit/guardrails.py` (item 5 do A FAZER), `kit2d/render2d.py` (reenquadramento por `foco_espectador`, depende do motor 16:9).

## Riscos
- O trecho depende do setup do longo e não se sustenta sozinho: por isso a abertura própria e o juiz de short antes da fila.
- Reenquadramento automático corta personagem ou texto: QA de short completo (rosto na legenda, fora da zona segura) e folha de prévia antes do render inteiro.
- Corte parecido demais com um short já publicado (mesmo tema): o Diretor confere a lista dos últimos 14 dias.
- "Related video" exige recursos avançados do canal (pesquisa 02 §3).
- Sem o motor 16:9 não há corte: os cortes só começam depois do 1º longo renderizado.

## Custo estimado
Por corte: ~50 a 100 mil tokens (roteiro curto + juiz + QA) e 3 a 5 min de render na nuvem (30 a 60 s × ~5 s de CPU por s). Desenvolvimento do `kit/cortes.py`: ~0,5 dia (~0,3 M tokens).
