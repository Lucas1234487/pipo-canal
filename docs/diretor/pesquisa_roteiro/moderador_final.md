# Moderador, veredito final (após as rodadas 2 e 3)

Base: 00 (com as 4 decisões novas do Lucas), as pesquisas 01 a 06, moderador_r1, r2_01..06 e r3_01..06. Decido por mérito e evidência, nunca por contagem. Força da evidência: **[oficial]** (página da plataforma), **[secundário]** (reportagem citando a plataforma), **[medido]**, **[blog]** e **[hipótese]** (a testar no canal).

## 1. Arquitetura final do roteirista

**Componentes**
- **Núcleo N0 (sempre carregado, ~400 tokens).** Cada regra tem um ID e aparece uma vez só. O cartão e a rubrica citam o ID e não repetem o texto; isso evita instruções concorrentes (Harada et al., arXiv:2509.21051 [medido]). Convergiram os 6 na r2. As regras:
  - G1 quadro 0 com rosto ou reação, entendível no mudo;
  - G2 fala dirigida a "você" com uma lacuna pequena e específica;
  - G3 gancho completo em ~2-2,5 s (parâmetro de blog);
  - G4 nunca abrir com número, ordem, infográfico ou saudação vazia;
  - E1 cada beat entra com "mas" ou "então";
  - E2 o miolo paga o que o gancho prometeu;
  - F1 uma ação só, nos últimos ~1,5 s, dentro do loop, em personagem;
  - F2 o final fecha a lacuna L e abre L', que o recomeço responde;
  - F3 o pedido sai da lista PERMITIDO (seção 2);
  - F4 pedido de rever só com detalhe real;
  - a ordem de precedência.
- **Espinhas, escolhidas por regra fixa do pilar.**
  - **E20 (M e C):** kishōtenketsu, no máximo 3 beats.
  - **E60 (H):** cold open, depois lacunas encadeadas (a próxima abre antes de a anterior fechar). As viradas começam a cada ~10-15 s, como parâmetro testável, não como regra. A E60 é a parte com a evidência mais fraca de todo o debate.
- **Cartões de contrato (≤250 tokens cada).** Cada cartão traz só o que muda:
  - promessa;
  - motores compatíveis;
  - 3 ganchos-modelo;
  - tipo de virada;
  - tipo de final;
  - pergunta de envio ("pra quem a pessoa manda?", de r3_01);
  - vetos.
  O contrato sai de uma chamada curta de classificação com lista fechada, no formato "contrato + motivo em 1 linha" e com o histórico recente contra a repetição. O Diretor confere.
- **Modificador:** no máximo 1, e só de ritmo (endorfina/visual, ver seção 3). Nunca dois tons.
- **Auditor/juiz.** Roda em contexto separado, sem as skills de geração, com candidatos anônimos e embaralhados. A rubrica é binária e só cita IDs (G1-G4, E1-E2, F1-F4), mais os vetos do cartão. Depois vem no máximo 1 revisão localizada (Huang et al. [medido]).
- **Orçamento:** ~1,5k tokens de skill por geração e ~3k no total com a rubrica.

**Precedência:** N0 > contrato primário > espinha > motor > modificador de ritmo.

**Fluxo em 3 fases**
1. **N=1 + auditor**, desde já. O roteiro novo entra imediatamente, por decisão do Lucas.
2. **Calibração por retroteste** (proposta do 05, adotada por 01, 02, 03, 04 e 05):
   - o juiz ordena às cegas 10 pares de vídeos já publicados (melhor x pior em visto x deslizado), comparando cada par dentro do mesmo pilar e da mesma rede, porque o horário confunde (02, 05);
   - aprova com **≥ 8 de 10 pares** (ou ≥ 15 de 20);
   - o "2 de 3 com o Lucas" (06) segue como checagem contínua.
3. **Híbrido (c):** 3 pares gancho+final, de motores diferentes. O filtro binário elimina os que violam o N0, e é esse filtro que serve de verificador parcial (r2_01). Entre os aprovados, o juiz calibrado escolhe; antes da calibração, o Diretor. Depois, 1 roteiro inteiro e 1 auditoria. Se o juiz falhar na calibração, o fluxo volta à fase 1 e a rubrica é corrigida, não se gera mais.

## 2. Pedido da Pipo por rede

**O que as fontes sustentam**
- **YouTube [oficial]:** "It's okay to ask viewers to like, comment, or subscribe". Proibidos são incentivo, spam repetitivo e enquete forçada repetida. https://support.google.com/youtube/answer/2801973 (lido por 01, 04, 05, 06). A página não cita o pedido de envio.
- **Instagram:**
  - a isca não entra nas recomendações [oficial, help.instagram.com/313829416281232];
  - "Open-ended questions and calls-to-action are a great way to engage" [secundário, @Creators jun/2024, via SocialMediaToday 718151];
  - pedir para comentar uma palavra, um número ou um emoji reduz o alcance [mesma fonte];
  - o 06 cita que o pedido explícito de compartilhar ou marcar "we won't recommend" [secundário].
