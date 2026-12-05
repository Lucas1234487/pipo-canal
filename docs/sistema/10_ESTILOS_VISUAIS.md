# 10. Estilos visuais do PipoPop (pedido do Lucas, 05/12/2026 19h12)

Todo vídeo escolhe UM estilo deste catálogo (os estilos são INSPIRAÇÃO: nunca copiar a peça de outro criador, recriar com a nossa cara), o que mais combina com a história. O estilo não é enfeite: o fundo, os objetos, a textura e a tipografia contam o tema. Tudo é 2D desenhado por código no kit2d (o que é "3D" nas referências é feito com truques de 2D: camadas, parallax, sombra, desfoque e perspectiva falsa). Lista oficial e situação de cada um: `kit2d/estilos/estilos.json`.

Origem: 10 estilos vistos no reel de @luizalcortavids (instagram.com/p/DgP-FrlMAbt, assistido sem som em 05/12, engenharia reversa da aparência; a skill dele é paga e NÃO foi comprada), 8 criados por nós, e o padrão da casa.

## Como escolher (roteirista, no roteiro; vai no meta.json como "estilo" e "estilo_motivo")
1. Pelo tema e pela fonte da história (tabela "combina com" abaixo). O estilo tem que ajudar a contar, não só enfeitar.
2. Não repetir o mesmo estilo em 2 vídeos seguidos do mesmo pilar, salvo se os números de 7 dias mostrarem que ele rende mais (aí registre na escada).
3. Estilo ainda não implementado no motor: só pode ser escolhido se o produtor daquele dia for implementá-lo (1 estilo novo por dia, é a melhoria de motor do dia, com teste em kit2d/testes/estilo_<id>). Senão, escolha um implementado.
4. A Pipo é SEMPRE o mesmo modelo, igual em todo vídeo (forma, cores, traço: não vira papel, giz nem silhueta). O que muda é UM ACESSÓRIO que combina com o estilo e a história daquela vez (Lucas, 05/12): chapéu de pirata no mapa antigo, lupa e chapéu de detetive no quadro de investigação, capacete de astronauta no espaço, capa no HQ, coroa de louros no vaso grego, óculos 3D no neon, lanterna no VHS etc. O roteirista anota "acessorio_pipo" no meta.json. A espiga e a pipoca seguem a mesma regra.
5. Regras de 08 §2 valem em todos: nada flutua sem motivo, fundo ligado à fala, objeto desenhado, proporção e realismo do mundo do estilo.
6. Os QAs avaliam "o estilo combinou com a história?" e "o estilo foi bem executado?" (nota visual do Gemini; item do QA-Claude).

## O padrão da casa
0. **pipopop** (implementado). Cartoon 2D chapado, contorno grosso, sombra de contato, 3 camadas, paleta saturada. Combina: cotidiano, humor, M em geral. 

## Os 10 do reel (engenharia reversa)
1. **papel_recortado**. Céu e chão em papel colorido com grão, cada camada com sombra projetada deslocada (o que dá a profundidade e acaba com o "flutuando"), bordas levemente irregulares, nuvens e sol recortados, título em tarja de papel. 2D: textura de ruído multiplicada + sombra offset (6 a 10 px, desfocada) por camada + leve balanço de 1 a 2 graus. Combina: superação, histórias de vida, infância, fábula.
2. **giz_lousa**. Lousa verde-escura com pó de giz, traços de giz que se desenham na tela (animação de traço), texto manuscrito ("minha ideia:"), apagador deixando marca. 2D: traço com textura granulada e revelação progressiva do caminho. Combina: curiosidade (C), explicação, "você sabia sem dizer você sabia".
3. **maquete** (3D -> 2D). Diorama em miniatura sobre uma mesa: objetos com cara de brinquedo, luz quente de cima, foco seletivo (tilt-shift: topo e base desfocados). 2D: perspectiva isométrica leve, sombras suaves arredondadas, desfoque gaussiano em faixa, vinheta. Combina: bastidores, "como funciona", cidade pequena, rotina.
4. **mapa_antigo**. Pergaminho envelhecido, contorno de ilhas, rosa dos ventos, rota pontilhada que se desenha, barquinho que navega, X de destino, monstro marinho na margem. 2D: textura sépia + manchas + traço de tinta animado (o kit2d já tem mapa.py e navio.py como base). Combina: mitologia, épicos, viagens, lendas de lugar, "em cada estado".
5. **teatro_sombras**. Tela laranja iluminada por trás, silhuetas pretas recortadas (personagens com varetas), luz tremulando, cortina nas bordas. 2D: personagens em preto com recorte nítido + gradiente radial quente + oscilação da luz. Combina: lendas, fábulas antigas, terror leve, contos orais.
6. **fliperama_8bit**. Tela de TV/fliperama, pixel art, piso xadrez, controle, placar e "GAME OVER/LEVEL UP". 2D: desenhar em baixa resolução e ampliar sem suavizar + scanlines. Combina: desafios, regras do jogo, "e se a vida fosse um jogo", nostalgia.
7. **quadro_investigacao** (retrô). Quadro de cortiça com fotos polaroid, alfinetes, linha vermelha ligando pistas, post-its, X vermelho nos suspeitos, carimbo final ("NINGUÉM"). 2D: textura de cortiça + fotos com sombra + linha que se estica entre alfinetes. Combina: teoria da conspiração (revelada no fim), mistério, "quem fez isso?", plot twist.
8. **caderno_checklist**. Papel quadriculado ou pautado, fita adesiva, lista com checkbox que se marca, rabiscos de caneta, clipes, adesivos. 2D: textura de grade + traço de caneta animado + objetos de papelaria com sombra. Combina: listas, dicas, "regras de", rotina, comparação.
9. **neon_cinema**. Fundo escuro com brilho neon ciano/magenta, números grandes de capítulo ("CENA 2"), tira de filme com quadros, luz pulsando. 2D: glow (desfoque somado) + linhas finas + tipografia grande condensada. Combina: séries em partes, contagem, "capítulo", suspense.
10. **espaco_3d** (3D -> 2D). Espaço profundo, planeta com anel, estrelas em 3 camadas de parallax, órbitas, título "viagem". 2D: parallax de estrelas, planeta com gradiente esférico e anel em elipse cortada atrás/frente, leve rotação. Combina: ciência, escala, "e se", universo, curiosidades de física.

