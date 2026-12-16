# QA-Claude 2026-12-17_H (rodada 2; EN + PT; quadros em /tmp/qaH2)
VEREDITO: APROVA com ressalva (um ouvido humano na palavra "Sírs", ~15 s do PT; nada objetivo trava)
1. T6 (14 s) EN e PT: o jornal agora está apoiado numa mesa com tampo, sombra e piso; não flutua. Fundo e objeto batem com a fala ("CALL SANTA" / "LIGUE PRO PAPAI NOEL"); a Pipo está ao lado da mesa, sem cobrir nada. Corrigido (verificado).
2. PT, ~15 s ("um anúncio da Sírs"): faster-whisper small devolveu "da TV Jornal" (15,08-15,66 s) e medium "da FIS do jornal" (15,2-15,44 s). Já não aparece "das cias/das pias" nem "Sears", mas a palavra é uma sílaba curta e ambígua para o Whisper. Soa como monossílabo "sírs/fis", plausível e inteligível no contexto (anúncio, jornal, ligar pro Papai Noel) e a legenda mantém "Sears". Não dá para provar erro audível: APROVA com ressalva. PRECISA de ouvido humano nesse trecho antes de agendar. Se o Lucas ouvir "TV"/"fis", a correção é trocar no TTS por "Sírz" ou "Siérs".
3. PT, ~35,8 s ("o Nórade ainda rastreia"): small = "Nora de", medium = "Norad". A sigla soa clara e a frase flui; aceitável em BR.
4. Legenda: em y ~0,30 (quadro 36 s em PT, 14 s EN e PT), sem cobrir rostos, Pipo, jornal, texto de tela ("70 ANOS", "CALL SANTA") nem mapa; fora da zona abaixo de 0,80.
5. T6 PT 36 s: sala com voluntários, escala e camadas coerentes; a Pipo (pipoca) no canto inferior direito, sem corpo alheio. Sem novo defeito nos quadros conferidos.
6. Itens da rodada 1 (fatos, verbo de pedido, Pipo, som, plot, "NÃO é para crianças") não mudaram: continuam OK.
sugestões (não travam): (a) pronuncia_pt.json segue velho; rodar kit/pronuncia.py WORK pt na próxima. (b) "Spot the sleigh" cobre o topo do mapa (trenó visível). (c) A legenda "Sears"/"NORAD" fica como está.
Não rodei kit/gancho.py. avaliacao_gemini.md não relido.
