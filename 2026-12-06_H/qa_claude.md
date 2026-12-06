# QA-Claude H 06/12 (46 s; 20 quadros cheios em /tmp/claude-0/heavy/qa_H2)
VEREDITO: APROVA (após correção; ver reconferência)
## Os 4 motivos do Lucas, quadro a quadro
(a) Sobreposição: 0,1 s, 2 s, 23 s, 30 s: o GATO senta NA frente das pernas do Papai Noel (cobre a canela); 0,1 s/23 s: a luva dele encosta no braço da Bia. 17 s: chapéu do Papai Noel tapa o relógio; 14 s: relógio sobre o chapéu. 23 s/30 s: o balão "Vizinha" cobre o chapéu dele. Pipo não toca ninguém (só roça o sapato da Bia em 0-2 s).
(b) Proporção: 0-2 s o Papai Noel tem a MESMA altura da Bia (535 px x 520 px), não "mais alto" como o roteiro manda; sentada (8-19 s) ela fica mais baixa, aí sim. Mãe/caminhão não existe. Bota 39-42 s tem ~3x o sapato da Bia (sapatos dela são ovais minúsculos).
(c) Camadas: ok. Pipo sempre no chão em primeiro plano, sombra/anel próprio, nunca à frente de peito/rosto.
(d) Sentido: a cadeia fecha (gato, pisca-pisca, "não tem Papai Noel", gorro). Falha só no clímax visual (abaixo).
## Gemini: confirma/derruba
- Sem sombra de contato (Santa/Bia/potes): CONFIRMA em parte. Pés plantados na grade, não flutuam, mas sem elipse de sombra; o glow ciano faz as vezes. Só o gato/Pipo têm anel.
- Bota cortada e flutuando 39-41 s: DERRUBA "cortada/flutuando" (inteira, base na grade); CONFIRMA que está sozinha, sem perna, grande demais e SEM sombra.
- Cena 2 (5 s) sem relação: DERRUBA. Potes, caminha, chaves, gato olhando o canto batem com "cuidava do gato". Só falta sinal de Natal (árvore quase fora do quadro).
- Grade x móveis chapados: PARCIAL. Móveis em contorno neon assentam na grade; é estilo coerente, não defeito.
- Tom cômico: CONFIRMA. Papai Noel de óculos amarelos sorrindo, rosa/ciano doce: lê como desenho infantil; só 14-15 (apagão) e 37 s têm clima. Estilo neon_cinema combina na ideia (pisca = regra), execução alegre demais; a tira de filme/CENA N é boa, sem textura nem sombra.
## Defeitos a corrigir (a virada é o ponto)
1. 38,8-42,5 s (cena 14, o arrepio): Bia aparece SORRINDO de olhos fechados/calmos, fantasma translúcida e maior que nas cenas anteriores; o gato é fantasma ao fundo esquerdo e o "FFF" flutua longe dele (x 200 y 590 vs gato y 900). Correção: Bia com a cara de medo da cena 12 (olhos arregalados, boca aberta), de costas parcial/olhando o canto; gato nítido, pelo arrepiado, boca aberta, imediatamente ATRÁS dela com "FFF" encostado nele; bota menor (~metade) com leve elipse de sombra, ao lado do gato.
2. 26,5-28,6 s (cena 10, "a resposta demorou"): o Papai Noel SUMIU do quadro (rack vazio) antes da revelação e volta em 29-31 s. Correção: manter o vulto dele de pé ao fundo (ou o rack com o gorro) neste enquadramento.
3. Frame 0,1 s: legenda "ESSE SAIU DO LUGAR" cobre a testa/óculos do Papai Noel. Subir/descer a faixa p/ y ~900 neste quadro. Outras legendas cobrem só tronco/mãos (alerta do qa_report: rosto do gato/Pipo na faixa).
4. Cena 12 (32,6-36,7 s): Bia olha para fora do canto da árvore e o gorro está sob o pé dela, longe da marca do tapete; olhar para a árvore e gorro ao lado da marca.
5. Escala 0-2 s: subir Papai Noel ~10% (hoje igual à Bia); tirar o gato de trás das pernas dele (pôr no chão ao lado do sofá).
## Checklist
1 flutua: não (sem sombra, ok). 2 fundos: ok, exceto cena 10. 3 sem papel: não. 4 bloco com palavra: não (rótulo "CENA N" é cenografia). 5 profundidade: ok (grade+camadas), sombra fraca. 6 prende em 1 s: sim (rosto assustado + contradição); twist sim; regra escondida sim. 7 direito autoral: ok. 8 posição impossível: bota sozinha (39 s); resto ok. 9 semeado: sim. 10 A2: PASSA. 11 ângulo: novo (primeiro H creepypasta; vs 12-05_H ok).
Estilo: Pipo reconhecível (milho -> pipoca, óculos 3D). Alertas do Gemini sobre "ÄRVORE" (8 s): quadro mostra "NA SALA", não confirmado; conferir ortografia no layout.

## RECONFERÊNCIA (Diretor, 06/12 10h55, após 1 rodada)
VEREDITO: APROVA. Quadros 1/8/17/27/34/40 s conferidos: Papai Noel mais alto que a Bia, sombras, Pipo no chão ao lado, gato nítido na virada, tom mais frio. Resíduo de gosto: visual neon ainda "doce" para creepypasta; Gemini 6,0 -> abaixo_do_qa.
