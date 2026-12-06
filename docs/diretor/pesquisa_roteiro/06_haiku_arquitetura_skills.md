# Arquitetura de skills para o roteirista PipoPop

Pesquisa feita com leitura direta das fontes (arXiv e docs da Anthropic). Os trabalhos citados não foram testados no PipoPop. Onde algo é inferência minha, está marcado.

## 1. O que a literatura diz

**Skills e divulgação progressiva.** A Anthropic define skills como pastas com um `SKILL.md`. Só `name` e `description` ficam sempre no contexto. O corpo entra quando a skill é julgada relevante, e arquivos extras só quando referenciados. Os números documentados: ~100 tokens por skill em metadados, corpo "abaixo de 5k tokens", `name` até 64 caracteres, `description` até 1.024. A `description` precisa dizer o que a skill faz e quando usá-la. ([docs da Anthropic](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview); [blog de engenharia](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills))

**Instruções demais diluem.** Dois achados convergem. Harada et al. medem em dez LLMs queda consistente de desempenho conforme cresce o número de instruções seguidas ao mesmo tempo, com benchmarks de até 10 instruções. ([arXiv:2509.21051](https://arxiv.org/abs/2509.21051)). Liu et al. mostram que a informação no meio de um contexto longo é aproveitada pior que no início ou no fim. ([arXiv:2307.03172](https://arxiv.org/abs/2307.03172)). Consequência prática: um prompt de geração com base + natureza + gancho + final + interação + regras de cena é uma lista longa de instruções. Cada skill deve ser curta e ter uma função clara.

**Skills que se contradizem.** Não achei fonte que meça isso diretamente. Inferência minha: skill "mito" (tom solene) e skill "endorfina rápida" (ritmo acelerado) disputam o mesmo espaço e produzem roteiro médio. A própria Anthropic recomenda separar caminhos mutuamente exclusivos para reduzir uso de tokens, o que sugere tratar naturezas como escolha exclusiva e não como soma. ([blog](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills))

**Workflows.** A Anthropic lista prompt chaining, routing, parallelization (voting), orchestrator-workers e evaluator-optimizer, e recomenda o caso mais simples que funcione. Workflows servem para tarefas com subtarefas previsíveis. ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents))

