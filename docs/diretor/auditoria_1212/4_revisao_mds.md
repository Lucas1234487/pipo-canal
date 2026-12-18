# Revisão dos MDs (backlog C1, 16/12)

Escopo real: 264 arquivos .md em docs/sistema/ e docs/diretor/ (sem handovers/ e arquivo/), 1,3 MB. Em vez de ler tudo, fiz busca dirigida nos arquivos que a produção, o juiz e o Diretor leem (docs/sistema/*.md, specs/, roteiro/, longos/, docs/diretor/*.md, prompts/, aval/, redes/) para as 4 famílias de regra velha que o Lucas citou. Pesquisas, ciclos, cadernos, cartões de gênero e auditorias são histórico e ficaram de fora. **Não li os 264 arquivos: o item fica em `[~]`.**

## Corrigido direto (factual)
- **Produção às 03:37 (madrugada)**: 03_CICLO.md §1, 05_CONTINUIDADE.md (tabela de rotinas e cadeia), 09_BANCO_DE_PAUTAS.md, ARQUITETURA.md. Agora 13:30 (faz D+1), 2ª tentativa 19:50, pautas 08:00, backlog 22:30 (confere com as rotinas ativas).
- **E-MUSICA "pausado"**: PAUTAS.md (decisão 12/12 nº 2) e ESTADO.md diziam "E-APRES, E-FUNIL e E-MUSICA pausados"; EXPERIMENTOS.md e a decisão posterior do Lucas ("pode colocar as músicas") dizem ATIVO. Corrigido nos dois. Também a frase "com o E-MUSICA pausado, é o mesmo arquivo do IG/FB" (PAUTAS e ESTADO): com E-MUSICA ativo o IG/FB usa upload_pt.mp4 sem cama e o YouTube PT usa upload_pt_yt.mp4 com cama.
- **12:30 -> 13:30** (feito no B4): producao_diaria.md, aval/README.md, PAUTAS.md e ESTADO.md.

## Ainda desatualizado, sem corrigir (precisa de decisão ou de leitura mais fina)
1. **05_CONTINUIDADE.md, cadeia de publicação**: lista Metricool > Buffer > Chrome e fala em Buffer como caminho 2. Na prática: Metricool sem cota até 01/01/2027, Buffer para tudo, YouTube só 2 por 24 h (o 3º é `pendente_api`), IG/FB Chrome primeiro e Buffer de fallback (PAUTAS 15/12). A seção inteira merece reescrita; não mexi para não estragar a trava de cota.
2. **03_CICLO.md §3 (publicação em lote) e a tabela de horários**: ainda mostra braço NOITE/TARDE (20h/15h...). O teste foi cancelado em 08/12; vale a grade CEDO + rodízio (kit/guardrails.py). Tabela inteira para trocar.
3. **05_CONTINUIDADE.md**: vigia 09:23/15:23/20:23, publicação em lote 08:41 e semanal dom 21:47. Não confirmei no painel se essas rotinas ainda existem (vi só 2ª tentativa, backlog, pautas); a produção cita a "janela das 12h" do PC como substituta. Ver pergunta 3.
4. **03_CICLO.md §1**: "M = assunto do momento, 18 a 26 s" e "H e C tirados do banco de pautas" (banco apagado em 07/12, o tema vem do pesquisador/aval). Linhas 3 e 4 do fluxo.
5. **Canal "nasce em inglês"** (specs G1/G2/G3, roteiro/README, longos/README, ESTADO): continua verdadeiro para o vídeo-fonte. O que mudou foi o YouTube em blocos PT do E-IDIOMA (14 a 29/12). Só falta uma nota de "vale até 29/12" nesses arquivos; deixei como está.
6. **Regras duplicadas** (mesmo texto em 2 lugares, hoje iguais, risco de divergir): decisões de 12/12 em PAUTAS.md e ESTADO.md (blocos quase idênticos); regras do aval em aval/README.md, PAUTAS.md e ESTADO.md; centro livre em decupagem.md e producao_diaria.md. Sugestão: PAUTAS.md vira a única fonte e ESTADO.md só aponta.
7. **Auditorias de 12/12** (1_consistencia.md, 3_operacao.md) ainda listam como "NÃO" coisas que o backlog fechou (F6, lugares, centro livre, aval, charme, fuso da trava). Não editei: é registro histórico; este arquivo e o BACKLOG.md são o estado atual.

## Perguntas só do Lucas
1. O **E-IDIOMA** (14 a 29/12) deve virar "canal em PT de novo" nos docs se o PT ganhar, ou o EN fica como vídeo-fonte para sempre? (muda quantos arquivos precisam de nota.)
2. Posso **reescrever a seção de publicação** do 05_CONTINUIDADE.md/03_CICLO.md com a cadeia de hoje (Buffer + pendente_api + janela do Chrome), aposentando Metricool como caminho 1?
3. As rotinas **vigia (09:23/15:23/20:23), publicação em lote 08:41 e semanal de domingo** ainda estão ligadas, ou a produção das 13:30 + janela do PC + rodada de pautas as substituíram? (Se substituíram, tiro do 05_CONTINUIDADE e do ARQUITETURA.)
4. **Fixar comentário IG/FB**: se a Meta realmente não tem endpoint, o fixado fica para sempre no Chrome; aceita?

## Respostas do Lucas (18/12, "Aprovo tudo")
1. E-IDIOMA: decidir PT ou EN só quando o teste fechar, em 29/12. Até lá, nada muda nos docs.
2. Publicação: reescrita no 05_CONTINUIDADE.md e no 03_CICLO.md §3 com a cadeia de hoje; Metricool vira só reserva (cota volta 01/01/2027).
3. Rotinas: conferidas em 18/12. A publicação em lote das 08:41 e as vigias de 09:23/15:23/20:23 não existem; a vigia é 1x por dia às 10:17 e a semanal de domingo 21:47 segue. 05_CONTINUIDADE e ARQUITETURA corrigidos.
4. Fixado no IG/FB: só pelo Chrome (a API da Meta só oculta, não fixa); sem Chrome, pula.
