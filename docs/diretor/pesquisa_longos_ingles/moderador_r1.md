# Moderador, rodada 1 (07/12/2026)

Base: 00_regras, 00_contexto, pesquisas 01-06, r1_01 a r1_06. P1, P2, P5 e a grade (2 originais + 1 compilado) são decisões do Lucas. "Canal novo" e "2 longos/semana" (01, 02, 03) ficam registrados e não entram aqui. Fiz 1 busca: reli o Buffer (24/07/2026, ~1,8 mi de vídeos), que separa longos de Shorts.

**Correção de data:** o horário de verão dos EUA começa em **14/03/2027** (2º domingo de março), não em 8/03. Brasília = ET+2 até 13/03 e ET+1 a partir de 14/03.

## 1. Consensos

**P3, grade e duração.**
- Original: 8 a 12 min. A faixa de 5 a 15 min tem APV mediano de 30% (AIR, 21.755 longos), e o mid-roll só existe a partir de 8 min (página oficial 6175006).
- Compilado: 10 a 12 min, nunca 28 min ou mais (AIR: APV de 8-12%, que subiu para 16-22% quando encurtaram).
- Compilado por TEMA, não por pilar: "tudo do C" é o "parece template" da política de jul/2026.
- Compilado só com shorts que nasceram em EN (05).
- A grade cheia não existe nas primeiras semanas (04, 05).
- Se não couber, cortam-se shorts, com o M primeiro (02, 04, 05): o M tem vida curta, e o C alimenta os longos.

**P4, roteirista de longo.** Vale a arquitetura do 01, com estes acréscimos:
- `nucleo_longo.md`, espinha de 4 a 6 capítulos de ~90 s, re-gancho a cada ≤90 s.
- Uma `decupagem_capNN.json` por capítulo e um produtor por capítulo. O molde reaproveitável vem antes de elenco novo (05).
- L1/L2 suspensos.
- O cartão declara se os capítulos ficam ligados ou desligados (AIR: capítulos atrapalham em história e ranking).
- Juiz: as 6 checagens do 01, mais "a estrutura varia entre longos" e "sem mesma situação com o mesmo desfecho" (02, texto de jul/2026).
- Ficha de promessa no `capitulos.json` (04). `gancho_longo.py` fino (05).
- Cada capítulo nasce de uma pergunta "que se manda a um amigo" (06).
- Cartões reescritos para os EUA (03).

**P6, virada para o inglês.** Ordem do 05:
1. `PIPO_LANG` + `textos.json`.
2. `faixa_<lang>`, com a faixa PT localizada e ~15% de folga.
3. Regras por idioma em `gancho.py`, `contrato_roteiro.py` e `guardrails.py`.
4. Piloto de 3 shorts EN medindo palavras por segundo.
5. Recalibrar os tetos.

E também:
- Vozes: a Pipo com Emma ou Ava (teste cego); Andrew como narrador do longo.
- Faixa PT própria. A dublagem automática, se existir, é apagada antes (página oficial 13338784).
- Azure F0 antes de 01/02/2027.
- Medição por idioma do áudio, Intro de 30 s e APV (meta ≥30%), com `lang_audio` em `dados.py`.
- Revisão por nativo americano antes de escalar (06).

**P7, short para longo.**
- Related video. Exige "advanced features": verificar no canal.
- O longo paga o gancho em 5 a 10 s, sem vinheta (blog oficial).
- Escolha: C ou H com retenção ou envios acima da mediana e com ≥5 subperguntas.
- O título do longo reusa a pergunta do short. Marcar `longo_planejado` no `meta.json`.
- Expectativa: o 1º longo de um canal novo costuma ficar na casa das centenas de views (vidIQ: mediana de 180 em 30 dias).

## 2. Decisões por mérito

### (a) Dias: TERÇA, SEXTA e DOMINGO (sai a quinta)
- **Manter ter/qui/dom (04, 05):** cria hábito e espaçamento regular. O "qui 19h" citado, porém, é dado de **Shorts**.
- **Trocar (06), confirmado na busca:** nos LONGOS, o Buffer põe domingo como melhor dia, depois terça e segunda. Sexta é moderada e **quinta é a pior**: qui 14h teve fator 0,11, contra 0,70 em sex 12h e 0,95 em dom 10h.
- **Veredito:** vence a troca, porque o lado de manter usou dado do formato errado. O espaçamento ter→sex→dom (3/2/2 dias) continua regular. Como é engajamento de terceiros, a escolha será revista depois de 8 semanas com o Analytics próprio.
- **Distribuição:** terça = original vindo do C (explicativo/what-if); sexta = original vindo do H (história real/ranking); domingo = compilado (dia de TV, a maior tela nos EUA).

