# Vídeos LONGOS do PipoPop: o que foi decidido (ponto único de entrada)

Tudo o que o Lucas decidiu sobre longos em 07/12, com o caminho de cada fonte. Quem for implementar ou produzir um longo começa AQUI.

## VIRADA DE 19/12 (Lucas): 4 longos por semana; vale ACIMA de tudo o que está abaixo
Texto literal: `docs/diretor/pedidos_lucas/2026-12-19_ecossistema.md`. Regras: `docs/diretor/ecossistema/regras.md`. Decisões: `docs/diretor/DECISOES_LUCAS.md`.

### Grade (a partir de quarta 23/12; `kit/guardrails.py` LONGOS, GRADE4_DESDE)
| dia | formato | pasta | horário (Brasília) | o que é |
|---|---|---|---|---|
| quarta | dark | `AAAA-MM-DD_LD` | 11:00 | imagens e vídeos da internet com licença, narrador sem rosto (o formato de 15/12: imagem real 80%+) |
| sexta | animação séria | `_LA` | 11:00 | motor 2D da Pipo em 16:9, tom sério e adulto |
| sábado | 3D | `_L3` | 11:00 | Blender por script; o Lucas escolhe o estilo depois de ver as prévias |
| domingo | curta cinematográfico | `_LF` | 11:00 | "visão didática e bonita para algum assunto que talvez não seja tão interessante, mas é importante" |
- `checa_longo_semana`: até 4 longos por semana ISO, um por dia da grade, cada pasta com o sufixo do formato do dia. Antes de 23/12 vale a regra de 12/12 (1 por semana).
- **Duração:** 8 a 10,5 min (480 a 630 s) em todos os formatos (Lucas, 09:46: "no mínimo 8 minutos a todos"). `LIMITES_LONGO` e `decupagem.DUR_LONGO`.
- **Idioma:** o longo nasce em português (upload.mp4 PT em todas as redes) e o YouTube recebe a **faixa de áudio EN** (`python3 kit/faixa_en.py WORK` -> `faixa_en.mp3`; sem ela, FALHA, ou AVISO com `faixa_en_motivo`). Não há mais `upload_pt.mp4`.
- **meta.json do longo:** `"rotatividade": "alta" | "normal"` (obrigatório desde 23/12), `"lang_audio": "pt"`, horário 11:00 do dia.
- **Temas:** política, religião e futebol liberados; miniatura e arte sem escudo de clube nem rosto de jogador (AVISO).
- **Mídia:** domínio público, CC0, CC BY com crédito e os bancos grátis (Pexels, Pixabay, Unsplash, Coverr, Mixkit) com URL, data e licença guardadas (`kit/licencas.py`). Nunca Giphy, Tenor, Google sem licença ou ESA.
- **Tudo grátis**, sem exceção (ferramentas, voz, 3D).

### Produção de cada longo (ordem)
1. **Pauta:** tema, ângulo do momento, rotatividade (alta se o gancho é viral do dia), série e público.
2. **Documento-mãe `mae.md`** (um texto, quatro saídas; seção 3.4 de `/mnt/project-files/pipopop/ecossistema/43_ecossistema_loja.md`). Um arquivo por tema na pasta do longo, com os blocos: `pauta`, `fatos` (2 fontes por fato), `capitulos` (3 a 6; cada um marca se tem corte candidato e a duração alvo), `pratica` (só no guia), `arte` (estampa que vira cena), `chamada` (texto da cena final dos cortes, uma chamada só) e `legenda` (título, descrição, fixado). Dele saem o guia/e-book, o roteiro do longo, a cena de arte e a estampa. Pesquisa e fatos são escritos uma vez só.
3. **Roteiro** a partir do `mae.md`, com os **6 cortes candidatos** já marcados em `cortes_candidatos`.
4. Produção, render, compose, faixa EN, QA (Gemini + QA-Claude amostrado) e portão `kit/guardrails.py` (checa_longo).
5. **Cortes:** `kit/cortes.py registra WORK` depois do longo aprovado.

