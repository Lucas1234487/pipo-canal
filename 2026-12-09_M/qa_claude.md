# QA-Claude (agente novo, nao fez o video) - M 2026-12-09, EN e PT
Veredito: CORRIGE (leve, 1 rodada; nada trava a publicacao). REGRA DURA: nenhuma (sem tema proibido, sem marca/banco, sem direito autoral, Pipo nao fala nem cobre corpo, sem verbo de pedido, nao "made for kids").
Duracao EN e PT 23,02 s (iguais). Quadros extraidos de upload.mp4 e upload_pt.mp4 (/tmp/qa_M) e comparados aos 10 trechos: ordem, mae (escala/roupa constantes), geladeira com cartaz+cadeado (T1,2,5,6,9,10), post com gorro (T3,4), moeda 10/100, anzol, BAIT!/BLOCKED! nos segundos da decupagem (12,9 s / 16,2 s), loop volta ao quadro 0. Seguiu a decupagem.

## CORRIGE (gosto/tecnica, nao regra dura)
1. Item 10 (A2): `kit/gancho.py` ainda da FALHA "quadro 0 com cenario chapado". O quadro real e uma cozinha com a mae (parece falso positivo do detector, fundo HQ de retícula), mas o gate nao zera: ajustar a marcacao do quadro 0 no roteiro/cenas ou registrar a excecao.
2. T8, 16,8 s: a pilha "1K" fica no ar ao lado da mae, sem chao nem sombra de contato (flutua sem motivo) e e um bloco com a palavra escrita. Descer a pilha ao piso (y ~0,82) com sombra.
3. Fato (nuance): "Pix is Brazil's instant-payment APP" (T5 fala e tela). Pix e um sistema de pagamento do Banco Central, nao um app (o Gemini cetico apontou). Trocar por "payment system" na fala EN, no texto de tela e na fala PT correspondente.
4. T7, 14,0 s: a linha do anzol corta a legenda ("BUT THAT | PAYOUT"). Mover a legenda do T7 para y 0,30 ou deslocar o anzol para x >= 0,55.
5. T5, 10 s: a moeda "10" cobre parte da bochecha da mae; afastar ~0,06 em x (foco continua a moeda).

## Gosto (nao trava, "abaixo_do_qa" se ninguem ajustar)
- Pipo muito pequena (0,244) no canto direito em quase todo trecho; no T3/T4 quase some. Funciona como "detetive" discreta, mas rende pouco; considerar 0,30 e mais perto da mae.
- Legendas fora do meio e abaixo de 0,80, sem cobrir rosto/Pipo/texto de tela; cores ciano/branco sobre parede amarela legiveis. Gancho: 5 palavras, 2a pessoa, contradicao, emocao no quadro 0. Final na pergunta na tela; fala termina em "And that's why" (loop). Ritmo sem parada > 3 s.
- Estilo hq_quadrinho bem executado (retícula, camadas, sombra no piso, Pipo reconhecivel e vira pipoca em T7). Post e moedas flutuam por convencao de HQ (declarado).
- Fatos: Santander e InfinitePay cobrem isca R$10->R$100, bloqueio apos R$1.000 e "retorno em minutos"; fala nao exagera. Sem fotos reais (proveniencia nao se aplica). Angulo (a isca paga de verdade) novo frente a 01/12 (clone de voz).
- PT: voz Antonio, textos de tela e legenda em PT corretos, mesma duracao, valores em R$.
- O Gemini (avaliacao_gemini_en.md) avalia como publico brasileiro; o drop-off por idioma e esperado e nao conta contra o video EN.
Veredito: APROVA (correção aplicada: fato 'payment system' na fala EN e na tela, tts/faixa_pt refeitos; pilha 1K no piso com sombra; linha do anzol deslocada para x 0,63, fora da legenda; moeda 10 afastada do rosto; cenário do quadro 0 declarado como cozinha, gancho.py PASSA; EN e PT re-renderizados, qa_check aprovado)
