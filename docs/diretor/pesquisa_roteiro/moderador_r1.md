# Moderador, rodada 1

Li 00, as pesquisas 01 a 06 e as posições r1_01 a r1_06. Fiz 2 buscas para checar um fato decisivo, a política de engagement bait da Meta (resultado na D3). Rótulos de força: **[medido]**, **[oficial]**, **[blog]** (fornecedor ou criador, sem dado primário) e **[opinião]**.

## 1. Consensos

**P1. Arquitetura**
- **FUNÇÃO não vira skill de escrita.** O valor está na costura: o final paga a lacuna aberta pelo gancho. Os 6 concordam, e o 02 retirou a proposta de 4 skills. Melhor evidência: 01 (argumento estrutural) e 06 (Harada et al., arXiv:2509.21051 [medido]: o desempenho cai conforme cresce o número de instruções simultâneas).
- **Grafo:** núcleo fixo (gancho, loop, voz) → espinha por duração → 1 contrato primário + no máximo 1 modificador de ritmo, nunca 2 tons → final parametrizado pelo contrato → auditor/juiz. A precedência fica escrita no núcleo. Proposta do 01, com a regra de exclusividade do 06.
- **Pilar → espinha por regra fixa** (M e C → 20 s; H → 60 s). Não há o que classificar.
- **Tema → contrato:** sai de uma lista fechada, em saída estruturada "contrato + motivo em 1 linha" (05), com o histórico recente contra a repetição (06). O Diretor confere, e o dono também nas primeiras semanas (06). As posições de 01, 03, 04, 05 e 06 cabem todas nessa fórmula: a "classificação estruturada" do 04 é o mesmo router do 06, só que sem os ângulos na mesma chamada.
- **Terror e analog horror:** módulo desligado até existir estética e voz próprias (03, aceito pelos 6). Evidência: o fracasso da creepypasta neon do próprio canal e o contrato do gênero (01, achado 13).
- **O motor de lacuna fica dentro do cartão de contrato**, como lista de motores compatíveis (04). Os ângulos diferentes saem de motores diferentes (01). As duas propostas não se excluem.

**P2. Gancho**
- **Regra fixa:** quadro 0 com rosto ou reação; fala para "você" com uma lacuna pequena e específica; entendível no mudo; gancho completo em ~2-2,5 s; nunca abrir com número, ordem, infográfico ou saudação vazia. Base: o dado do próprio canal (60-68% contra 28-45%), mais Loewenstein (01) [teoria revisada]. Os 2-2,5 s vêm de [blog] e ficam como parâmetro.
- **Opção:** o motor e a frase vêm do banco do contrato.
- **Não criar mais regras de forma.** O estudo overseeros (03) [análise limitada, só vencedores] indica que a forma pesa menos que o conteúdo da lacuna.
- **Régua do gancho:** a média do próprio canal em "visto x deslizado", mudando um nó por vez (01, achado 14 [oficial]: o YouTube não publica uma faixa considerada boa).

**P3. Desenvolvimento**
- **20 s:** kishōtenketsu, no máximo 3 beats ligados por "mas/então" (01). É [opinião estrutural], aceita por todos.
- **Regra estrutural para 60 s:** abrir a lacuna seguinte antes de fechar a anterior (04, 05). Cold open no H.
- **Intervalo de 10-15 s entre viradas no H:** vale como parâmetro inicial testável, não como regra (06, 02). Nenhuma cadência proposta (4-6, 5-7 ou 10-15 s) é medida.
- **Micro-recompensa visual:** fica com a direção, não com o roteiro (01).
- **"Entrega do prometido" entra no auditor** (02). Se o vídeo segura até 5 s e cai até 15 s, o miolo não pagou o gancho.
- **A espinha de 60 s tem a evidência mais fraca** de toda a pesquisa (03, 05). Ela deve ser tratada como hipótese.

**P4. Final**
- **Uma ação só**, no mesmo quadro do loop, em personagem, ligada ao conteúdo e coerente com o recomeço. A resposta aparece no gancho (01, 04).
- **Tipo de final por contrato:** ciência = palpite ou "eu sei, e você?"; mito = "qual versão você conhecia?"; história real = veredito; filosófico = binária.
- **Pedido de rever** ("viu o que mudou?") só vale com detalhe escondido real (02). Sem isso, é isca vazia.

**P5. Fluxo**
- **Juiz separado:** contexto limpo, sem as skills de geração, rubrica binária, candidatos embaralhados e anônimos (06 [medido]: os vieses de posição e de auto-preferência em Zheng et al.).
- **No máximo 1 revisão**, localizada nos itens que falharam (Huang et al. [medido]).
- **Calibrar o juiz** contra o critério humano antes de confiar nele.
- **Medir por semana ou por lote**, não por vídeo: ~0,5 comentário por mil views (03 [análise observacional]) faz da taxa por vídeo ruído. Métricas: visto x deslizado, envios, replays.
- **Um limite só de tokens:** ~1,5k para o corpo das skills e ~3k no total com a rubrica (04).

## 2. Disputas abertas

**D1. Quantos roteiros gerar (material, porque define o custo diário)**
- **N=3 completos** (01, 03, 05): pedir ângulos diferentes rende mais diversidade que pedir 3 roteiros (06, arXiv:2501.19361 [medido], Verbalized Sampling [só resumo]). Para 20 s o custo é baixo.
- **N=1 + auditor até a calibração** (04, 06): o ganho de amostrar só aparece com um verificador confiável (Large Language Monkeys [medido]), e roteiro não tem um. Os 80% do MT-Bench vêm de chat, não de roteiro.
- **Híbrido** (02, 03 para 60 s): N=3 só de gancho + final, que são os 2 focos e são textos curtos; depois, 1 roteiro inteiro.
- **Peso:** a minoria N=1 tem o argumento mais bem fundamentado contra o N=3 cego. O híbrido responde à objeção de custo, mas não à do verificador.
- **Falta decidir:** o método de calibração. A proposta do 05 é rodar o juiz às cegas em 10-20 vídeos já publicados, com retenção conhecida. Ela é mais barata e usa a métrica real. A do 06 é a regra "2 de 3 com o dono".