### Cortes (`kit/cortes.py`, `kit/contrato_roteiro.py`)
- 6 marcados, 3 publicados por longo desde 02/01/2027 (os outros são reserva, sem data), com cena própria em pé e datas da REGRAS §5.7. Meta de 20 shorts por semana e piso de 2 por dia, somando os próprios (`checa_grade`).
- Só para longo fora de qua, sex, sáb e dom: alta rotatividade: 2 cortes no dia do lançamento e o resto até +3, um por dia. Normal: 1 no dia e o resto até +6, um por dia.
- O 1º corte só sai depois do longo público (`checa_corte_apos_longo`).
- **Cena final de 3 s** só no corte (roteiro com `"corte_de"` e `"cena_final": {"dur_s": 3, "chamada", "fala", "tela", "fala_fb"}`): chamada para seguir e para o produto do momento (REGRAS §5.2, P4): `chamada` = siga, curtir, comentar, guia ou loja; siga pode vir junto de guia ou loja, e comentar vale junto de guia ou loja. No Facebook sem "curte/curtir" falado (`fala_fb`). Gancho e corpo do corte sem verbo de pedido. Corte não precisa de loop.
- Dias sem longo (segunda, terça, quinta): 1 short extra em loop, sem cena final.
- **Visual da cena final (Lucas, 22/12: "articulada, se aproximando da câmera, rosto curvado, fim de desenho animado, sem ser infantil, bonito e nostálgico, fundo e acessórios modulares pelo tema"):** `python3 kit2d/cena_final.py <pasta do corte> [--tema ceu|historia|natureza|ciencia|natal|generico] --troca`. A Pipo anda até a câmera (braços e pés articulados), se inclina com o corpo curvado e lente no rosto, olha para a lente, acena e fecha em iris-out; acabamento de película (matiz quente, grão, vinheta). Fundo e acessórios (cabeça e mão) vêm de `TEMAS`; sem `--tema`, adivinha por título e hashtags e grava `meta.cena_final.tema`. Novo tema = nova entrada em `TEMAS`. A Pipo continua sem fala e sem bordão (R81). `--troca` substitui os últimos 3 s do upload.mp4 (áudio intacto, até 3,8 MB); troca de upload depois de agendado exige apagar e reagendar as redes.

O texto abaixo é histórico (grades de 07/12 e 12/12). Onde contradisser esta seção, vale esta seção.

## AVALIAÇÃO DO 1º LONGO (15/12, Lucas: "péssimo"); vale ACIMA da virada de 12/12
O 1º longo (2026-12-15_LC) foi reprovado. Daqui em diante o longo é um **vídeo de informação sério**, no tom de documentário/canal de curiosidades:
- **Imagem real o tempo todo**: foto, documento, mapa, arquivo histórico, vídeo de domínio público, cobrindo a tela inteira (sem moldura). Troca de imagem a cada 3 a 6 s, com zoom/pan lento. Meta: 80%+ do tempo com imagem real; o que não existir com licença livre é criado em estilo realista/infográfico limpo, NÃO no nosso traço de desenho.
- **Pouco do nosso estilo**: nada de cenário desenhado, cores de desenho ou efeitos de cartoon. A Pipo aparece no máximo como assinatura discreta (abertura de 1 s e o fim, F6), não reagindo no canto o vídeo inteiro.
- **Tom sério**: narrador fixo (Andrew/Antonio) em ritmo de documentário, trilha discreta, texto na tela só para nomes, datas e números (fonte limpa, sem balão).
- Checagem: o QA-Claude mede o % do tempo com imagem real (pede `cobertura_imagem_real` no meta.json) e dá CORRIGE abaixo de 80%.

## VIRADA DE 12/12 (Lucas): sem cenários; vale acima de tudo o que está abaixo
"Não compensa fazermos cenários, temos que fazer vídeos como [o estudo do Peter Jordan], o canal Acredite ou Não e o Filosofatos." Formatos ALTERNADOS, um longo de cada por vez:
- **L-LISTA** (modelo Acredite ou Não, do Peter Jordan): "N coisas/casos/lugares que...", 8 a 12 itens, cada item com mini-gancho, fato surpreendente e prova; o melhor item guardado para o fim (LC5). Ritmo de troca visual a cada 2 a 4 s.
- **L-ENSAIO** (modelo Filosofatos): UMA ideia, paradoxo ou pergunta filosófica/científica desenvolvida do começo ao fim, com exemplos do dia a dia, experimento mental e uma virada; tom de conversa, não de aula.
- **Visual: sem cenário construído.** Foto, vídeo, gravura, mapa e documento reais de licença livre (licencas.md: domínio público, CC0, CC BY com crédito), com zoom/pan lento, recortes, setas, destaques e texto grande na tela; a Pipo pequena num canto reagindo (gesto e expressão, P0). Lucas: "ambos, sem problemas do que vier, e o que não tiver na net como queremos devemos criar": o que não existir com licença livre é CRIADO (imagem gerada ou ilustração 2D simples do kit, um objeto, não um cenário).
- **Validação do tema antes do roteiro (Peter Jordan):** demanda (busca e vídeos com views altas sobre o tema), concorrência (quem já fez e como dá para fazer melhor) e quanto o tema paga (nicho de CPM). Registrar as 3 no roteiro.
- **Idioma:** acompanha o E-IDIOMA (docs/diretor/EXPERIMENTOS.md); depois dele, o vencedor.
- **Ritmo (12/12, Lucas): 1 longo por semana, terça 11:00**, alternando L-LISTA e L-ENSAIO, enquanto o fluxo novo é validado. A grade de 3 por semana abaixo fica suspensa até o Lucas subir o ritmo; o compilado de domingo também.
- Consequência: o motor 16:9 (A FAZER 1) só precisa de mídia pronta + Pipo no canto + texto; "cenário vertical em faixa" e "cenário largo" saem do escopo.

