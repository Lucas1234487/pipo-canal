---
name: avaliar
description: Registrar a opinião ou nota do Lucas sobre um vídeo ("achei o H fraco", "o gráfico do M ficou ótimo", "nota 7") e transformar em regra para os próximos. A palavra dele vale mais que qualquer QA.
---
# Avaliar

1. `python3 orion/plugin/scripts/orion.py avaliar <pasta> "<o que ele disse, nas palavras dele>"`.
2. Separe: o que é do roteiro (caderno O1), cenário (O2), som (O3), montagem (O4), QA (QA_claude), pauta (Diretor).
   Escreva 1 linha datada no fim de cada caderno afetado.
3. Elogio é inspiração, não padrão. Crítica que já tinha acontecido: `licoes.py reincidiu` ou caderno com "reincidiu".
4. Se mudar algo do sistema, siga a skill `orion-pipo:pedido` (parte "Regra nova").
5. Commit dos arquivos tocados e push. Ao Lucas: 1 linha com o que muda no próximo vídeo.
