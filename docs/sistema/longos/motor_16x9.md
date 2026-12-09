# Motor 16:9 no kit2d (item 1 do A FAZER dos longos)

**STATUS 09/12: IMPLEMENTADO** (`kit2d/formato.py`, `render2d.py`, `fundos.py`, `estilo.py`, `kit/compose.py`, `kit/qa_check.py`; testes `kit/testes/test_formato.py`). Diferença do projeto abaixo: o mundo é POR CENA, não um só. `coluna` (1080x1920, todos os cenários antigos, zoom 1 = largura cheia, faixa de 607 px) e `largo` (3413x1920, mídia pronta em tela cheia), em vez de ampliar o mundo inteiro; assim os cenários/estilos/moldes antigos funcionam sem redesenho. Tipo C (cenário largo novo) segue pendente. Moldes C/M/H: só `FAIXA_LEGENDA` e `at()` conhecem o 16:9; o `valida()` deles continua vertical (no longo vale o QA do render2d). Regressão dos shorts: 8 shorts x 3 quadros (render2d) e 1 short inteiro (compose: vídeo, mix e layout) idênticos antes e depois do patch. Uso em `kit2d/CENAS.md`, "16:9".

Projeto de 07/12. Base: `README.md` desta pasta, `nucleo_longo.md` (LX1, LN2, LM1-LM3), `juiz_longo.md` (decupagem por capítulo), `05_sonnet_operacao_pipeline.md` §2-3 e a leitura do motor (`kit2d/render2d.py`, `kit2d/estilo.py`, `kit2d/fundos.py`, `kit2d/moldes/`, `kit/compose.py`).

## Decisão
1. **Separar TELA de MUNDO.** Hoje a tela de saída e o mundo desenhado são a mesma coisa (1080x1920). No 16:9 a tela vira 1920x1080, e o mundo **mantém a altura de 1920 px** e fica mais largo: **3413x1920** (1920 x 16/9). A câmera mostra o mundo inteiro com zoom 1 (escala de base 0,5625).
   - Porquê: a régua da decupagem (adulto = 537,6 px, Pipo 131 px, superfícies em y de mundo) **não muda**; os personagens, objetos e alturas da `TABELA DE ALTURAS` valem igual; e o corte vertical de um longo vira só uma janela de 1080 px de largura no mesmo mundo (ver `cortes.md`).
   - Já está no código: `kit/decupagem.py` (`FORMATOS`, `MUNDO_W`; a caixa da Pipo/personagem usa a largura do mundo do formato).
2. **Três tipos de cena no 16:9, do mais barato ao mais caro:**
   - **A. Mídia pronta em tela cheia** (PD/CC0/CC BY, `licencas.json`): `fundo_foto` já faz Ken Burns e parallax com "cover" calculado a partir de W/H (`kit2d/fundos.py`, `_pinta_camada`), então funciona no 16:9 só com a troca de W/H. Vídeo pronto: segmento ffmpeg direto (ver passo 6).
   - **B. Cenário vertical existente em faixa:** a câmera com zoom ≥ 1,78 sobre a coluna de 1080 px mostra 1080x607 px de mundo (plano médio/close). Reaproveita todos os cenários sem redesenho; serve para close de reação e plano médio. Proibido o plano geral (sobram laterais vazias).
   - **C. Cenário largo novo:** desenhado com a largura do mundo (`MW`); entra aos poucos, começando pelos lugares mais usados (sala, cozinha, laboratório). É o único que dá plano geral 2D.
   - Fica FORA: vertical no meio com tarjas ou desfoque nas laterais (parece short na TV, pesquisa 01 §1.4).
3. **Zonas do 16:9** (frações da tela; valem para QA, moldes e decupagem):
   - legenda karaokê: faixa y 0,80 a 0,93, fonte ~64 px, largura máx 0,70 (no vertical: y 0,60 a 0,72, 84 px, 0,86);
   - texto/pílulas: x 0,05 a 0,95, y 0,06 a 0,78; pílula de título em y 0,10;
   - rosto fora da faixa da legenda; Pipo pequena (régua 0,18 a 0,35) num terço lateral (LP3).
4. **Um parâmetro só:** `formato` = `"9:16"` (padrão, shorts) ou `"16:9"`, lido do `cenas.json` (topo) e, na falta, de `PIPO_FORMATO`. Sem o campo, tudo fica byte a byte como hoje.

## Onde o 1080x1920 está fixo hoje
| arquivo | o que é fixo | o que muda |
|---|---|---|
| `kit2d/estilo.py` L7 | `W, H, FPS = 1080, 1920, 30`, importado por `render2d` e por todos os cenários na importação | vira `TELA` e `MUNDO` vindos de `kit2d/formato.py` (novo); `W, H` continuam = mundo para os cenários antigos |
| `kit2d/render2d.py` | `_cam_ctx` e `quadro` (translate W/2, H/2; `-cx*W, -cy*H`), superfícies `ImageSurface(W, H)` em `_init`/`ultimo_quadro`/`_rosto_cena`, `camera()` (trava do alvo dentro do cenário), `qa_cena` (legenda 0,60-0,72; segura 0,03/0,97/0,07/0,84), `folha()` (216x384) | superfície = TELA; câmera mapeia MUNDO→TELA (escala de base TELA_H/MUNDO_H); zonas do QA por formato; folha com a proporção do formato |
| `kit2d/fundos.py` L12-13 | `X0..Y1` (margem do quadro), `CX, CY = W/2, H*0,40`, vinheta em `H*0,45` | calcular a partir de TELA |
| `kit/compose.py` L30 e L50-105 | `OW, OH = 1080, 1920`; legenda em `OH*0,64`, fonte 84, largura `OW*0,86`; pílula em `OH*0,155` | ler `formato` do `events.json` (o render2d grava) e usar as zonas do item 3 |
| `kit2d/moldes/C.py` L22-23, `M.py` L19, `H.py` L63-67 | `W, H`/`PX, PY` = 1080/1920 nas conversões tela↔mundo e nas faixas de legenda do `valida()` | ler de `formato.py` |
| cenários com px absolutos (40 ocorrências: `cenarios2.py`, `misto_cen.py`, `sala_sofa.py` superfícies, `biblioteca.py`, `navio.py`, `quarto_bebe.py` moldura de celular, `predio_h.py`, `pulseiras_h.py`, `midas.py`) | desenham numa coluna de 1080 px | ficam como estão (tipo B); só os cenários largos novos (tipo C) usam `MW` |
| `kit2d/CENAS.md` §1 | zonas e margens do vertical | ganha a tabela do 16:9 |
| `kit/decupagem.py` | régua e caixas em 1080x1920 | **feito (07/12):** `MUNDO_W` por formato, `formato` no `capitulos.json`/arquivo |