## Fontes (detalhe e porquês)
- Decisões do Lucas, item por item: `docs/diretor/pesquisa_longos_ingles/decisoes_sabatina_0712.md` (itens 15 a 20) e "Respostas do Lucas" no fim de `docs/diretor/pesquisa_longos_ingles/moderador_r1.md`.
- Veredito do debate (grade, horários, fases): `docs/diretor/pesquisa_longos_ingles/moderador_r1.md`.
- Pesquisas: `docs/diretor/pesquisa_longos_ingles/01_opus_arquitetura_longo.md` (estrutura), `02_sonnet_compilados_politicas.md` (compilado e política), `04_haiku_canais_animados_eua.md` (canais de referência), `05_sonnet_operacao_pipeline.md` (custo e pipeline).
- Gêneros dos longos (top 22 EUA): `docs/diretor/generos_eua/top22_longos.md`.

## Grade (3 por semana, decisão do Lucas; corte é de short, nunca de longo)
| dia | tipo | horário Brasília (ET+2 até 14/03/2027, depois ET+1) | formato |
|---|---|---|---|
| terça | ORIGINAL, tema de ciência/curiosidade (vem do pilar C) | 11:00 | horizontal 16:9, 8 a 12 min |
| sexta | ORIGINAL, história/não ficção contada como filme (vem do pilar H) | 13:00 | horizontal 16:9, 8 a 12 min |
| domingo | COMPILADO costurado | 11:00 | vertical, 8 a 12 min |
A quinta saiu por dado (Buffer: pior dia para longo). Dia sem longo pronto fica só com shorts; nada de longo improvisado.

## Original (terça e sexta)
- Tema: de preferência NOVO; cerca de 45% inspirados em shorts (aleatório previsível). Sempre que o longo nascer de um short, o short ganha o link "Related video" para o longo.
- Gênero: um do `top22_longos.md`; cartões em `docs/sistema/roteiro/cartoes_longo/INDICE.md`.
- Estrutura (pesquisa 01): cold open entregando a promessa até 0:10; 4 a 6 capítulos; re-gancho a cada 60 a 90 s (nova lacuna antes de fechar a anterior); payoff que fecha o loop grande; tela final. Sem o loop dos shorts.
- Pipo: TRAMA SECUNDÁRIA, sem destaque, interagindo com o ambiente; não fala (gesto e sons). Narrador com voz variada pelo tema.
- Mídia: animação do kit + vozes de IA + MÍDIA PRONTA de domínio público, CC0 ou CC BY (com crédito na descrição), sem limite de proporção; usar a mais interessante e, se economizar processamento, melhor. Registrar a licença de cada item por vídeo.
- Idioma: nasce em inglês; faixa de áudio PT no YouTube; versão PT também vai para Instagram/Facebook.

## Compilado (domingo)
- O Diretor decide o recorte (tema, pilar ou melhores).
- Costurado, como pede a regra de monetização: pontes NOVAS da Pipo entre os blocos, fio condutor e capítulos; tirar o loop e o pedido final de cada short. Compilado cru arrisca "conteúdo reutilizado/inautêntico" para o canal inteiro.
- Só com shorts EN: precisa de pelo menos 8 shorts EN do mesmo tema.

