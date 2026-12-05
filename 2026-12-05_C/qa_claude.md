# QA-Claude 2026-12-05_C (O gato de Schrödinger nunca existiu), 19,6 s
1ª passada: CORRIGE
1. 1,4-3,3 s (close "MEIA?/CANECA?"): a Pipo flutua na frente da estante, pés acima da linha do chão e sem apoio. Correção (gen_cenas.py ~l.137, pipo(645,1420)): descer até os pés ficarem no piso, abaixo da linha parede/chão, com sombra de contato (partir de wy ~1540 e conferir no quadro).
2. 16,1-18,0 s: a Pipo-pipoca paira diante do encosto, ~80 px (em 720x1280) acima do assento. Correção (l.248): wy 1235 -> ~1350, base apoiada na almofada, mantendo giro e pulo.
3. 18,0-19,5 s: "VOCÊ ACHAVA QUE ERA SÉRIO?" desce até ~81% da altura (limite 80%, alerta fora_zona_segura), sob a interface do Shorts. Subir para centro y ~0,73. O mesmo para "ERA DEBOCHE" (16,9-18,0), "SCHRÖDINGER, 1935" (7,4 s) e "SÓ NA IMAGINAÇÃO" (8,4-9,9).
Opcional na mesma rodada: SFX do estouro (15,34) -3 dB para não cobrir "Ridículo"; volume medido -15,3 LUFS (alvo -14); 0-1,4 s a Pipo não encosta o ouvido no pacote (previsto no roteiro).
Piso: conteúdo sem violação aparente; 2 fontes por fato listadas em fatos.md (URLs não reabertas por mim); fala não exagera; gancho.py PASSA (1 aviso: registrar a pauta).
Atenção (não travo): Schrödinger é pessoa real (retrato desenhado genérico + nome); figura histórica, tema pedido pelo Lucas; Guardrails §1.7 não prevê a exceção por escrito.
Checklist: fundos coerentes; nenhum bloco com palavra; só a moça, a Pipo, o gato e o retrato, todos com papel; 2 braços/2 pernas (partes ocultas pelo presente); caixa, átomo, retrato e poltrona apoiados; Pipo no braço da poltrona (5,5-9,9) apoiada.
Pipo incha e treme (14,1-15,3) antes de estourar: OK. Loop: 18,0-19,5 volta ao enquadramento do quadro 0: OK. Legendas com grafia certa; cortes a cada 2-3 s.
Abertura A2 OK; plot semeado no 1º segundo; ângulo e esqueleto diferem de 12-02/03/04_C (historico.csv parado em 26/11, comparei pela fila). Sem fotos nem obra protegida.
Limite: não ouvi o áudio (pronúncia e mixagem só pela avaliação do Gemini).

## Reconferência (produtor da correção)
Feita por quem corrigiu (não é QA independente), em quadros do render novo.
1. 1,4-3,3 s: RESOLVIDO (quadro 2,4 s em 1080x1920). Pipo em wy 1520, pés no piso abaixo da linha da parede, com sombra de contato. Para os pés e o corpo não caírem sob a legenda, a câmera da cena mudou (zoom 1,55 -> 1,4; cy 0,648 -> 0,70) e "MEIA?" foi para x 0,153.
2. 16,1-18,0 s: RESOLVIDO (quadro 17,2 s em 1080x1920; 16,4/16,7/17,7/17,9 s reduzidos). Pipo-pipoca apoiada na almofada, em wy 1312 (1350 reprovava no molde: "fora da superfície poltrona"). Câmera da cena cy 0,52 -> 0,555 para a legenda não cobrir o corpo.
3. 7,4 / 9,0 / 17,2 / 19,0 s: RESOLVIDO COM DESVIO. Os 4 textos em centro y 0,745 (pedido <= 0,73, que invadia a faixa da legenda 0,60-0,72): ficam abaixo da legenda, base <= 0,77 (limite 0,80). "ERA DEBOCHE" de tam 84 -> 74. qa_check sem texto_na_faixa_legenda; restam 2 alertas fora_zona_segura de 1-2 quadros (15,4 s e 19,3 s), nos mesmos quadros da 1ª passada.
4. 4,2 s (caixa) e 11,0 s (átomo), 1080x1920: RESOLVIDO. Sombras visíveis. A da caixa ficava escondida pela legenda: câmera da cena cy 0,725 -> 0,755 e sombra mais larga; átomo com sombra mais larga na mesa.
5. 15,34 s: APLICADO, não ouvido. Os três sons do estouro -3 dB (estoura 1,0 -> 0,71; impacto 0,8 -> 0,57; pop 1,2 -> 0,85).
qa_check pt: APROVADO na parte automática. upload.mp4 720x1280, 19,57 s, 3,37 MB, -15,3 LUFS, pico -1,1 dBFS.
Não refeito: avaliação do Gemini (é do corte anterior).

VEREDITO: APROVA
