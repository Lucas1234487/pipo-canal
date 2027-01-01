# Pacote para o revisor americano nativo (pendência do Lucas, envolve dinheiro)

Pesquisa de 07/12/2026. **Nada foi contratado nem criado em conta nenhuma.** Este arquivo é só para o Lucas decidir.

## 1. Onde contratar
| Opção | Como é | Preço (fontes) | Quando usar |
|---|---|---|---|
| Fiverr (gig "proofread to sound native"; filtrar vendedor dos EUA) | Pacote fechado por faixa de palavras, rápido, avaliações visíveis | Guia da Fiverr: revisão a US$ 0,02 a 0,10 por palavra ([guia](https://www.fiverr.com/resources/guides/writing-and-copywriting/proofreading-costs)); guia de edição de livros (jan/2026): US$ 0,02 a 0,06 por palavra ou US$ 37 a 54 por hora ([guia](https://www.fiverr.com/resources/guides/writing-and-copywriting/book-editing-costs)). Anúncios de nativo com horário: cerca de US$ 50/h. Vendedor "nativo" nem sempre é dos EUA: perguntar a cidade/estado | Piloto barato e teste de 2 ou 3 candidatos |
| Upwork (contratação por hora ou valor fixo) | Escolhe pelo perfil e histórico, contrato contínuo | Não achei tabela de revisor de roteiro; referência de edição/YouTube US$ 15 a 50 por hora ([ZipRecruiter](https://www.ziprecruiter.com/Jobs/Hourly-Youtube-Video-Editor), consultado 07/12/2026). Para quem escreve bem em inglês americano, esperar US$ 25 a 60 por hora | Revisor fixo recorrente |
| Editorial Freelancers Association (the-efa.org, diretório de editores dos EUA) | Editores profissionais, quase todos nos EUA | Tabela 2026 (publicada em 04/05/2026): copidesque de não ficção 3,0 a 4,0 centavos por palavra, US$ 45 a 60/h; marketing 3,0 a 4,0 ¢, US$ 50 a 60/h; revisão de texto 2,0 a 3,0 ¢ ([EFA](https://www.the-efa.org/rates/)) | Teto de qualidade e preço de referência para negociar |
| Reedsy (marketplace de editores) e Editor World | Plataformas de editores | Editor World 2026: a partir de cerca de US$ 0,021 por palavra, maioria entre US$ 0,025 e 0,05 ([Editor World](https://www.editorworld.com/article/what-is-copy-editing)); Reedsy cita US$ 35 a 65/h | Alternativa se Fiverr/Upwork falharem |

Leitura honesta: o mercado profissional dos EUA fica em **US$ 0,03 a 0,05 por palavra** ou **US$ 40 a 60 por hora**. Pedidos mínimos de Fiverr/Upwork costumam ser maiores que o texto de um short (130 palavras), então vale fechar em lote ou por hora.

## 2. O que pedir ao revisor
Revisor de **voz americana** (não gramática): naturalidade, gíria de época, humor, ritmo falado, falso amigo do português, tom do gênero, termos medidos em unidades dos EUA (feet, miles, °F, dólares), nada que soe tradução. Pedir amostra paga de 100 palavras antes do pacote. Critério de escolha: mora nos EUA, escreve ou edita roteiro/legenda curta, entende YouTube Shorts. NDA simples não é necessário; avisar que o texto vai ao ar.

## 3. Brief em inglês (colar para o revisor)
> **Project:** PipoPop is a US-focused YouTube Shorts and long-form channel with an animated sidekick (Pipo, a small character who never speaks; he reacts with gestures and sound). Narration is written in English for American viewers aged roughly 18-44 and spoken by a text-to-speech voice.
>
> **Your job:** make the English sound like a native American wrote it for the ear. Do not fact-check and do not change the idea, the structure or the length by more than 10%. Rewrite only what sounds translated, stiff, British, dated, or unnatural when read aloud.
>
> **Check, in this order:** (1) the first line, the hook, must stop a scroll in under 3 seconds; (2) conversational rhythm: short sentences, contractions, no filler; (3) idioms, slang and humor that an American would actually say; (4) US units and spelling; (5) anything a text-to-speech voice would stumble on (hard-to-pronounce words, long clauses); (6) tone fit for the genre named on each card.
>
> **Return:** the corrected line, a 3-word reason for each change, and a final verdict per file: "ships as is", "minor edits" or "rewrite". Mark with [?] anything you are unsure an American audience would get. Keep our hook formula: the first line always puts the viewer in the position of doubting something ("You think X. Watch this.").
>
> **Style rules we use:** no emojis, no hashtags in the narration, no "In this video", no clickbait lies, no profanity, sentences under 15 words when possible.

## 4. O que enviar
1. **Os 22 cartões de gênero** (`docs/sistema/roteiro/cartoes/*.md`, sem o INDICE): o revisor corrige só as linhas em inglês (ganchos-modelo, finais, falas); o resto está em português e é contexto. Enviar um PDF/Doc por cartão ou um arquivo único; cerca de 1.500 palavras em inglês no total (4.000 contando o português).
2. **Primeiros roteiros EN** `fila/2026-12-0*_*/roteiro.json`: no momento (07/12) os roteiros da fila ainda estão no formato em português (campos `lead`, `ancoras`, `aposta` etc.). Quando os EN existirem, extrair só a narração falada (campo do roteiro lido pelo TTS), 8 a 10 shorts de gêneros diferentes (3 M, 3 H, 3 C), cada um com o nome do gênero e a promessa em uma linha. Nunca enviar o JSON bruto com chaves internas.
3. **Um trecho de longo** (cold open + capítulo 1, cerca de 400 palavras) quando o primeiro roteiro de longo existir.

## 5. Formato de devolução
Doc ou Google Docs com **sugestões ligadas** (ou tabela: arquivo, linha original, linha corrigida, motivo, veredito). Entrega em 48 a 72 h. Depois, Lucas ou Diretor aplica as correções nos cartões, e o próprio conjunto vira lista de "frases proibidas e preferidas" para o prompt de roteiro (o ganho real do revisor é essa lista, que vale para todos os vídeos futuros).

## 6. Estimativa de custo (para o Lucas decidir; estimativa minha, não orçamento)
| Item | Palavras (EN) | Preço por palavra (US$ 0,03 a 0,06) | Por hora (US$ 40 a 60) |
|---|---|---|---|
| 22 cartões (só linhas EN) | ~1.500 | 45 a 90 | 2 a 3 h = 80 a 180 |
| 9 a 10 shorts EN (130 palavras cada) | ~1.300 | 40 a 80 | 2 a 3 h = 80 a 180 |
| 1 trecho de longo | ~400 | 12 a 24 | 1 h = 40 a 60 |
| **Total do piloto** | **~3.200** | **US$ 100 a 195** | **US$ 200 a 420** |

Recomendação: **piloto de US$ 150 a 250** (preço por palavra ou 3 a 4 h), com amostra paga de 100 palavras antes e 2 candidatos testados. Revisar todo short depois disso custaria cerca de US$ 350 a 600 por mês (3 por dia, 130 palavras, a US$ 0,03 a 0,05) e os longos a mais (3 por semana, ~1.500 palavras: US$ 540 a 900 por mês): **não recomendo**. Melhor: revisor no piloto, lista de frases do piloto no prompt, e amostra de 1 short e 1 longo por semana (cerca de US$ 60 a 100 por mês).

## 7. Decisão para o Lucas
- [ ] Aprovar piloto de até US$ ___ (sugestão: 250).
- [ ] Escolher plataforma (sugestão: Fiverr com 2 candidatos dos EUA, depois Upwork se der certo).
- [ ] Autorizar quem cria a conta e paga (nenhuma conta foi criada).
