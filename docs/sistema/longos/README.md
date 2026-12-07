# Vídeos LONGOS do PipoPop: o que foi decidido (ponto único de entrada)

Tudo o que o Lucas decidiu sobre longos em 07/12, com o caminho de cada fonte. Quem for implementar ou produzir um longo começa AQUI.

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
1. Motor 16:9 no kit2d (os originais esperam por ele).
2. ~~Roteiro do longo~~ **FEITO (07/12):** `docs/sistema/roteiro/nucleo_longo.md` (regras NL), `espinha_longo.md` (ELC terça, ELH sexta, ELK compilado de domingo), `cartoes_longo/` (22 cartões + `INDICE.md`) e `juiz_longo.md` (rubrica de 20 itens, marcação dos cortes e decupagem por capítulo: `decupagem_capNN.json` + `capitulos.json`). Pendências que dependem de outros itens: `kit/decupagem.py` e `kit/contrato_roteiro.py` ainda não validam longo (entram com os itens 1 e 5); tempos, palavras/min e calibração do juiz a calibrar com o 1º longo.
3. Pipeline do compilado costurado e dos cortes (marcação pelos 2 revisores, fila com data).
4. ~~Registro de licenças da mídia pronta por vídeo~~ **FEITO (07/12):** `docs/sistema/longos/licencas.md` (fontes, armadilhas, crédito, checklist) e `kit/licencas.py` (`validar`, `creditos`, `adicionar`; teste `kit/testes/test_licencas.py`). Falta ligar `validar` ao portão do longo (item 5).
5. Entrar no prompt da produção e na grade de `kit/guardrails.py` (os horários dos longos já estão lá).
