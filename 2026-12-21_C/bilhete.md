# Bilhete do produtor ao Diretor: 2026-12-21_C (Mito ou verdade? ep. 1)

Duração 22,13 s; upload.mp4 2,39 MB (720x1280); faixa_en.mp3 (Andrew) pronta; qa_check pt APROVADO (1 alerta: texto "NOVA ALTURA" cobre 18% do rosto do tio em 1 quadro, t=13,64 s). Voz PT Antonio; kit/pronuncia.py sem palavra suspeita (código 0).
Áudio: o compose saiu com pico -1,1 dBFS; apliquei alimiter só no áudio (final_pt.mp4 -2,5; upload.mp4 -2,9; faixa_en.mp3 -3,1 dBFS). Loudness ficou ~ -16 LUFS (o kit mira -14).

Reancoragem: tempos da decupagem reescritos no timing.json PT (T1 0-3,76 | T2 -5,76 | T3 -7,60 | T4 -10,13 | T5 -11,39 | T6 -13,18 | T7 -14,73 | T8 -16,94 | T9 -20,20 | T10 -22,00). cenas_grandiosas_s = [7,65, 13,18].

Desvios da decupagem ("trecho Tn: pedido X, feito Y"):
- todos: posição da decupagem = tela do quadro 0; câmera base deslocada (-0,04; -0,06) para a cadeira cair em x 0,69 e a Pipo não ficar na borda; Pipo em x 0,86 (pedido 0,93: era cortada) e pintinho/fita andaram junto.
- todos: Pipo escala 0,30 (pedido 0,244: pequena demais para ler a cara) e o pintinho cresce na mesma proporção (x1,23): a relação "mais alto que ela" em T8-T10 está mantida.
- todos: carimbo MITO?/MITO no canto (x 0,19, y 0,14, pequeno e preso à tela) em vez de x 0,25 y 0,13 (a caixa dele estourava a zona segura e batia na pílula).
- T1/T2: Pipo não agacha para medir o pintinho; fica de pé ao lado e a fita fica ao lado dele. T2: Pipo pula de um pé para o outro; fumaça na areia (fumaca_areia).
- T3/T8: o graveto do tio não aparece; a órbita surge riscada na areia (u 0->1) e em T8 fecha (ov 1 -> 0,12). O pan de T3/T8 só desce (0,04), sem andar em x.
- T4: o tio fica "de pé" (pose comemorando) em vez de "abrir os braços" sentado; o sol_perto incha e desce; legenda T4 y 0,55 -> 0,3 (a 0,55 cobria o rosto do tio de pé; anotado na decupagem).
- T6: câmera "mergulha" no globo grande só com zoom 1,3 -> 1,4 (0,64; 0,52) em vez de 2,2 (a Pipo saía da tela); não há interior separado do globo.
- T7: sem sol_perto (a decupagem não tem); neve cai na praia, tio treme, Pipo vira pipoca (estouro) e a fita sobe (u 0,25 -> 1) para "NOVA ALTURA"; "congela no meio do gesto" = tremida, sem slow-mo.
- T9: a bola-Terra no palito inclina (0 -> 24 graus) e os raios de sol de lado acendem; o pintinho abre a asa por cima da Pipo NÃO foi feito (pose de asa não existe no bicho).
- T10: cartão do ep. 2 quebrado em 3 linhas (não cabia em uma); assinatura: pula + pisca + estouro no último segundo (t=21,0 / 21,2).
- Pipo de pipoca (forma) de T7 até T9; em T10 volta a espiga. Quebra consciente: a decupagem diz "coberta de pipoca" em T8, mas ela volta à espiga em T10 para casar com o quadro 0 do loop.

Kit novo (menor possível, com teste): kit2d/verao_c.py (sol_perto, globo_neve, isopor, neve_cai, orbita_areia, bola_terra, fumaca_areia), registrado em kit2d/render2d.py; teste kit2d/testes/verao_c/teste_verao_c.py (PASSOU). fila/2026-12-21_C/gen_cenas.py fica na pasta. NÃO fiz git add/commit.

Guardrails: FALHA só de avaliacao_gemini.md e qa_claude.md (do Diretor). AVISOS: "se inscreve" genérico (descrição e comentário fixado do roteirista); sem estilos_candidatos (igual ao modelo de 20/12).

não conferi: o rosto do tio na legenda quadro a quadro depois da última volta (qa_check aprovou); a licença da música sugerida (só descrevi o tipo, sem WebSearch).
risco: Pipo e pintinho pequenos no terço de baixo; a cadeira de praia lê como bloco listrado; o QA-Gemini pode apontar "poucos elementos" ou o tio sempre sentado no mesmo lugar.
