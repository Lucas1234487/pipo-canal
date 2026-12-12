# Caderno do papel Gerente_producao
Lições datadas, 1 a 3 linhas cada. Leia antes de começar; acrescente 1 no fim.
- 25/11 (ep011 C): O2 e O3 em paralelo funcionam com cortes travados em palavras-chave do roteiro (fixadas no briefing do O1) e som em WORK/som.json com merge pelo O4.
- 25/11 (ep010 H): briefings saem antes do timing; trave palavras-âncora no O1 e faça O2/O3 amarrarem nelas. Contador de lâmpadas = elemento casa (31 lâmpadas, luzes = n/31). O3 em paralelo grava som.json e o O4 faz o merge.
- 26/11 (ep012 M): no briefing do O2, escreva o texto exato do quadro 1 com o conflito inteiro (o gancho todo, não só a ordem: o QA pegou "TIRA PRINT" sem o "vai mentir"). Confira cada Edit nos briefings (um falhou sem eu ver) e proíba "marca quem" no comentário fixado do YouTube.
- 28/11 (ep015 H): no modo enxuto, brief do produtor em arquivo + correções por SendMessage ao MESMO agente (contexto preservado) custaram 1 produtor para 3 rodadas; dê no brief o que exige motor novo (dinossauros) e um prazo duro.
- 29/11: na correção do ep017 o produtor quebrou aud/l5.wav (78 bytes) tentando "duck" à mão; o Diretor refez do mp3 com o corte do tts.py. Brief de correção agora proíbe mexer em aud/*.wav.
- 01/12: use o molde (kit2d/moldes/C|M|H.py) e rode m.valida() ANTES do render; Pipo sem sombra, texto fora da zona segura e Pipo na borda foram achados repetidos e agora o validador pega.
- 04/12: humano sempre de corpo inteiro e apoiado (em pé é mais seguro que sentado no sofá); chame o valida() do molde; nó/objeto orgânico não pode virar símbolo geométrico.
- 05/12: tema abstrato (Schrödinger) com enfeite que a fala não cita (árvore de Natal) perdeu para o de ontem; cenário só com o citado.
- 08/12: objeto novo = módulo kit2d/estilos/<estilo>_<tema>.py registrado no estilo; prévia com render2d --quadros (1,5 s) antes do render cheio; texto ancorado no mundo sai da zona segura com zoom+pan; rodar em segundo plano com setsid nohup ... & disown; não passar cenario=apto ao aquarela (puxa o sala antigo).
- 10/12: bitrate do upload depende da duração (60 s: ~430k para ficar abaixo de 3,8 MB). Objeto na mão precisa estar na mão no quadro, não perto.
- 11/12: legenda que começa antes do corte sobra no trecho seguinte; escolha o y pensando no rosto das duas cenas. Sentar no chão: ajoelhado=1 + pernas desenhadas (o 'sentado' sem assento lê como agachado).
- 12/12: não apagar frames/ antes do QA-Claude: corrigir 1 texto PT exigiu renderizar os quadros EN e PT de novo.
