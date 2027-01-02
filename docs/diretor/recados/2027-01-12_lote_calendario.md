# Recado: trocas do lote do calendário (aprovado pelo Lucas em 02/01/2027 às 00:46, "Pode ser")

Literal e lote em `docs/diretor/pedidos_lucas/2027-01-02_lote_calendario.md`. O calendário de testes começa em 12/01 (antes 04/01); de 04 a 11/01 é a semana 0, com os agendados como estão. Estas trocas liberam as vagas T1 e T2 de 12/01 em diante. **Nenhuma mexe em vídeo agendado de 02 a 11/01.** Nada disto foi feito em 02/01: só arquivo no main.

Regras para todas as partes: mexer só no horário do post que já existe (não subir de novo, não apagar); conferir depois na rede que a hora mudou e que o post continua um só; gravar no `agendado.json` da pasta na `fila`; se algum passo falhar, o vídeo fica onde está e o Lucas fica sabendo. TikTok sempre com 2 h 30 ou mais entre vídeos. Nenhum texto público diz que foi feito com IA. Rodar `python3 kit/calendario.py` antes e depois.

## (a) TikTok: cortes K1 das 21:35 para as 15:05 (itens 2 e 3)
**Quem faz:** Órion do PC do Lucas, pelo TikTok Studio no Chrome pessoal (poucas abas; fechar cada aba ao terminar). **Quando:** até 11/01 (antes de 12/01).

Já agendados, trocar a hora no mesmo dia (libera a T1 das 21:35):
| Dia | Pasta | De | Para |
|---|---|---|---|
| 12/01 | `2027-01-05_K1` (23 pessoas numa festa) | 21:35 | 15:05 |
| 13/01 | `2027-01-02_K1` (o ano começa em janeiro por causa de um muro) | 21:35 | 15:05 |
| 14/01 | `2027-01-03_K1` (dormiram no dia 2, acordaram no dia 14) | 21:35 | 15:05 |

Ainda pendentes (o Studio recusou com a fila cheia em 30): agendar às 15:05, não às 21:35, quando a fila abrir vaga:
| Dia | Pasta |
|---|---|
| 15/01 | `2027-01-06_K1` (o rei que virou Sol) |
| 16/01 | `2027-01-08_K1` (Nero x Constantino) |
| 17/01 | `2027-01-07_K1` (sete anos de eremita) |
| 18/01 | `2027-01-09_K1` (o emprego de acordar os outros) |
| 19/01 | `2027-01-10_K1` (o emprego no banheiro do rei) |
| 04/01 21:35, ou 20/01 15:05 | `2027-01-04_K1` (fazenda por um pum): fica em 04/01 às 21:35 se a fila abrir vaga até lá; se não, vai para 20/01 às 15:05 |

Se o dia já tiver corte novo às 15:05, o K1 vai às 18:05. Os avals de 12 a 20/01 já contam com o K1 às 15:05 e mandam o corte novo de longo para as 18:05.

## (b) Facebook: cortes K1 das 12:07 para as 13:37 (item 4)
**Quem faz:** quem publica pela API da Meta (Órion do PC do Lucas ou o caminho da nuvem, pela skill `pipo-publicacao`). **Quando:** até 11/01.

Reagendar o post que já existe (mudar só `scheduled_publish_time`; não subir de novo):
| Dia | Pasta | De | Para |
|---|---|---|---|
| 12/01 | `2027-01-07_K1` (sete anos de eremita) | 12:07 | 13:37 |
| 13/01 | `2027-01-09_K1` (o emprego de acordar os outros) | 12:07 | 13:37 |
| 14/01 | `2027-01-10_K1` (o emprego no banheiro do rei) | 12:07 | 13:37 |

Se a API não deixar mudar a hora de um post agendado, não apague: pare e avise o Lucas. Corte novo de longo no Facebook nesses 3 dias vai às 17:07 (está nos avals).

## (c) Trial Reels piloto, 07 e 09/01 (item 5, opcional; não conta para a aposta 3)
**Quem faz:** produção (render das aberturas, até 06/01 e 08/01); publicação do Trial Reel: Órion do PC do Lucas ou o Lucas no app, às 15:00 do dia; **o Lucas promove** a melhor em 24 h pelo celular (08/01 e 10/01, por volta das 15:00). **Quando:** 07/01 e 09/01.

