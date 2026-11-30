# Escada de melhoria (Lucas, 30/11: "cada vídeo tem que ser melhor que o outro")

Regra: NENHUM vídeo sai igual ao anterior. Antes do roteiro, leia as 3 últimas linhas desta tabela. Cada vídeo:
1. ataca o ponto mais fraco do anterior do mesmo pilar (e o ponto fraco mais repetido da escada) com UMA mudança concreta e visível (motor, cenário, roteiro, som, ritmo), escrita em meta.json: "melhoria_aplicada" e "vs_anterior" (pasta do anterior);
2. depois do QA, o Gemini assiste o novo e o anterior do mesmo pilar e responde: qual é melhor, em quê, e qual o ponto mais fraco do novo (custo zero no limite do Claude);
3. o Diretor acrescenta 1 linha aqui. Se o Gemini disser que o novo NÃO é melhor, a próxima mudança é maior (troca de cenário, de estilo de animação, de estrutura) e o handover avisa.
Na semanal: os números (views, retenção, compartilhamentos) julgam a escada; o que subiu vira padrão (spec/motor), o que não subiu sai.
O guardrails trava vídeo sem "melhoria_aplicada" no meta.json.

| data | pasta | pilar | melhoria aplicada | Gemini: melhor que o anterior? | ponto mais fraco (alvo do próximo) |
|---|---|---|---|---|---|
| 30/11 | (base) | todos | regras do 08_HISTORIAS_E_VISUAL | - | personagens flutuando, fundo sem relação com a fala, objeto como bloco com nome escrito (panetone), cena final sorvete x açaí sem sentido |
