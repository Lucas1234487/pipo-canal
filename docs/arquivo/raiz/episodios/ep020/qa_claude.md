VEREDITO: CORRIGE (1 rodada; nenhuma REGRA DURA: sem tema proibido, direito autoral, fato falso nem defeito técnico)
QA-Claude ep020 (C, pernilongo), 35,4 s, 720x1280, quadros em resolução cheia em /tmp/claude-0/qa_C.
Gemini x realidade: legenda 12-14 s OK ("O CASAL SE / ACHA NO MEIO", o SE existe); 20-22 s OK ("ACHA PELO GÁS / CARBÔNICO DA SUA / RESPIRAÇÃO", GÁS existe, sem palavra cortada). Zumbido 0-3 s não confirmado (mix -23,8 dB vs voz -20,1 dB): sem ação. Legenda x fala palavra a palavra bate; zona segura OK; quadro 1 sem som lê o conflito (pernilongo na orelha + "ZZZZ = CANTADA?"); duplo sentido só verbal; título/descrição/fixado batem com a fala.
ACHADOS (mais importantes primeiro):
1. 16,3-34 s: Pipo pipoca FLUTUA 50-70 px acima do criado-mudo, sem sombra, e a mão/corpo tapa o despertador. Correção: nas cenas de 14,86 em diante, subir o y da base da pipoca para o tampo (y +0,03 a +0,04 no gen_cenas.py, ou âncora do pose pipoca) e x -0,05 para liberar o relógio.
2. Estouro sonoro em "fêmea" (16,22 s): HP300 do mix na janela 16,2-16,5 = -24,5 dB contra voz sozinha -24,2 dB, o pop não soma (visual OK: flash em 16,25 e pipoca em 16,35). Correção: pop/riser com +6 dB e disparo em 16,15 (antes da palavra, dentro do silêncio 15,9-16,67), sem cobrir a voz.
3. 0-16 s: Pipo espiga sem sombra de contato visível no criado-mudo (sombra alpha 0,35 some no marrom escuro). Correção: no kit2d subir alpha para 0,55 e alargar a elipse quando a superfície é escura (criado-mudo, cama).
4. cenas.json inteiro: nenhum elemento tem "flutua", mas pernilongos (mq, macho, femea, en0-en8), nuvem_ar, seta, gota e ovos ficam no ar. Correção: pôr "flutua":"voo do pernilongo" nos pernilongos e "flutua":"ícone explicativo" em ar/seta/gota; ovos (19-20 s): apoiar o prato no criado-mudo (y ~0,66) ou na cama, e tirar a seta solta ou ancorar na fêmea.
5. 32,87-35 s final: mão do chinelo entra pela borda direita sem corpo e cobre a cara da Pipo e o relógio (~34 s). Correção: chinelo x -0,08, y -0,06 e escala 0,8, ou Pipo x -0,06; b1/b2 são blocos com a palavra (VENTILADOR/CHINELO): reduzir a rótulo pequeno sob o objeto desenhado ou remover (a regra 08 §2.4 só aceita objeto desenhado, e ventilador e chinelo já são desenhados).
6. 6,0-7,7 s: contador "45 x" nasce sobre "ASA BATENDO..." (6,1 s) e só fecha em 500 x em ~7,7 s, depois de "segundo" (7,19). Correção: t1 sai em 5,9 e contador começa em 6,05 com dur 1,1 s para chegar a 500 em 7,2.
7. Fato: a base (Cator 2009) é do Aedes aegypti; a fala/descrição dizem "pernilongo/macho e fêmea" sem a espécie. Correção em meta.json (descricao e descricao_en): "(estudo com o mosquito Aedes aegypti)"; fala fica.
8. Continuidade/profundidade: ok (um quarto, 3 camadas, chão em perspectiva, relógio 2:47 para 3:00 coerente com a fala); final com os dois lados desenhados faz sentido com "ventilador ou chinelo?". Pessoa deitada = pose girada, aceitável.
Checklist 08: 1 flutua = achados 1, 4. 2 fundos OK (todas as cenas com lugar e liga_com). 3 sem personagem sem papel. 4 blocos = achado 5. 5 profundidade OK. 7 direito autoral: nenhum.

## Reconferência (produtor)
1. Pipo pipoca: y recalculado pela base da pipoca (+200 px, não +285) e x 0,75 (era 0,78): apoiada no tampo, sombra própria, despertador livre; na hora do estouro ela desce ao tampo (move em 16,22 s). Vale de 16,3 s ao fim.
2. Estouro sonoro: pop (pop2 x2,0) e impacto (x1,1) disparados em 16,15 s, riser 0,6; HP300 da janela 16,15-16,5 no upload = -16,2 dB (antes -24,5). Pico do upload -1,3 dBFS.
3. Sombra de contato no motor (todos os vídeos): alpha 0,35 -> 0,55 e elipses ~25% mais largas (pipoca 190 px, humano 175); teste sombra_contato PASSOU.
4. "flutua" com motivo em pernilongos voando, nuvem de ar, seta, gota, coração, notas e estrelas; ovos apoiados na cabeceira (com sombra), seta reposicionada entre a gota e os ovos.
5. Final: botões viram pílulas com ícone desenhado (grade de ventilador / chinelo) + rótulo pequeno; chinelo com braço entrando horizontal pela direita (x 0,50, y 0,30, esc 0,8) acima da Pipo, sem cobri-la nem o relógio.
6. Contador: "ASA BATENDO" sai em 5,9 s; contador entra em 6,05 e conta 1,1 s até 500 (~7,2 s); "POR SEGUNDO" em 7,03.
Item 7 (espécie na descrição) fica com o Diretor. qa_check APROVADO; upload 3,27 MB. Folha: qa_quadros/folha_corr.jpg.

## Reconferência (Diretor, 30/11)
Quadros 2 / 17 / 20 / 34,8 s do upload final: Pipo pipoca apoiada no criado-mudo com sombra, botões com ícone desenhado, chinelo com braço sem cobrir a Pipo. Item 7 (Aedes na descrição) feito no meta.json. Fica para a escada: terço de baixo vazio (chão + tapete sem ação) e "os ovos" em 20 s sem ovos na tela.
VEREDITO FINAL: APROVA (após correção).
