VEREDITO: CORRIGE
QA-Claude 10/12 (quadros EN e PT contra a decupagem; áudio não foi ouvido).
REGRA DURA (defeito técnico, a promessa não se cumpre):
1. Ilusão, 0-20 s (T1, T2, T4, T7): as listras são recortadas no círculo da bola (5 de 9 px, mais tinta que bege). Lê-se "bola pintada de listras vermelhas", não bola bege que parece vermelha; o bege continua visível nas frestas. Tirar as listras parece apagar pintura.
   Correção: listras passando POR CIMA da bola E continuando no fundo (campo por coluna, ~1,5x o diâmetro para cada lado possível), mais finas (<= 40%, ex. 4 de 10 px); no T3 o campo inteiro desliza. Testar a 360x640 antes do render duplo.
2. T7, 18,92-20,23 s: a Pipo NÃO segura a bola bege. A bola (r68) fica atrás dela, em cima do abajur, e parece ser a cúpula/globo do abajur; as folhas não a tocam.
   Correção: bola bege erguida nas folhas da Pipo, ao lado da vermelha, mesma altura e mesmo r74, inteira à frente e sem cobrir o abajur (ex. x ~0,68, y da vermelha; Pipo logo abaixo).
Outras (ajuste, mesma rodada):
3. PT, 6-7,2 s: pílulas "VERMELHO?" e "VERDE?" se encostam/sobrepõem. Reduzir tam ou afastar (x 0,20 / 0,51 / 0,79).
4. T2, ~4,5 s: "RED?"/"VERMELHO?" aparece minúsculo antes da entrada (4,93 s). Ocultar até o `em`.
5. T6, 17,6-18,9 s: as listras só voltam por completo no fim do trecho (18,5 s em diante); antecipar para ~17,7-18,3 s para dar tempo de ver as 3 cores.
Gosto (não trava): legenda y 0,32 em T1/T7 roça o coque da leitora (y 0,29 resolve).
OK: fatos (2 fontes, sem exagero na fala), versão PT (fala, textos, legenda), Pipo sem fala e sobre ninguém, sem verbo de pedido, legenda fora de rostos, sem obra protegida.

## Decisão do Diretor (10/12): Rodada de correção aplicada
Listras vermelho/verde/azul agora também no fundo (painel atrás das bolas; na bola fica só a faixa da cor dela), que é a construção real da ilusão do confete: conferido em quadros a 360x640. Último trecho: abajur retirado e bola bege junto da Pipo, ao lado da vermelha. Pílulas PT desencontradas.
VEREDITO FINAL: APROVA
