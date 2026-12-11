# 07. Ciência de retenção, curiosidade e viralização (11/12/2026)

Origem: estudos citados nos 14 reels que o Lucas mandou para a DM da Pipo (madrugada de 11/12), e estudos parecidos ou que
contradizem esses. Cada linha diz o que o estudo MOSTRA, o que NÃO mostra e o que isso muda (ou não) no PipoPop.

## 1. Incerteza e dopamina (citado pelo @heliocosta.jr, "Story Loop")
- **Fiorillo, Tobler e Schultz (2003), Science 299:1898-1902.** "Discrete coding of reward probability and uncertainty by
  dopamine neurons." Macacos, estímulos que anunciam recompensa com probabilidades diferentes. Dois sinais: um que cresce
  com a probabilidade e outro, sustentado, que é MÁXIMO quando a chance é 50% (incerteza máxima) e sobe até a hora da
  recompensa. https://pubmed.ncbi.nlm.nih.gov/12649484/
  - Debate: Niv et al. (2005) dizem que a rampa pode ser artefato de média; Fiorillo et al. (2005) defendem. Use como
    analogia forte, não como "prova" de que o vídeo vicia.
  - **No PipoPop**: a pergunta do vídeo precisa ter dois lados plausíveis (50/50), não uma resposta óbvia. Uma pergunta em
    que o público já sabe a resposta não prende.

## 2. Curiosidade como lacuna (base do "grande pergunta")
- **Loewenstein (1994), Psychological Bulletin 116(1):75-98.** Curiosidade é uma privação: aparece quando a pessoa percebe
  um buraco entre o que sabe e o que quer saber. A lacuna precisa ser PEQUENA e visível (sabe um pouco, falta uma peça).
- **Kang et al. (2009), Psychological Science 20(8), "The wick in the candle of learning".** Curiosidade alta ativa o
  caudado (circuito de recompensa) e melhora a memória da resposta dias depois.
- **Gruber, Gelman e Ranganath (2014), Neuron 84(2):486-496.** Em estado curioso, a pessoa lembra melhor até o que é
  irrelevante e aparece junto. Antecipação no núcleo accumbens e mesencéfalo. Depois: modelo PACE (Gruber e Ranganath).
  - **No PipoPop**: mostrar o suficiente para a pergunta nascer sozinha (1ª frase + quadro 0) e só pagar no fim. Bônus: o
    que a Pipo faz DURANTE a curiosidade (gesto, acessório, estouro) é mais lembrado, então é ali que a marca entra.

## 3. O cérebro prevê a audiência melhor do que a opinião (ligado ao "Virality Predictor" do @pedrobarros.ia)
- **Tong, Acikalin, Genevsky, Shiv e Knutson (2020), PNAS 117(12):6936-6941.** fMRI em 36 pessoas assistindo vídeos do
  YouTube. Mais atividade no núcleo accumbens (recompensa) e MENOS na ínsula anterior (aversão) no INÍCIO do vídeo previu
  views por dia e duração média no YouTube. A opinião declarada das pessoas NÃO previu.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7104008
  - **No PipoPop**: confirma a regra da abertura A2 (quadro 0 decide). Também diz que perguntar "você gostou?" a um painel
    (inclusive ao Gemini fingindo de público) é fraco. O que vale é a retenção real do Studio (kit/dados.py).
  - O Virality Predictor da Higgsfield é um modelo treinado nisso. Está em beta e é pago, não publicou artigo e a própria
    empresa diz que não substitui teste A/B. **Não vamos contratar.**

## 4. Emoção que viraliza
- **Berger e Milkman (2012), Journal of Marketing Research 49:192-205.** Todos os artigos do NYT de 3 meses: o que desperta
  emoção de ALTA ativação (espanto/admiração, raiva, ansiedade) é mais compartilhado; emoção de baixa ativação (tristeza)
  menos. Experimentos confirmam que o que move é a ativação.
  - **No PipoPop**: o arco "tenso, depois explode" do H (G2, Aprofundamento) está certo. Fechar triste e parado é ruim
    para o envio; fechar com espanto ou susto leve é bom.

## 5. Spoiler não estraga (contraponto ao "esconda tudo")
- **Leavitt e Christenfeld (2011), Psychological Science, "Story spoilers don't spoil stories".** Em 3 gêneros, contar o
  final ANTES aumentou o prazer. Hipótese deles: a pessoa entende o propósito e processa melhor os detalhes.
  - **No PipoPop**: apoia o "resultado chocante antes da explicação" (G2). A tensão pode vir do COMO, não só do O QUÊ.
    Ou seja, a "finta" do Story Loop não exige esconder o resultado.

## 6. Movimento, luz e som (citados pelo @pedrobarros.ia)
- **Thomas e Johnston (1981), "The Illusion of Life: Disney Animation".** Os 12 princípios: comprimir e esticar,
  antecipação, encenação, aceleração e desaceleração, continuação e sobreposição, arcos, ação secundária, timing,
  exagero, desenho sólido, apelo. O vídeo resume em 3: acelera e desacelera, recua antes de pular, as partes continuam
  depois que o corpo para.
- Frase atribuída a George Lucas: o som é metade da experiência. É citação de entrevista, não estudo. Usar como lema, não
  como dado.
- Luz: o olho vai para a área de maior contraste ou brilho. É princípio clássico de composição e de "saliência visual"
  (modelos de saliência de Itti e Koch, 1998), e não vem do vídeo.
  - **No PipoPop**: kit2d/estilo.py já tem ease_out_back e ease_in_back (antecipação e overshoot). Falta conferir
    continuação, vinheta ou ponto de luz no foco e câmera sempre andando (ver docs/sistema/specs/QA_claude.md, auditoria das 4 decisões).

## O que NÃO entra
- "Mesma psicologia dos cassinos" como promessa de vício: é exagero de marketing. Fiorillo mede neurônio de macaco em
  tarefa de recompensa, não "vício em vídeo".
- Nota de viralidade de 0 a 100 antes de postar: nenhum estudo público valida ferramenta comercial desse tipo.

## 7. Segurança de skills (lote 2, 11/12)
- **Snyk, "ToxicSkills" (fev/2026):** 3.984 skills de agentes (ClawHub e skills.sh): 13,4% com problema crítico de segurança, 36,8% com pelo menos uma falha, 76 cargas maliciosas confirmadas (roubo de credencial, backdoor, envio de dados). Basta um SKILL.md e uma conta nova do GitHub para publicar. https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/
  - **No PipoPop**: justifica a quarentena (kit/quarentena.sh): nunca instalar skill de fora sem ler; copiar a ideia, reescrita.

## 8. "Estourou" é relativo à conta
- Views divididas pela mediana recente da própria conta: acima de 3x é sinal; abaixo de 1,5x é o normal da conta (método do ig-viral, Jakeschincariol/instagram-agent-skill). Coerente com Tong et al. 2020: o que importa é o comportamento real do público, não o tamanho do número.