## Os 8 nossos (pensados para as fontes do Lucas)
11. **hq_quadrinho**. Quadros de HQ com sarjeta, balões, onomatopeias (POW, CRASH), retícula de pontos, linhas de ação. 2D: grid de painéis que entram em sequência + textura de pontos. Combina: herói ou monstro na cidade, ação, humor.
12. **vhs_analog_horror**. Fita VHS: ruído, scanlines, tremida de tracking, data/hora no canto, tela azul de aviso, cores lavadas. Só arrepio leve, nunca gore. 2D: ruído animado, deslocamento de canais RGB, faixas horizontais. Combina: creepypasta, analog horror, lenda urbana, "gravação encontrada".
13. **vaso_grego**. Figuras negras sobre terracota (e o inverso), friso de grega nas bordas, personagens de perfil, coluna jônica. 2D: chapado em 2 cores + padrão de borda repetido. Combina: mitologia grega (e qualquer mito antigo recontado).
14. **livro_popup**. Livro de contos aberto: as páginas viram e os elementos se levantam (pop-up), papel com dobra e sombra. 2D: escala vertical "levantando" + sombra na dobra + página virando por cisalhamento. Combina: lendas, contos de fada recontados, "era uma vez" com plot twist.
15. **aquarela**. Manchas de aquarela que se espalham, bordas úmidas, papel texturizado, cores suaves, traço de nanquim por cima. 2D: manchas com borda irregular e transparência + textura de papel. Combina: história de vida, emoção, saudade, superação, família.
16. **isometrico_lofi** (3D -> 2D). Quarto ou rua em isométrico, como uma casinha de jogo, luz quente de luminária, chuva na janela. 2D: projeção isométrica 2:1, faces com 3 tons (topo, esquerda, direita). Combina: cotidiano (M), rotina, "a vida em casa", madrugada.
17. **infografico_vintage**. Cartaz anos 50: cores creme, vermelho e azul desbotados, setas, ícones, números enormes, retícula, carimbo. 2D: formas chapadas + textura de papel velho + tipografia de cartaz. Combina: curiosidade com números (C), comparações, "quanto custa".
18. **massinha**. Look de stop-motion de massinha: formas arredondadas com brilho, marcas de dedo, 12 quadros por segundo (a animação "pula" de propósito), cenário de feltro. 2D: gradiente de volume + highlight + textura de marca + animar em 2s. Combina: humor absurdo, ruim de propósito, memes.

## Ordem de implementação no motor (1 por dia, a melhoria de motor do dia)
papel_recortado -> quadro_investigacao -> mapa_antigo (base pronta: mapa.py/navio.py) -> vhs_analog_horror -> giz_lousa -> livro_popup -> teatro_sombras -> hq_quadrinho -> aquarela -> vaso_grego -> isometrico_lofi -> espaco_3d -> maquete -> neon_cinema -> caderno_checklist -> infografico_vintage -> fliperama_8bit -> massinha.
A semanal pode reordenar pelos dados (o que rendeu mais sobe). Cada estilo implementado: função em kit2d/estilos/<id>.py, prévia em kit2d/testes/estilo_<id>/previa.jpg, "implementado": true no estilos.json.
