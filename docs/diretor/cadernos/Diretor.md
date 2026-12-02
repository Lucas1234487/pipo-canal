# Caderno do papel Diretor
Lições datadas, 1 a 3 linhas cada. Leia antes de começar; acrescente 1 no fim.
- 24/11 noite: o Lucas avalia bem quando vê tudo numa página com Gostei/Talvez/Não gostei e copia a resposta. Repetir sempre que o motor ganhar coisa nova (página "PipoPop: o que fica").
- 24/11: pedido de paródia de pessoa real/futebol ("Neymaro") recusado com alternativa; explicar o porquê em uma linha.
- 26/11: 10 agentes em paralelo estouraram o limite de 5 h da conta (3 paradas no dia). Um vídeo por vez, organizadores mecânicos no modelo leve, e checar o horário do reset antes de abrir uma leva grande.
- 28/11 (ep015 H): 215 palavras na voz Antonio deram 81 s (2,7 palavras/s), não 65. Para H de 45-65 s, roteiro com até ~170 palavras e rate +10%; conte antes de mandar ao produtor.
- 29/11 (ep019 H parte 3, reincidiu "parte 2/3 derruba"): Gemini 6,6 e 6,0 < 7 bloqueou o H. Falar "Parte três" no 4º segundo e repetir gag (café, agulha) derruba quem chega novo; série em Shorts: cada parte tem que se sustentar sozinha, "parte N" só pequeno na tela, nunca na fala do início.
- 30/11: produtor Sonnet gasta ~300k tokens reescrevendo gen_cenas.py do zero; o Gemini pro está sem cota (use --modelo gemini-3.6-flash ou 2.5-flash) e erra leitura de legenda; o QA-Claude derrubou 3 falsos positivos dele e achou o som ruim do M que o Gemini não viu.
- 01/12: o produtor reencoda o upload.mp4 sozinho e esquece o 720x1280/3,8 MB (correção C saiu 1080p 80 MB): todo brief de produtor/correção exige "ffprobe + guardrails de dentro de fila/" no fim. Roteirista Opus custou só ~85k por vídeo e entregou H forte; o gasto está nos produtores (200-400k por vídeo com correção).
- 02/12: nunca `git add -A` na fila: o produtor deixou frames/ (3 GB) na pasta e o push travou; mande gerar pesados em /tmp/claude-0/heavy e só adicione a pasta do vídeo. SendMessage ao produtor que já tem o contexto é mais barato que produtor novo para 1 ajuste (quadro 1, guardrails).
