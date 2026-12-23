QA-Claude técnico (do produtor, sem ouvir o áudio), 23/12, corte 2026-12-24_K1 (longo 2026-12-23_LD, trechos C2T9 a C2T15) "A Lua está indo embora, e dá pra medir". Plano B (recorte vertical do upload.mp4 do longo). upload.mp4 720x1280, 39,9 s, 3,47 MB.

## Conferido OK (quadros vistos em qa_sheet.jpg e em stills)
- Estrutura: abertura 2,47 s ("A Lua está indo embora, e dá pra medir.", refletor da Apollo 14 + tela "A LUA ESTÁ INDO EMBORA / e dá pra medir") -> trecho real 34,4 s (fronteiras de fala 176,2 e 210,6 s: a 1ª palavra começa em 176,38 e a última acaba em 210,38; a fala seguinte só começa em 210,98) -> cena final 3 s (Pipo, "Siga o PipoPop", UMA chamada).
- Legenda: refeita no 9:16 a partir do `text` das falas (y ~0,77, Fredoka 60, palavra ativa amarela, 1 linha). "Neil Armstrong" correto (o defeito do C2T15 do longo, grafia do TTS "Níl Ármistrong", não existe aqui); números idênticos à fala: "três vírgula oito centímetros", "dois segundos e meio", "mais de dois metros". Legenda queimada do 16:9 fora do quadro (recorte só entre y 256 e 896 de 1080) e o fundo desfocado vem do mesmo recorte limpo: nada duplicado.
- Telas refeitas no alto: "3,8 CM POR ANO", "APOLLO 11 · 14 · 15", "2,5 SEGUNDOS / ida e volta", "+2 METROS / desde 1969". A tela "ELA ESTÁ INDO EMBORA" do C2T9 foi omitida de propósito (repetiria a da abertura).
- Fatos: nenhum número novo; tudo no fatos.md do longo (3,8 cm; Apollo 11, 14 e 15; 2,5 s; precisão de milímetros; 57 x 3,8 = 2,17 m). 4 links em fatos.md.
- Sem verbo de pedido no gancho e no corpo; chamada só no fim (siga), fala_fb sem "curte/curtir".
- Áudio: upload -14,1 LUFS, pico -0,9 dBFS; faixa EN -15,4 LUFS, pico -1,7; tum, pim em 0 s; fade de 60 ms na entrada e 0,3 s na saída do trecho (sem corte seco). Faixa EN: silêncio entre o fim da fala EN (~35,5 s) e a cena final (36,9 s); sem fala cortada. Gemini média 8,8 (9, 8, 9, 10, 8): sem erro de fato nem de legenda.
- marca d'água Eco aplicada (marca_eco.json), no canto superior direito, ao lado do título da abertura sem encostar.

## Achados / ressalvas
- O recorte do 16:9 (painel 840x640 centrado) corta as laterais: a Lua crescente do C2T9 aparece cortada nas pontas e o laser do C2T13 perde o lado direito do quadro; o assunto continua legível.
- Gemini citou "ondas do mar" aos 2 s; não há mar no corte (é a Lua crescente do C2T9 em desfoque): leitura errada dele, não achado.
- Gemini sugeriu SFX de alicate e de laser: não aplicado (o canal só usa tum/pim e ambiente).

## Não conferi
- Não ouvi o áudio: pronúncia e a faixa EN foram medidas (nível, silêncio, fronteiras), não escutadas. Também não passei o whisper.
- O QA de camadas independente (kit/camadas.py) não foi feito: só WORK/camadas_produtor.json.

VEREDITO: APROVA