A versão pública das 12:07 não muda. As duas aberturas sobem no Instagram como **Trial Reel** (só para quem não segue) às 15:00, 3 h depois da pública e 3 h antes do reel das 18:03. Se a ferramenta de publicação não tiver a opção Trial Reel, não suba como reel normal: pare e avise o Lucas. Render: só troca o texto e o quadro 0 (`testes/7s_serie/gera_fila.py`).

**07/01, `2027-01-07_S7` (Não tenho nada para vestir).** Hoje começa com "eu abrindo o armário lotado, olhando roupa por roupa...".
- Abertura 1. Texto: "o armário não fecha de tanta roupa e eu: não tenho nada para vestir". 1º quadro: a porta do armário estufada, uma manga escapando pela fresta, ele de toalha na frente.
- Abertura 2. Texto: "festa às 20h e eu conferindo se nasceu roupa nova no armário". 1º quadro: relógio marcando 19:58 em primeiro plano, armário aberto e lotado atrás.

**09/01, `2027-01-09_S7` (Cadê meus óculos?).** Hoje começa com "eu revirando a casa inteira atrás dos meus óculos...".
- Abertura 1. Texto: "eu enxergando tudo perfeitamente enquanto procuro meus óculos". 1º quadro: close no rosto dele de óculos, a casa revirada refletida nas lentes.
- Abertura 2. Texto: "já acusei até o gato de pegar meus óculos". 1º quadro: ele apontando para o gato, o gato olhando direto para a testa dele (onde estão os óculos).

O Lucas promove a de mais alcance em 24 h, ou nenhuma se a pública já foi melhor. Anotar no `videos.jsonl`: `trial_piloto: true`.

## (d) Raptor da reserva vira braço da aposta 2 (item 6)
**Quem faz:** Diretor (escolhe o par e sorteia o braço) e produção (ajustes e portão). **Quando:** pronto até a véspera do dia escolhido, numa vaga T2 entre 12 e 21/01.

Pasta `reserva/2026-12-06_C_raptor` (pronto desde 06/12, rascunho no Metricool, nunca publicado; feito antes das regras de 19 e 22/12).
1. O Diretor escolhe o par da T2 (12 a 21/01) em que ele entra; a capa do braço sai do sorteio do par, não da escolha do tema: A "ESQUECE O RAPTOR DO FILME" ou B "O raptor era do tamanho de um peru". Economiza a produção de 1 dos 10 shorts da T2; o aval do dia ganha a linha do raptor no lugar do short "a definir".
2. A capa vai no 1º quadro do vídeo (é o que mexe no pulo de 3 s), não só na miniatura. Cena do 1º quadro, igual nos dois braços: o raptor de cinema, gigante, encolhendo em cima da balança da cozinha ao lado do peru da ceia. A miniatura do YouTube segue a mesma capa do braço.
3. Tum-pim no 1º segundo; marca Eco no começo (`kit/marca_eco.py`); Pipo conferida pela REGRAS §11 (camadas).
4. Tirar `#jurassicpark` das hashtags (marca de terceiro); ficam #dinossauros e #curiosidades.
5. Gemini (`avaliacao_gemini.md`) e `kit/guardrails.py` de novo. Erro de fato, de texto na tela ou de áudio: pare e mostre ao Lucas.
6. Sai na vaga T2 do dia: YouTube 12:00, Instagram 19:30, TikTok 12:10, Facebook 12:07. Apagar o rascunho antigo do Metricool só depois de o novo estar agendado.

## (e) D1 e Kwai desde 04/01 (itens 8 e 9): dependem do Lucas
**Quem faz:** o Lucas. **Quando:** a partir de 03/01 (D1) e 04/01 (Kwai).