- **Facebook [oficial]:**
  - pedido explícito de voto, compartilhamento, comentário, marcação ou curtida é rebaixado, inclusive no áudio do vídeo (nota de 30/01/2019);
  - ficam fora da regra os pedidos de "ajuda, conselho ou recomendação" (nota de 2017, trazida pelo 01).

**Camadas**

| Camada | YouTube | Instagram | Facebook |
|---|---|---|---|
| **Vídeo** (idêntico nas 3 redes, últimos ~1,5 s) | PERMITIDO: pergunta de rever com detalhe real ("Viu o grão no canto?"), palpite com resposta no próximo ciclo ("Adivinha antes de rodar de novo"), desafio ("Eu sei. E você?"), pedido de conselho em personagem ("Me ajuda: eu abro ou não?"), gesto sem fala. PROIBIDO: comenta, curte, compartilha, manda, marca, salva, vota, "1 ou 2", emoji para comentar. | idem | idem |
| **Legenda/descrição** | Pode pedir explicitamente: curtir ou comentar [oficial]; "manda pra quem..." [hipótese: a política não cita envio, mas também não proíbe]. Variar o texto para não virar spam. | Pergunta aberta, sem palavra nem emoji pedido. **Sem "manda pra"**: o pedido explícito perde recomendação [secundário]. | Neutra, sem pedido. |
| **Comentário fixado** | Pergunta aberta da Pipo, respondida na voz dela (analogia com o Duolingo, 04). [Hipótese: 06 não confirmou que dá para fixar em Shorts; conferir no Studio.] | Pergunta aberta; responder de verdade não é isca [secundário]. | Sem pedido. |
| **Recursos nativos** | Adesivo de quiz (é o mecanismo de REVER) ou de enquete, em lotes de teste, não em todo vídeo, porque a política pune enquete repetida [oficial: blog.youtube, 03; support 16215842, 06]. | "Add Yours" quando o tema comportar [oficial, 05]. Enquete em sticker [oficial via busca, 02]. | Nenhum. |

**Envio sem pedir.** Esta é a prioridade do Lucas, e os 6 convergiram aqui.
- **Destinatário implícito no conteúdo:** o roteiro nomeia um tipo de pessoa ("todo mundo tem um amigo que..."). Base: conselho do Mosseri [secundário] e moeda social de STEPPS [opinião do autor, com dados].
- **Vira critério de tema:** sem resposta para "pra quem a pessoa manda?", o tema perde nota no ranking dos 50 (r3_01).
- **Gesto da Pipo** (cochicha o segredo a outro milho, olha para a câmera) [hipótese]. **Nunca apontar para os botões da tela**: o Instagram avalia a intenção (01), e um gesto que imita "comenta" vira pedido (04).

**Hipóteses a testar** (nenhuma fonte trata delas):
- gesto contra pergunta;
- pergunta sem verbo no Facebook;
- texto na tela contra áudio.

## 3. Contratos candidatos para a competição de temas

**Entram como candidatos aos 50 temas:**
1. Ciência/curiosidade (Lucas).
2. História real não violenta (Lucas).
3. Mito/lenda (Lucas).
4. Filosófico/"e se" (Lucas).
5. **Cotidiano/identificação, com humor de personagem.** Este cartão funde três propostas: o "cotidiano" de 01, 02 e 05 e a "comédia de personagem" de 03 e 04. Razões:
   - é o único contrato construído para ENVIO, porque o destinatário implícito é nativo dele, e ENVIO é a prioridade do Lucas;
   - humor e personalidade superaram o conteúdo informativo em interação (estudo do Wharton [medido; Facebook, marcas, sem shorts]);
   - virou um cartão só porque as duas versões têm a mesma promessa e o mesmo mecanismo, e dois cartões quase iguais deixam o router sem o que decidir (06).

**Não entram como contrato:**
- **Endorfina/satisfying (06):** vira **modificador de ritmo**. Não tem narração, então não tem roteiro (03, ficha 2.7). O valor de rever que o 06 aponta entra como modificador sobre ciência ou cotidiano.
- **Duelo A x B (03):** vira **formato de final ou motor** dentro dos cartões (ex.: Grécia x Nórdica no mito). A base é um único exemplo do vidIQ, e a forma beira o "pede voto" (05).
- **Julgamento/veredito (06):** já é o tipo de final de história real e de filosófico (05, sobreposição).
- **Momento (01):** M é pilar, não gênero (02). Os temas do dia competem dentro dos 5 contratos. Os vetos do 01 (fato sem fonte, tragédia) viram regra do pilar M no N0.
- **Terror:** desligado (Lucas).

