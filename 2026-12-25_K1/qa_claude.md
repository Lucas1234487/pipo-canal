QA-Claude técnico (do produtor, sem ouvir o áudio), 24/12, corte 2026-12-25_K1 (longo 2026-12-23_LD, trechos C3T1 a C3T7, 230,62 a 262,42 s) "A Lua nasceu de uma batida entre dois mundos". Plano B (recorte vertical do upload.mp4 do longo, como o K1 de 24/12). upload.mp4 720x1280, 37,55 s, 3,55 MB.

## Conferido OK (quadros vistos em qa_sheet.jpg)
- Estrutura: abertura 2,75 s (quadro da batida, 248,9 a 251,65 s do longo; tela "A LUA NASCEU / DE UMA BATIDA / entre dois mundos"; tum-pim em 0 s; marca Eco ao lado, sem encostar) -> trecho real 31,8 s (fronteiras de fala: 1ª palavra 230,82, última acaba em 261,80; a fala seguinte só começa em 262,62) -> cena final 3 s (Pipo charmosa, estoura em pipoca, "Siga o PipoPop", UMA chamada, tema céu).
- Começo-meio-fim: dois mundos (Terra jovem + Theia) -> a batida e os destroços -> "uma bola só. A Lua.". Não contém o capítulo final do longo nem a pergunta da simulação (C3T8).
- Legenda refeita no 9:16 do `text` das falas (1 linha, y ~0,77, palavra ativa amarela, até 21 caracteres por bloco); "Theia" e "Quatro bilhões e meio" corretos. Legenda e telas queimadas do 16:9 ficam fora do recorte (y 256 a 896 de 1080): nada duplicado.
- Telas no alto: "4,5 BILHÕES DE ANOS / atrás", "THEIA / do tamanho de Marte", "A BATIDA / rocha derretida pro espaço", "A LUA / uma bola só". Números iguais ao falado e ao fatos.md.
- Fatos: nenhum número novo (4,5 bilhões, tamanho de Marte, Theia: NASA e IEA-USP); fatos.md com links.
- Sem verbo de pedido no gancho e no corpo; chamada só no fim (siga); fala_fb sem "curte/curtir"; meta com related_video pzO8sreNzlc, longo_pai, rotatividade alta, horário 2026-12-25T18:03-03:00 (dia de longo, corte depois das 11:00).
- Áudio: upload -14,3 LUFS, pico -1,1 dBFS; faixa_en.mp3 37,56 s, -16,2 LUFS, pico -1,6; fade de 60 ms na entrada e 0,3 s na saída do trecho; cena final falada em PT (atempo 1,12) dentro dos 3 s.
- marca d'água Eco aplicada (marca_eco.json); camadas_produtor.json gravado (3 trechos: abertura, trecho, cena_final).

## Achados / ressalvas
- Gemini (média 7,2; 5, 7,5, 7, 8,5, 8): critica o letterbox do 16:9 em 9:16 (é o plano B aprovado no K1 de 24/12; plano A inviável, mídia do longo sem EDL) e que a cena do disco aos ~26 s mostra o que parece uma estrela dupla (arte conceitual da NASA escolhida no longo, aparece no C3T6 "O resto fica girando em volta do planeta"); sem erro de fato nem de legenda. Não corrigido: trocar exigiria refazer a mídia do longo. "Siga o PipoPop" aparece na tela e na legenda da cena final: padrão do cena_final_v2, igual ao K1 de 24/12.
- O recorte 840x640 corta as laterais dos quadros 16:9 (planetas ficam cortados nas pontas); o assunto segue legível.
- A abertura reusa o quadro da batida, que aparece de novo aos ~20 s no trecho (de propósito: é o momento mais forte).

## Não conferi
- Não ouvi o áudio (pronúncia e faixa EN só medidas), nem passei o whisper.
- O QA de camadas independente NÃO foi feito: WORK/qa_camadas.json não existe e deve ser gravado pelo QA sem abrir o camadas_produtor.json (kit/camadas.py ainda não foi rodado com ele).

VEREDITO: APROVA