- **D1 (WhatsApp).** O canal existe: https://whatsapp.com/channel/0029VbEXJji8qIzmUGzlkX1J. Nos vídeos semeados, o Lucas posta o link do **YouTube** (nunca o do Instagram) nos primeiros 10 min. Semeados na semana 0: 03/01 18:03 S7 porta; 05/01 18:03 Gelo x Vulcão; 07/01 12:07 S7 vestir; 11/01 12:07 S7 celular. Não semeados (não postar): 04/01 18:03 Corpo x vírus; 05/01 12:07 S7 geladeira; 07/01 18:03 Sol esmagado; 09/01 12:07 S7 óculos. Nunca semear os A/B do PADRAO, cortes, reprises e acervo do TikTok. De 12/01 em diante, a coluna D1 dos avals diz o dia. Julgamento em 17/01 (16 vídeos). Nós não postamos no canal nem mandamos mensagem em nome dele.
- **Kwai.** O Lucas cria a conta (criação e aceite de termos são dele). Depois, 2 por dia à mão, mesmo arquivo, sem marca d'água de outra rede. Semana 0: 04/01 Corpo x vírus e corte do pum; 05/01 S7 geladeira e Gelo x Vulcão; 06/01 corte Aura (rei Sol) e pé no chão (SB, versão do YouTube); 07/01 S7 vestir e Sol esmagado; 08/01 corte Nero x Constantino e dentista (SA); 09/01 S7 óculos e corte do despertador; 10/01 corte do banheiro do rei e café (SA); 11/01 S7 celular e greve (SA). Dos A/B do PADRAO vai só a versão do YouTube. De 12 a 17/01, os vídeos das vagas T. Julgamento em 18/01. Sem conta, nada muda.

## (f) Inversão do PADRAO só depois de 23/01 (item 10)
**Quem faz:** Diretor (agenda a repostagem). **Quando:** de 24/01 em diante.

A "repostagem de janeiro inverte as versões" dos 4 temas de dezembro (`modelo_receita/CICLO_2026-12-28.md`, `PADRAO.md`) não entra antes de 23/01, quando a aposta 2 é julgada, para os dois não medirem o pulo 3 s ao mesmo tempo. Também guardadas até lá: as capas de aviso do vírus ("NÃO DEIXA ELE ENTRAR"), do Gelo x Vulcão ("SAI DE CIMA DO GELO") e do Sol ("QUEM ESTÁ ESMAGANDO O SOL?"), que só saem na repostagem de 3 semanas depois (`series/repost_gancho.md`, a partir de 25/01) e só se a capa A vencer a aposta 2.

## (g) Teste de duração: YouTube às 15:00 de 12 a 21/01
**Quem faz:** produção e publicação. **Quando:** de 12 a 21/01.

O short do teste de duração 25 x 55 s (`testes/2027-01_duracao_25x55.md`) sai no **YouTube às 15:00**, não às 18:03, porque a T1 da série de personagens fica com as 18:00. Instagram e Facebook seguem às 18:03. De 08 a 11/01 nada muda. Escolha do Lucas em 02/01 ("Pode usar sua sugestão"; `pedidos_lucas/2027-01-02_duracao_15h.md`). Cada aval de 12 a 21/01 diz a duração do dia.

## (h) Calendário por bancada, de 12/01 em diante (Lucas, 02/01 00:10, "Pode aplicar o negócio do calendário")
**Quem faz:** produção e publicação. **Quando:** de 12/01 a 08/02. Detalhe em `CALENDARIO_BANCADAS_2027-01.md`; o dia a dia está nos avals.

- **TikTok:** a T1 e a T2 não vão mais inteiras. Às 12:10 e 21:35 sai o TK1: um recorte de até 10 s (gancho e virada) e um de 25 s das mesmas histórias, como cada aval diz. Os cortes K1 seguem às 15:05 (item a) e os novos às 18:05.
- **Facebook:** de 12 a 14/01 ainda leva a T1 e a T2 do dia. De 15/01, às 12:07 e 15:07, repete os 2 melhores das vagas T dos 3 dias anteriores (mesmo arquivo). Os cortes seguem às 13:37 (item b) e 17:07. O Kwai, se existir, leva o mesmo que o Facebook.
- **Pilotos da fábrica:** 15 a 20/01 no YouTube às 09:00 e no Instagram só como Trial Reel às 14:00, com 2 aberturas. 2º episódio dos 3 melhores de 23 a 25/01. Cada quadro parado precisa do ok do Lucas antes do render; sem ok, o piloto passa para o próximo dia livre.
- **Confirmação:** vídeo acima de 3x a mediana da rede no 1º dia vai no dia seguinte para a rede irmã (YouTube ou Instagram), se ainda não tiver ido, e para o Facebook.
- Nada disso reagenda o que já está na fila até 11/01.