## 4. O que medir e como

- **Gancho:** visto x deslizado contra a linha de base do canal (60-68% bom, 28-45% ruim). Muda-se um nó por vez.
- **Rever:** razão entre visualizações e visualizações engajadas no YouTube. Desde 31/03/2025 o replay conta como view, mas a view engajada exclui loops [oficial/secundário, 04]. A razão serve de indicador de replay [inferência do moderador].
- **Envio:** compartilhamentos/envios por alcance no Instagram e no YouTube.
- **Comentário:** secundário, porque a mediana é de ~0,5 por mil views (03), o que é ruído.
- **Lotes:**
  - um mecanismo por lote, com ≥10 vídeos por variante, lidos por semana e nunca por vídeo (03, 06);
  - com 21 vídeos por semana, dá 2 variantes por semana.
- **Prazo:**
  - semana 1: N=1 como linha de base e retroteste do juiz;
  - semanas 2 a 4: comparar gesto x pergunta de rever x quiz (quiz só no YouTube);
  - fim da semana 4: decidir o mecanismo padrão e se o híbrido liga;
  - quando o top 22 se esgotar, reranquear os temas pelo desempenho por contrato.

## 5. Pontos sem consenso e decisão por mérito

1. **Limiar de calibração** (7/10 do 02, "acima do acaso" do 06, 8/10 do 01 e do 05): decido **8/10**. Por binomial, acertar ≥7 de 10 por acaso tem ~17% de chance; ≥8 de 10, ~5,5%. 7/10 não separa o juiz da sorte.
2. **"Time A ou time B?" no vídeo** (05: proibir; 01 e 06: permitir): fica **permitido** sem mecanismo de voto (sem "1 ou 2", sem emoji, sem reação), mas não é o padrão. A Meta pune o pedido explícito e o Instagram pune o pedido de palavra ou emoji; uma pergunta aberta não é nenhum dos dois. O risco residual existe, e o padrão já é ENVIO+REVER.
3. **"Manda pra quem" na legenda do Instagram** (05: sim; 03 e 06: não): **não**. O Instagram declara que não recomenda pedido explícito [secundário], e o alcance para quem não segue é justamente onde o envio importa. No YouTube, o "manda pra quem" fica liberado fora do vídeo, como hipótese.
4. **Pedido de conselho como saída de comentário** (01, sozinho): **aceito**. É a única posição com texto oficial da Meta excluindo o caso. Aplicar a regra a uma personagem fictícia é inferência, então é monitorado.
5. **Gesto (vários) e quiz (06, 03):** viram testes de lote, não regra. Nenhuma fonte trata de gesto. Do quiz há fonte oficial de que o recurso existe, mas não de efeito.
6. **Momento como contrato (01 contra 02):** rejeitado, pelo argumento pilar ≠ gênero. O ponto válido do 01, os vetos, foi preservado no N0.

## 6. Perguntas finais para o Lucas

1. **Aceita texto fora do vídeo diferente por rede?** Seria: no YouTube, pedido explícito na descrição e no comentário fixado; no Instagram, pergunta aberta; no Facebook, texto neutro. O Diretor confere se a cadeia Metricool → Buffer publica isso por rede.
2. **O pedido dentro do loop pode ser não verbal ou em forma de pergunta?** Isto é: gesto, pergunta de rever ou pedido de conselho, em vez de um verbo de pedir. É o que a evidência permite nas 3 redes.
3. **O canal está marcado como "feito para crianças" no YouTube?** Nenhuma rodada teve essa resposta. Se estiver, comentários e talvez os adesivos somem. E você libera 20 vídeos publicados com a retenção do Studio para o retroteste do juiz?

## Respostas do Lucas (06/12, depois do veredito)
1. Texto fora do vídeo diferente por rede: SIM.
2. Pedido dentro do loop como gesto ou pergunta, sem verbo de pedido: SIM.
3. "Feito para crianças": NÃO (conferido no Studio em 06/12: canal em "revisar a cada vídeo"; vídeos com comentários ativos). Liberou usar o Chrome para calibrar o juiz com a retenção do Studio, das outras redes e de OUTROS canais.
4. Contratos = GÊNEROS DE CONTEÚDO globais (Ação, Romance, História, Geek...), não temas: 3 proponentes trazem 50 gêneros cada, ranqueados (generos_00_rubrica.md); os 22 melhores viram contrato. Os arquivos temas_*.md ficam como banco de pautas, fora da competição.