## Passos
1. **`kit2d/formato.py`** (novo, ~60 linhas): `TELA`, `MUNDO`, `ZONAS` por formato; `ativa(formato)` chamado antes de importar o resto (o Pool herda o ambiente). Teste: um short antigo renderizado na nuvem com e sem o patch dá os mesmos PNG (md5 dos quadros 1, 45, 200).
2. **Câmera mundo≠tela** em `render2d.py` (`_cam_ctx`, `quadro`, `ultimo_quadro`, `_rosto_cena`, trava do alvo em `camera()`) e `fundos.py` (`X0..Y1`, `CX/CY`, vinheta). `cx`, `cy` continuam frações do MUNDO.
3. **Zonas por formato** em `qa_cena`, nos `valida()` dos moldes e no `compose.py` (legenda e pílula). O `events.json` ganha `"formato"` e `"tela": [W, H]`.
4. **Render por capítulo:** `render2d.py WORK --de T0 --ate T1` renderiza só os quadros do capítulo (numeração global, pula PNG que já existe = retomável se a cota de 5 h estourar). `cenas.json` único com as cenas de todos os capítulos (cada cena com `"cap": N`), ou `cenas_capNN.json` concatenados pelo `gen_cenas` do produtor (um produtor por capítulo, juiz_longo).
5. **Concatenação:** `compose.py WORK [lang] --partes` grava `parte_capNN.mp4` (o compose já monta em blocos e concatena com `-c copy`) e uma mixagem de áudio única da linha do tempo inteira (narração + trilha + sfx) por cima; o mid-roll fica nas pausas entre capítulos (marcar em `capitulos.json`).
6. **Mídia pronta:**
   - imagem: elemento `midia` da decupagem → cena `fundo_foto` com `kb_de`/`kb_para` (Ken Burns lento, 3 a 8 s, LN2) ou elemento `foto` (polaroide) quando divide a tela com a Pipo;
   - vídeo sem nada por cima: segmento ffmpeg direto (`-ss -t`, `scale+crop` para 1920x1080, 30 fps, sem o áudio original) entra na lista de concatenação no lugar dos quadros; é o mais barato (zero quadro do render2d);
   - vídeo com Pipo ou texto por cima: cena `fundo_video` (nova) lê quadros extraídos uma vez na nuvem (`ffmpeg -vf fps=30 WORK/midia/<id>/f%04d.jpg`) e desenha como o `fundo_foto`;
   - todo item com `licenca_id` em `licencas.json` (validação já feita em `kit/decupagem.py`; o registro é do item 4 do A FAZER).
7. **Primeiro cenário largo (tipo C)** + molde C largo (laboratório ou sala), com as superfícies em y de mundo iguais às do vertical.
8. **Piloto de 60 s em 16:9 na nuvem:** 1 cena de cada tipo (A, B, C), legenda, Pipo, mídia pronta; medir tempo de render e ler a legenda numa TV (LT1).

## Arquivos a mudar
`kit2d/formato.py` (novo), `kit2d/estilo.py`, `kit2d/render2d.py`, `kit2d/fundos.py`, `kit2d/moldes/C.py|M.py|H.py`, `kit/compose.py`, `kit2d/CENAS.md`, `kit/qa_check.py` (zonas), cenários largos novos. Já feito: `kit/decupagem.py`.

## Riscos
- **Regressão nos shorts:** tudo depende do padrão `9:16` ser idêntico; o teste do passo 1 (md5) é a trava. Não dá para testar no PC (sem pycairo nem ffmpeg): só na nuvem.
- Cenário tipo B em plano geral mostra a coluna de 1080 px com laterais vazias: o QA tem que acusar câmera 16:9 com zoom < 1,78 em cenário vertical.
- Texto desenhado nos cenários e memes (pílulas, cartazes) foi pensado para o vertical: pode sair pequeno ou cortado na faixa.
- Legenda palavra por palavra por 10 min pode cansar (LT1, a calibrar no 1º longo).
- Render: 1920x1080 tem o mesmo número de pixels do vertical; ~5 s de CPU por s de vídeo → 40 a 60 min por longo, 15 a 25 min em 4 núcleos (só em background na nuvem).
- Vídeo pronto com áudio próprio: sempre sem o áudio original (a licença da trilha pode ser outra).

## Custo estimado
- Desenvolvimento: passos 1 a 3 ~1 dia de agente (~0,6 a 1 M tokens com testes na nuvem); passos 4-5 ~0,5 dia; passo 6 ~0,5 dia; cada cenário largo ~0,5 dia (~0,3 M).
- Por longo: render 15 a 25 min de nuvem; a mídia pronta em tela cheia barateia (sem quadros de cenário).
