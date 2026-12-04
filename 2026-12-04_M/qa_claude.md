# QA-Claude 2026-12-04_M (14 quadros + folha + gen_cenas.py; 23,4 s; gancho.py PASSA)
VEREDITO: APROVA (reconferência, 10 quadros em resolução cheia; gancho.py PASSA, qa_check APROVADO)
Corrigidos: 1 homem em pé, 2 pernas, sombra | 2 Pipo na mesinha (4-17 e 19-22 s) | 3 nó de fio no lugar da triquetra | 4 três nós visíveis a 18,7 s | 5 "2s/VOLTAS 2" a 13,8 s
| 6 surpreso a 3,3 s, triste a 7,7 s | 7 fala "Fio comprido dá muito mais nó." (compatível com F2) | 8 S6 em milho com CTA até o último quadro | 9 "SOZINHO" e vírgula resolvidos.
Resta só gosto, não trava: closes ainda com muito verde liso; legenda cobre o tampo da mesinha.
--- Histórico da 1ª rodada (já resolvido) ---
1. 0-4, 6,7-8,8, 17,3-19, 22-23,4 s: homem com UMA perna, camisa acaba reta sem quadril, flutua no sofá, sombra fora do pé. Desenhar quadril + 2 coxas/canelas, sentado no assento, pés no chão com sombra sob cada pé (ombros sem emenda de cápsula).
2. 4-17 e 19-22 s: Pipo em pé NO AR contra o encosto (pés/sombra ~100 px acima da borda do assento). pipo_close: pés na linha do assento desenhado ou mesa de centro visível sob ela (hoje só uma tira amarela solta embaixo).
3. 0-23 s: o "nó" é uma triquetra (símbolo celta/religioso) colada, no bolo, na mão da Pipo e no barbante. Trocar por laçadas irregulares cruzadas de fio.
4. 18,5-19 s "MAIS NÓ": nenhum nó visível (um cortado na borda esquerda, outro atrás da Pipo). Em estica(), pôr os bolos em LONGO[6] e LONGO[10], livres.
5. 13,6-14,6 s: contador "VOLTAS 4" com relógio "3s" (estudo: 1 volta/s). Em S3a, giro 0->10 junto de seg 0->10; sem contador de voltas antes (ou zerado).
6. 3,3 e 6,7-8 s: homem sorri segurando o bolo ("deu nó"/"um bolo"). S1b expr="triste"/"bravo" desde o corte; 3,3 s usar "surpreso" no lugar de "assustado" (caiu em sorriso).
7. 17,1-19 s: fala "Quanto mais comprido, mais nó" exagera F2 (estabiliza em ~50% a partir de 1,5 m; pisca é maior). Fala/legenda: "Fio curto quase não dá nó. Comprido dá." e tela "COMPRIDO DÁ NÓ".
8. 22-23,4 s: Pipo pipoca vira milho nos 3 últimos quadros (pisca) e o CTA some. S6 com forma=None (milho), mantendo o CTA até o fim ou sem a troca brusca.
9. Menores: 3,3 s "SOZINHO" duplicado (tirar t2); 10,5 s "BARBANTE," sem vírgula; 19-22 s ponta amarela do milho aparece sob a pipoca.
Checklist 08: 1 flutua SIM (1,2) | 2 fundo ok, mas close vira painel verde sem árvore | 3 ok | 4 ok | 5 chapado nos closes | 6 n/a (M) | 7 ok | 8 itens 1-3 | 9 ok | 10 A2 ok (rosto, texto, voz 0,25 s) | 11 ok (M anterior: cozinha).
Gemini: pernas/sofá CONFIRMADO. Árvore sem base FALSO (tronco e vaso). Fundo chapado 9-16 s PARCIAL (é o sofá em zoom, mas lê como painel). Pipo "do nada" FALSO (por código, estoura de milho em pipoca a 16,9 s, com som; não vi o quadro).
Final: faz sentido (dica -> bolo de novo -> manda); falta só o item 8. Gancho e identificação bons.