## Cortes dos longos (ideia do Lucas, item 20)
- Na revisão de cada longo, DOIS revisores separados (um de longo, um de short) marcam "da cena X até a cena Y" que viram corte.
- O trecho fica salvo na base e entra na fila com data, alguns dias a uma semana depois do longo; o Diretor decide se lança e em quais redes.
- O corte ganha abertura própria que se sustente sozinha, loop e o gesto final da Pipo; no YouTube sai em EN com faixa PT e "Related video" para o longo; no IG/FB, a versão PT.
- Original é 16:9: o corte é redesenhado em vertical pelo motor (custo de render, não de tokens).

## Custo (medido/estimado, 05_sonnet_operacao_pipeline.md)
Short ~0,5 M tokens; longo original 3 a 5 M; compilado 0,8 a 1,2 M; corte ~só render. Longos são o caminho mais curto para as horas de exibição do YPP (canal ainda não elegível em 07/12).

## A FAZER
1. Motor 16:9 no kit2d (os originais esperam por ele). **PROJETO (07/12):** `docs/sistema/longos/motor_16x9.md` (tela 1920x1080 separada do mundo, que mantém altura 1920 px e fica com 3413 px de largura; 3 tipos de cena: mídia pronta, cenário vertical em faixa, cenário largo; render por capítulo e concatenação; zonas do 16:9). Já no código: `kit/decupagem.py` com `formato`/`MUNDO_W`. **Falta o motor em si** (`kit2d/formato.py`, câmera mundo≠tela, zonas no compose/QA/moldes): só testável na nuvem (o PC não tem pycairo nem ffmpeg).
2. ~~Roteiro do longo~~ **FEITO (07/12):** `docs/sistema/roteiro/nucleo_longo.md` (regras NL), `espinha_longo.md` (ELC terça, ELH sexta, ELK compilado de domingo), `cartoes_longo/` (22 cartões + `INDICE.md`) e `juiz_longo.md` (rubrica de 20 itens, marcação dos cortes e decupagem por capítulo: `decupagem_capNN.json` + `capitulos.json`). Validação **FEITA (07/12):** `kit/decupagem.py` valida o WORK de longo (`capitulos.json` + `decupagem_capNN.json`: ids `CnTk`, capítulos colados, 8 a 12 min, 4 a 6 capítulos, sem loop, gesto final só no fim, Pipo com `arco`, mídia com `licenca_id` conferido em `licencas.json`, cast igual, `bloco_short` do compilado, `cortes_candidatos`) e `kit/contrato_roteiro.py` valida `contrato_longo` (gênero de `cartoes_longo/INDICE.md` com o tipo certo, narrador da lista, sem loop, sem verbo de pedido em nenhuma fala); teste `kit/testes/test_longo.py`. Shorts sem mudança. Pendências: tempos, palavras/min e calibração do juiz a calibrar com o 1º longo.
3. Pipeline do compilado costurado e dos cortes (marcação pelos 2 revisores, fila com data). **PROJETO (07/12):** `docs/sistema/longos/compilado.md` (corte de cada short pela frase-ponte do loop, pontes novas, `bloco_short` na decupagem, política do YouTube citada) e `docs/sistema/longos/cortes.md` (marcação em `cortes_candidatos`, base `dados/cortes.jsonl`, `data_alvo` = longo + 3 a 7 dias, pasta `fila/AAAA-MM-DD_K<n>/`, redesenho vertical como janela do mesmo mundo). Validação da marcação e do `bloco_short` já no `kit/decupagem.py`. **Falta:** `kit/compilado.py` e `kit/cortes.py` (+ testes) e as colunas `lang_audio`/`tema` em `kit/dados.py`.
4. ~~Registro de licenças da mídia pronta por vídeo~~ **FEITO (07/12):** `docs/sistema/longos/licencas.md` (fontes, armadilhas, crédito, checklist) e `kit/licencas.py` (`validar`, `creditos`, `adicionar`; teste `kit/testes/test_licencas.py`). Falta ligar `validar` ao portão do longo (item 5).
5. Entrar no prompt da produção e na grade de `kit/guardrails.py` (os horários dos longos já estão lá). Parte feita: `kit/contrato_roteiro.checa` desvia para `checa_longo` quando o roteiro tem `contrato_longo`; `kit/decupagem.checa_pasta` reconhece o WORK de longo. Falta: o `kit/gancho.py` (portão do short) não sabe de longo, e o `kit/licencas.py validar` ainda não é chamado pelo portão.
