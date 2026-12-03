# Ciclo 08 (02 e 03/12): qualidade visual

## Diagnóstico
O Lucas viu os exemplos do ciclo 07 e reprovou o visual (21h06 de 02/12): estilo feio e mal acabado, uma carteira na frente do rosto de uma criança no exemplo 1, e sem voz não dá para julgar. Conferido: o fundo da sala (primeiro plano do cenário "sala_aula") cobria 48% e 60% do rosto de duas crianças, e nenhuma checagem pegava, porque todas comparavam caixas de personagens e não o que o cenário desenha por cima.

## Mudanças
1. Checagem de rosto coberto por pixel (commits 25a01bf e 9ab79e3 no main). Para cada personagem, desenha só o que vem depois dele e mede quanto da elipse do rosto fica coberta, em 3 quadros por cena. Entra no valida() dos moldes C, M e H, no render2d (qa_scene.json) e no kit/qa_check.py. Reprova a partir de 30% e avisa de 15% a 30%. Exceção declarada: permite_sobre_rosto. Testada num vídeo inteiro (2026-12-02_C): 9 achados, quase todos a faixa fina de som em 15% a 20% (aviso); com 15% como erro a produção da madrugada travaria.
2. Três estilos do mesmo trecho (falas 0 a 2 do 2026-12-01_M, 10,8 s, voz original): polido, recorte de papel e flat geométrico, em /mnt/project-files/pipopop/exemplos/estilos. Recomendação do Diretor: recorte de papel. O Lucas escolhe; o estilo escolhido só entra na produção depois de 11/12 para não misturar com E3 e E4.

## Voz
O edge-tts não funciona na nuvem (o proxy não passa websocket). Caminho testado: Kokoro (kokoro-onnx no PyPI, modelo baixa do GitHub, vozes pt-BR). Instalar precisa do sim do Lucas; a pergunta vai junto com a escolha do estilo ou logo depois.

## Critério e data
- Rosto: nenhum vídeo da fila com rosto coberto acima de 30% até o julgamento de 11/12 (ler os qa_scene.json da fila).
- Estilo: escolha do Lucas; depois, 1 semana de produção no estilo novo julgada pelo % visto mediano contra a semana anterior (data marcada quando ele escolher).
