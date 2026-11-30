VEREDITO: CORRIGE (5 achados; fala, fatos e continuidade ok, nada de regravar)
1. 21,9-22,9 s legenda "TIVESSE" sai "TVESSE": o I colapsa no V (confirmado em quadro cheio, não é erro de texto). Correção: letter-spacing +2 px / sem kerning nessa palavra no layout da legenda (ou quebrar a palavra em dois spans), re-renderizar a l5.
2. 29,72 s sfx errado.ogg (Impossível) cobre a palavra: HP300 do mix -17,0 dB contra voz -23,4 dB; mix em 0 dBFS na janela. Correção: errado.ogg 29,72 -> 29,60 e -6 dB; ohh.ogg 30,02 -> -3 dB; errado de 28,82 -3 dB.
3. 20,0-22,6 s Ana parada, olhos só mudam em 22,6 (depois de "olho do lado"). Correção: acoes olhos_lado (muda 0->1, pop em cada olho) em em=w(5,"inverte")=20,40; somar zoom lento/balanço da Ana e carimbo batendo em 20,40.
4. 34,28 s contador vira 4 em "copo de café", 0,45 s antes de "quarto" (34,73). Correção: conta em=qt-0,05 (tique+soco em qt), não qt-0,45.
5. 56-58,9 s botão "NA FRENTE" encosta na cabeça da Pipo. Correção: deslocar botões y -0,03 ou Pipo +0,03 y.
Opcional: 48,2 s "QUEM CUIDA" tem cara de metáfora pelo vs de T. rex x mãe; selo "BRINCADEIRA" pequeno reduz o ataque do cético.
OK: estouro 44,68 s audível (HP300 mix -17,2 dB vs voz -22,6 dB, flash visível), Pipo inteira fora da legenda; hipótese dita como hipótese; título/descrição/fixado batem com a fala (ficção declarada); quadro 1 legível sem som (Ana olho do lado, COPOS 3); macaco mira/pula/pega; "PARTE 3" é split com pombo x rosto (manter, série).

## Reconferência (Diretor, 29/11) — 1 rodada de correção aplicada
- 1 "TIVESSE": era o desenho da legenda em kit/compose.py (I colado); corrigido no código (espaçamento entre letras, vale para todos). Conferido em 22,3 s. OK.
- 2 sons do "Impossível" baixados/trocados por carimbo; 3 olhos da Ana deslizam em 20,4 s com pop/zoom e carimbo; 4 botões finais subiram (y 0,43). Conferido em folha_corr.jpg + quadros 1,0 / 44,9 / 48,5 / 55,0 / 58,6 s.
- Restam nits aceitos: a pipoca roça a base do botão no último segundo; a "foto de família" final tem Ana + pombo (sem o tiranossauro); 55 s fundo liso com a mãe por ~1 s.
VEREDITO FINAL: APROVA (após correção).