**D2. Onde moram gancho e final**
- **Texto fixo do núcleo + item da rubrica** (02): a rubrica reprova, mas não cria. Gancho e final são os 2 focos e não podem depender do router acertar.
- **Banco de opções no cartão + critério do juiz** (06, 03): manter as regras uma vez só evita instruções concorrentes.
- **Peso:** os dois argumentos procedem. A proposta compatível é: regras fixas no núcleo, opções no cartão, checagem no juiz. Falta confirmar que isso cabe em ~1,5k tokens sem duplicar regra.

**D3. Formulação do pedido final (material)**
- **"Manda pra quem..."** (04): moeda social (STEPPS [opinião do autor com dados]) e sends como sinal de alcance no Instagram (Mosseri [secundário]).
- **Contra** (01, 02, 05): a Meta lista compartilhamento, comentário, marcação, voto e curtida como isca [oficial].
- **Fato checado pelo moderador:** a nota do post oficial da Meta, datada de 30/01/2019, diz que a Meta passou a rebaixar **vídeos com engagement bait no áudio** ([about.fb.com, "Fighting Engagement Bait on Facebook"](https://about.fb.com/news/2017/12/news-feed-fyi-fighting-engagement-bait-on-facebook/); confirmado também por [Digital Information World](https://www.digitalinformationworld.com/2019/02/facebook-engagement-bait-policy-updates.html)). Isso derruba a saída "legenda sem pedido, pedido só no áudio" (r1_01).
- **O que segue sem fonte:** não há regra específica do Instagram, e não se sabe se uma pergunta sem verbo de pedido ("Time pipoca ou time milho?") é classificada como isca. O pedido de **rever** não está na lista da Meta.
- **Falta decidir:** a lista permitida e a proibida para um vídeo idêntico nas 3 redes.

## 3. Descartados

- **Meta "visto x deslizado ≥ 70%" (Galloway):** fonte de segunda mão, os números conflitam (60% contra 70-90%). O autor (05) retirou.
- **"Micro-recompensa a cada 4-6 s" e "corte a cada 2-4 s" como regra de roteiro:** [blog] de fornecedor sem fonte, e nenhum participante defendeu.
- **"Errei em algo. Achou onde?"** (04, nº 3): corrói a credibilidade de um canal de curiosidade. Ninguém rebateu.
- **"Estoura esse coração"** (02, nº 10) e **"marca alguém"** (01, nó F): pedido de curtida e pedido de marcação, os dois na lista oficial da Meta.
- **"Payoff primeiro" nos vídeos de 20 s:** a fonte é um único criador em [blog] e conflita com o ten e com o loop. No H, só vale como cold open.
- **A/B de 3 finais medido em comentários por mil views, por vídeo:** é ruído com ~1 mil views (03).
- **Pré-produção 100% determinística:** o próprio 01 retirou. Uma regra fixa não classifica um tema novo.
- **"4-5 palavras em 1,5 s":** sem medida (o 04 admite). Não é disputa de debate: basta cronometrar a voz sintética atual.

## 4. Perguntas da rodada 2

1. **(D1)** Escolha entre: (a) N=1 + auditor, (b) N=3 completos, (c) N=3 só de gancho + final e depois 1 roteiro. Diga o custo diário estimado e qual calibração vem antes de ligar N>1 (o retroteste do 05 ou o "2 de 3" do 06), com o critério de aprovação.
2. **(D3)** Considerando o rebaixamento de áudio pela Meta (2019), escreva a lista PERMITIDO / PROIBIDO de formulações do pedido para um vídeo idêntico nas 3 redes. Diga onde entra a pergunta sem verbo de pedido e onde entra o pedido de rever.
3. **(D2)** Mostre o texto concreto do núcleo (regras fixas de gancho e final) e de 1 cartão de contrato (ciência), cabendo em ~1,5k tokens somados, sem regra duplicada entre núcleo, cartão e rubrica.

## 5. Para o Lucas

1. **O canal está marcado como "feito para crianças" no YouTube?** Se estiver, os comentários ficam desligados e o criador não pode mudar isso (06 conferiu na ajuda do YouTube).
   - Recomendação: confirmar antes de fixar os finais de comentário.
2. **Entre comentário, envio e rever, qual vence quando o final só comporta uma ação?**
   - Recomendação (03, 06): medir envios e replays como principais, porque são mensuráveis com ~1 mil views. Comentário fica como secundário.
3. **O Facebook pesa a ponto de vetar pedidos de compartilhar, comentar ou marcar no próprio áudio do vídeo?**
   - Recomendação: sim, vetar. A Meta rebaixa vídeo com isca no áudio desde 2019. Pergunta ligada ao conteúdo e pedido de rever ficam liberados.
4. **Terror fica desligado até existir estética e voz próprias? E, quando entrar, a Pipo pode sair do tom (assustada, sem sorriso)?**
   - Recomendação unânime: desligado por enquanto.
5. **Contratos iniciais e gabarito.**
   - Recomendação: começar com ciência, história real e mito, mais filosófico (03), com terror desligado.
   - Pedido: indicar 10-20 vídeos já publicados como gabarito para calibrar o juiz (05) e topar trocar 1 nó por semana (06).
