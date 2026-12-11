# Polimento de estilos e do motor 2D (11/12/2026, aprovado pelo Lucas)

Origem: reel do @pedrobarros.ia ("sua animação parece barata", 11/12) e leitura, na quarentena, dos guias de estilo do
projeto Lemo-Opuscar (lemomo-ai/lemo-opuscar; textos CC BY-NC 4.0). **Nada foi copiado**: são as DECISÕES que
aprendemos, escritas por nós. A Pipo continua o mesmo modelo em todo estilo (10_ESTILOS_VISUAIS.md, regra 4).

## As 4 decisões antes do 1º quadro (vale para todo estilo; QA-Claude item 13)
1. **Movimento**: acelera e desacelera (já temos ease_*), recua antes de pular (ease_in_back), e as partes soltas
   continuam depois que o corpo para (antena da Pipo, cabelo, cauda, folha). Esta última o motor ainda não faz.
2. **Luz**: um ponto mais claro onde está o foco_espectador; o resto um pouco mais escuro. Hoje a vinheta só aparece nas
   reações de meme.
3. **Câmera**: nunca parada. Já existe a "deriva" de 2,5% por cena; nas cenas de 3 s ou mais, um push-in ou pan
   pequeno de propósito.
4. **Som**: cada movimento que entra tem o seu som (O3).

## Fila de melhoria do motor (1 por dia, antes do polimento de estilos; teste em kit2d/testes/)
1. **luz_foco** por cena (FEITO em 11/12, kit2d/render2d.py `luz_foco`, teste kit2d/testes/test_luz_foco.py; 3 rodadas medidas no C de 11/12: cantos -17 a -32%, foco +18%; amostra teste-iteracao/luz_comparacao3.jpg). Uso: `"luz_foco": {"x": 0.33, "y": 0.55, "raio": 0.26, "forca": 0.5}` na cena; texto de tela fica DENTRO da área clara, ou use forca <= 0.35 (o efeito escurece o que estiver na sombra, inclusive texto).
   Especificação original: (`"luz_foco": {"x", "y", "raio", "forca"}`): gradiente radial que clareia o foco e escurece as
   bordas (vinheta quente, puxando para marrom nos estilos quentes e nunca para cinza), por cima do cenário e por baixo
   da legenda e dos textos. Sem a chave: igual a hoje.
2. **continuação** (pêndulo amortecido): partes soltas marcadas no personagem (antena/folhas da Pipo, cabelo, cauda)
   seguem a aceleração do corpo com atraso e balançam até parar. Pré-simulado em passo fixo (determinístico).
3. **entrada "encosta" / saída "levanta"**: o elemento entra grande e desfocado e fica nítido em ~0,5 s; sai crescendo,
   desfocando e sumindo em ~1 s. Serve ao teatro_sombras e a qualquer estilo de papel.

## teatro_sombras (nota do Lucas abaixo de 5; 1º da fila de polimento)
- A cor vem da luz ATRAVESSANDO a peça: desenhe tudo em multiplicação sobre um pano claro. Furos ficam mais claros, e
  onde duas peças se cruzam fica mais escuro sozinho. Não é silhueta preta chapada.
- Lamparina com mancha forte no centro (proporção perto de 6:1 entre o centro e o resto) e tremulação leve e irregular
  (alguns %, perto de 7 Hz). Mais lamparinas acesas, mais claro; noite é menos lamparina, nunca azul.
- Pano com trama, manchas de densidade e bordas mais escuras; vinheta quente.
- Personagens articulados (8 a 12 peças com rebite visível), cabeça um pouco maior, varetas visíveis com mão
  tremendo de leve (alguns px), mais forte na tensão.
- Ritmo de ópera: corre, salta, agacha e CONGELA a pose num golpe de percussão (~1 s, só as partes soltas tremem).
- Título como placa recortada, letras vazadas que brilham. A legenda pode ser uma tabuleta escura com fio dourado.
- A Pipo NÃO vira silhueta: ela fica na frente do pano (palco), como a apresentadora da peça, com o acessório do estilo.

## fliperama_8bit (2º da fila)
- Pixel de verdade: desenhar em baixa resolução (160x90 ou 320x180) com paleta fechada de ~32 cores e ampliar sem
  suavizar. Câmera e camadas se movem em pixel inteiro.
- Luz por degrau de paleta (cada cor sobe ou desce um tom na sua rampa), brilho com pontilhado ordenado (Bayer 4x4),
  nunca transparência.
- Uma ou duas cores "protegidas", que nenhum efeito muda, viram o fio da história (o chapéu da Pipo, a lua).
- Sprites andam a 8 quadros por segundo e chama ou piscada a 12, enquanto a câmera fica a 24. Atuação de jogo: pulinho
  para agir, recuo ao levar golpe, piscar ao sumir.
- Legenda como caixa de diálogo embaixo, com retratinho 32x32 de quem fala (o narrador pode ser um ícone). Transições:
  mosaico, redemoinho de batalha, tremor de 3-2-1 px.
- Manter o que o Lucas já aprovou: textos, lua e chapéu.

## Formato especial "a Pipo em 18 estilos" (reel do @theaigeekk, 11/12)
O mesmo momento (a Pipo estourando) passa pelos 18 estilos, com a lista crescendo na tela ("1. pipopop, 2. paper
cut-out...") e um corte seco a cada estilo. Pauta registrada em PAUTAS.md (Pedidos do Lucas).