### (b) Horários
Longo de manhã: o Buffer diz que as manhãs de 8h a 11h rendem mais, e o vídeo deve sair 1 a 2 h antes do pico. Há também um motivo operacional: o longo precisa estar público para o Related video do short ligado, que sai à noite.

| Vídeo | ET | Brasília até 13/03/27 | Brasília desde 14/03/27 |
|---|---|---|---|
| Longo terça | 9h | 11h | 10h |
| Longo sexta | 11h | 13h | 12h |
| Longo domingo | 9h | 11h | 10h |
| Short M | 18h | 20h | 19h |
| Short C | 19h | 21h | 20h |
| Short H | 20h | 22h | 21h |

Shorts à noite: segundo o Buffer, os picos ficam entre 18h e 21h, e a faixa de 12h a 17h é a pior (exceto na sexta). Fica descartado o M às 12h-13h ET (06). 20h ET = 17h no Pacífico.

**Teste de horário:** 14 dias a partir de D+3, alternando os dias.
- Braço NOITE: horários da tabela.
- Braço TARDE: M às 13h, C às 15h e H às 16h ET (15h, 17h e 18h em Brasília).
- 7 observações por braço e por pilar. Métrica: views e engaged views em 72 h, cada pilar comparado com ele mesmo.
- O TARDE só vira padrão se ficar ≥20% acima na mediana em 2 dos 3 pilares; senão, fica o NOITE.
- Os longos não entram no teste: depois de 8 semanas, passam a seguir a aba "Quando seus espectadores estão no YouTube".
- IG/FB em PT continuam por volta de 19h-20h em Brasília (05).

### (c) Corte de shorts
Com custo bruto (2 × 3-5 M + 1 M), a grade não fecha com 21 shorts (conta do 05). Por isso o corte é planejado, em degraus, um por semana:
1. Sai o M (fica no máximo 1 por semana, para um assunto excepcional): 14 por semana.
2. H cai para 4 por semana e C continua diário: 11 por semana.
3. 1 short por dia, alternando C e H: 7 por semana (~3,5 M).
4. Piso de 5 por semana. Abaixo disso, quem decide é o Lucas.

Gatilhos (tokens por vídeo registrados em `dados.py`):
- Desce 1 degrau se a semana passou do teto ou se a cota de 5 h estourou 2 vezes ou mais.
- Desce 2 degraus se o 1º original medir mais de 4 M (05).
- O M sai antes do gatilho de custo se a mediana de views em 72 h dele ficar abaixo de 70% da de C e H por 2 semanas.
- Sobe 1 degrau depois de 2 semanas seguidas abaixo de 85% do teto.

Apoio fraco, só correlação: com 35 ou mais Shorts por mês, o ganho de views por longo some (Metricool, via 01).

### (d) F3/F4 contra o CTA do short ligado
- **Lado do YouTube:** o guia oficial pede CTA falado e visual nos últimos 5 s.
- **Lado do núcleo (01):** F3/F4 proíbem verbo de pedido e gesto para botão, e o loop é a força do short.
- **Decisão** (síntese do 01, apoiada por 04, 05 e 06), válida só para shorts com Related video (cerca de 2 por semana):
  - O CTA falado é uma pergunta em personagem que o longo responde ("But what happens after the pop?"). Ela pode emendar no quadro 0, e assim o L1 continua.
  - O CTA visual é a etiqueta "Full story ↓" nos últimos 3-5 s, apontando para a pílula do Related video.
  - Sem verbo de pedido, sem a Pipo apontando e sem dizer "link below".
- **Por que vence:** cumpre o "falado e visual" do YouTube sem violar F3/F4 nos outros 95% dos shorts. A etiqueta aponta para conteúdo, não para engajamento.
- **Checagem:** depois de 4 shorts ligados, se a retenção cair mais de 10% contra a mediana do pilar, a etiqueta sai.

## 3. Implantação
D = 1º short EN e troca da cara do canal (estimativa ≈12/12/2026). S1 é a semana que começa em D.

- **Fase 0 (≈07 a 11/12):**
  - Inversão do kit.
  - Cartões EN dos gêneros que "viajam melhor" (03).
  - Teste cego Emma × Ava.
  - Checar Related video e advanced features.
  - Escolher 2 TEMAS DO MÊS (ex.: corpo humano, espaço) para agrupar os shorts.
  - Shorts PT só de C e H.
  - D é marcado quando o checklist fechar.
- **Fase 1 (S1):**
  - D e D+1: piloto com 3 shorts EN. D+2: recalibração.
  - A partir de D+3: C e H diários, com pelo menos metade nos temas do mês.
  - No dia D: descrição, banner e idioma padrão EN. Vídeos PT marcados como PT, numa playlist "Pipo em português".
  - Terça, sexta e domingo ficam só com shorts. Não há longo vertical para tapar buraco.
  - O motor 16:9 começa.