**Gerar muitos e selecionar.** O paper Large Language Monkeys mostra que a cobertura cresce com o número de amostras, em quatro ordens de grandeza. Mas o ganho real só aparece com verificador confiável, como testes de código. Sem ele, votação e modelos de recompensa estagnam após algumas centenas de amostras. ([arXiv:2407.21787](https://arxiv.org/abs/2407.21787)). Para roteiro não há verificador, então o juiz é o gargalo.

**Juiz.** Zheng et al. (MT-Bench) reportam que GPT-4 como juiz concorda com humanos em mais de 80% dos casos. Eles documentam viés de posição, de verbosidade e de auto-preferência. ([arXiv:2306.05685](https://arxiv.org/abs/2306.05685)). Implicação: juiz com ordem de candidatos embaralhada, critérios explícitos e preferência por roteiro mais longo controlada.

**Revisão sem feedback externo.** Huang et al. concluem que LLMs têm dificuldade em corrigir o próprio raciocínio sem feedback externo confiável, e às vezes pioram após revisar. ([arXiv:2310.01798](https://arxiv.org/abs/2310.01798)). Self-Refine mostra ganhos de ~20% em 7 tarefas, mas são tarefas com critério objetivo ou quase objetivo. ([arXiv:2303.17651](https://arxiv.org/abs/2303.17651)). Constitutional AI usa crítica e revisão guiada por princípios explícitos, o que é o formato mais próximo de uma rubrica. ([arXiv:2212.08073](https://arxiv.org/abs/2212.08073))

**Geração de histórias com planejamento.** Plan-and-Write mostra que planejar a linha narrativa antes de escrever torna a história mais coerente e fiel ao tema. ([arXiv:1811.05701](https://arxiv.org/abs/1811.05701)). Re3 faz planejamento estruturado, geração em trechos com recontextualização e reranqueamento por coerência. Os ganhos humanos são de 14% em coerência e 20% em relevância. ([arXiv:2210.06774](https://arxiv.org/abs/2210.06774)). DOC usa outline detalhado e controller, e supera Re3 em coerência (+22,5%) e interesse (+20,7%). ([arXiv:2212.10077](https://arxiv.org/abs/2212.10077)). Dramatron (DeepMind/Mirowski et al.) usa encadeamento de prompts hierárquico, com story beats, personagens e descrições. Foi avaliado por 15 profissionais. ([arXiv:2209.14958](https://arxiv.org/abs/2209.14958)). Não confirmei as camadas "logline/cenas" que eu esperava, só "story beats".

**Diversidade.** Há evidência de homogeneização entre modelos em escrita criativa. ([arXiv:2501.19361](https://arxiv.org/abs/2501.19361)). Verbalized Sampling pede várias respostas com probabilidades e aumenta diversidade 1,6 a 2,1 vezes em escrita criativa. Li esse resultado só no resumo de busca, não no paper. ([arXiv:2510.01171](https://arxiv.org/abs/2510.01171)). Para N candidatos, isso importa: pedir "3 ângulos diferentes" funciona melhor que pedir "3 roteiros".

**Gerador ou revisor.** Gerador: melhor com contexto enxuto e focado, de uma natureza, sem julgar. Revisor/juiz: melhor com rubrica curta, critérios binários e comparação entre candidatos. Revisão aberta "melhore até ficar bom" tende a não convergir.

## 2. Arquitetura proposta

Prioridades do dono: (1) interação no final, (2) gancho nos primeiros segundos. Por isso, as duas ideias não entram com o mesmo peso.

**Recomendação franca:**

- **Ideia 1 (FUNÇÃO, uma skill por parte) não como camada de geração.** Gancho, desenvolvimento e final são uma sequência e se afetam. Uma skill "final" que não sabe o gancho produz repetição. Eu transformaria gancho e final em **critérios do juiz** (rubrica), não em skills de escrita. Isso aproveita o ponto da literatura de que revisão funciona melhor com critério explícito.
- **Ideia 2 (NATUREZA) como escolha exclusiva, não soma.** Uma skill de natureza por roteiro. "Mito + endorfina" só se o segundo eixo for de ritmo (pacing) e o primeiro de estrutura, não dois tons. Os tipos devem ser poucos (3 a 5) e diferentes entre si, senão o router não tem o que decidir.
- **Um loop base fixo.** O loop atual já é bom, então entra como skill base sempre carregada, sem mudança.

**Fluxo:**

1. **Pré-produção (router).** Entrada: tema e histórico recente de naturezas usadas. Saída: 1 natureza primária, opcionalmente 1 modificador de ritmo, e 3 ângulos distintos. Uma chamada curta, sem carregar as skills de geração. Os ângulos vêm com instrução explícita de serem diferentes em enredo e cenário, não só em vocabulário.
2. **Geração (N = 3 ou 4).** Cada candidato é gerado com: loop base + skill da natureza + especificação do gancho (2 s) e do final (pedido de interação). Gerar em paralelo, cada um com contexto limpo.
3. **Seleção (juiz separado).** Contexto novo, sem as skills de geração, só a rubrica e os candidatos, embaralhados e anônimos. Rubrica binária ou em escala curta: gancho cumpre o prompt dos 2 s? o final pede interação de forma específica e respondível? há uma virada? a duração cabe? Escolher o melhor e registrar as notas. Juiz diferente do gerador reduz a auto-preferência.
4. **Revisão (no máximo uma passada).** Só para o vencedor, e só nos itens da rubrica que falharam, com instrução de mudança mínima e localizada. Não pedir "melhore". Depois, o check final do loop. Se a revisão não corrigir o item, manter o original e sinalizar, em vez de iterar.

**Orçamento de contexto (estimativa minha, não medida):**

- Metadados das skills: ~100 tokens cada, sempre presentes. Com 3 a 5 naturezas e a base, o custo é desprezível.
- Corpo carregado por geração: base + 1 natureza + especificação de gancho/final, idealmente abaixo de ~3k tokens. Isso fica bem abaixo do teto de 5k da própria skill.
- Juiz: rubrica curta (uma página) mais os candidatos. Não carregar as skills de natureza.
- Nunca carregar mais de uma natureza por geração, para não reproduzir o problema de instruções concorrentes.

## 3. O que testar antes de adotar

- Baseline: o loop atual, 20 roteiros, avaliados pela mesma rubrica às cegas.
- Comparar: (a) só base, (b) base + natureza, (c) base + natureza + N=3 com juiz.
- Medir: taxa de gancho que cumpre o prompt dos 2 s, taxa de final com interação específica, e se o dono escolhe o vencedor do juiz em pelo menos 2 de 3 casos. Se o juiz não concordar com o dono, a rubrica está errada, não o gerador.
- Só então decidir se FUNÇÃO vira skill. Minha aposta é que não vire.

## Limites desta pesquisa

Nenhuma fonte trata de roteiro de shorts. Os papers são de história longa ou de tarefas gerais. Não pesquisei ferramentas comerciais de roteiro com IA e não confirmei como estruturam gênero. Não confirmei resultados de Verbalized Sampling nem do paper de 2606.10302, que só vi em resumo.