- **Fase 2 (S2):**
  - Teste de horário.
  - Motor 16:9 aceito quando renderizar 60 s com 3 cenários re-enquadrados e passar no QA.
- **Fase 3, 1º compilado:**
  - Gatilho: ≥8 shorts EN do mesmo tema. Sai no domingo seguinte (previsão S3, ≈27/12, feriado bom para TV).
  - Domingo sem tema com 8 shorts fica vazio. Nunca se faz compilado "do pilar".
- **Fase 4, 1º original:**
  - Na terça depois do aceite do motor (previsão S4, ≈05/01/2027).
  - Vem do C de melhor retenção. O short ligado sai na mesma noite.
  - O custo medido alimenta a escada (c). A sexta ainda fica vazia.
- **Fase 5, grade cheia (S5, ≈12/01):** terça, sexta e domingo.
- **Revisão em 01/02/2027:** Azure, APV, Intro de 30 s, fatia da faixa PT e os dias. Depois disso, a competição top 22 de gêneros de longo.

## 4. Descrição e banner

**EN:**
> Hi, I'm Pipo 🌽, a corn cob that pops every time something finally clicks.
> Weird-but-true science, real stories with a twist, and the thing everyone's talking about, explained fast.
> Shorts every day.
> Long videos every Tuesday, Friday and Sunday: deep dives that answer the question a Short left open, plus Sunday specials that tie a whole topic together.
> 🎧 Every video also has a Portuguese audio track (Settings > Audio track).
> New here? Start with the pinned video. Subscribe and pop with me 🍿

**PT:**
> Oi, eu sou o Pipo 🌽, uma espiga de milho que estoura toda vez que alguma coisa finalmente faz sentido.
> Ciência estranha mas verdadeira, histórias reais com reviravolta e o assunto do momento, explicado rápido.
> Shorts todo dia.
> Vídeos longos toda terça, sexta e domingo: mergulhos que respondem à pergunta que um Short deixou no ar, e especiais de domingo que costuram um tema inteiro.
> 🎧 Todos os vídeos têm áudio em português. Se não tocar sozinho: Configurações > Faixa de áudio.
> Chegou agora? Comece pelo vídeo fixado. Inscreva-se e estoure comigo 🍿

O que mudou no rascunho do Órion:
- Saiu "marathons", que remete a fundo infantil e a conteúdo reusado (02). Entrou um termo que descreve o valor agregado.
- "Learn" virou "clicks".
- Entrou o aviso da faixa PT (05) e o vídeo fixado.
- Um único pedido ("Subscribe", que o YouTube permite).
- Sem "send it to a friend", "kids" e "all ages".

**Banner:**
> Weird-but-true science, explained fast.
> Shorts daily · Long videos Tue · Fri · Sun

## 5. Rodada 2
**Não há rodada 2: consenso final.** O que resta é empírico: TARDE × NOITE, Emma × Ava, o custo real do original e a fatia da faixa PT. Isso se resolve com os testes e gatilhos acima, não com debate.

## 6. Para o Lucas
1. **Data D:** fica "quando o checklist da fase 0 fechar" (≈12/12), em vez de uma data fixa? *Recomendo que sim: estrear com o kit não invertido gera shorts EN ruins.*
2. **Abaixo do piso de 5 shorts por semana:** se ainda assim os originais estourarem, o que entra? *Recomendo mais cota. Depois, o original de sexta vira um explicativo de 8 min com molde 100% reaproveitado. Não zerar os shorts: eles são a porta do Related video.*
3. **Revisão de um nativo americano** (cartões e os 10 primeiros roteiros) e **consulta jurídica** sobre "not made for kids" antes de 01/02? *Recomendo as duas: errar a marcação leva o RPM de ~US$10 para ~US$0,33 e traz risco de FTC.*
4. **A Pipo no longo:** *recomendo a Pipo (Emma/Ava) no cold open, nas pontes e no fecho, e o Andrew narrando o corpo em ritmo de documentário.* Aprova?

## Respostas do Lucas (07/12, depois do veredito)
1. Estreia em inglês: AMANHÃ (08/12). O kit é invertido hoje; a produção da madrugada de 08/12 já sai em inglês; a cara do canal (descrição e banner) muda no dia do 1º short EN.
2. Orçamento: o Lucas decide os cortes; por enquanto 3 shorts/dia e 3 longos/semana (2 originais + 1 compilado). A regra de corte em degraus fica só como proposta, sem gatilho automático.
3. Revisão: só um americano nativo (cartões e 10 primeiros roteiros). Sem consulta jurídica por ora.
4. Pipo no longo: trama SECUNDÁRIA dentro do vídeo, sem destaque, interagindo com o ambiente. O longo usa, além da animação do kit e das vozes de IA, MÍDIA PRONTA de domínio público ou licença livre (com registro de licença e atribuição) quando couber.
