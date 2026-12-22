# QA-Claude 2026-12-23_LD (longo dark, 8:34, PT + faixa EN) - 21/12/2026 - checagem técnica
VEREDITO: APROVA (2ª passada: os 5 defeitos da 1ª foram corrigidos).
- Técnica: 1920x1080, 30 fps, 514,1 s; faixa_en.mp3 514,13 s. Sem congelado longo; blackdetect só em 464,2-465,6 (crescente da Terra no preto, visível). Música contínua, sem buraco.
- Áudio: whisper (small, medium nos trechos suspeitos) PT e EN batem com o roteiro; números conferem; nomes estrangeiros aceitáveis (Reid Wiseman e Durham soam aportuguesados, sem mudar sentido).
- Data: "hoje à noite", "hoje às 22h28" e "amanhã às 5h30" corretos para quem vê a partir de 23/12 11:00.
- Fatos: números da narração e da tela conferem com fatos.md (22h28, 356.740, 42 mil, 28 Terras, 14/30/8%, 27/25 mm, 3,8 cm, 2,5 s, 406.771, +50 mil, 54 min, 12 mil). Sem fato falso.
- Pessoas/fotos: retrato da Apollo 8 é o certo (fileira de trás Borman, Lovell, Anders, pela NASA); C6T4 é Anders (images.nasa.gov 6972878). Sem logo em destaque.
- Meta: título, fixado e tela final coerentes; capítulos 0:00/0:35/2:19/3:50/5:04/6:36/7:45 batem; descrição 1.812 caracteres; miniaturas com 3 e 2 palavras. licencas.py validar: OK (109 itens).
- Piso: sem tema proibido, sem verbo de pedido na narração, Pipo não fala.

## Defeitos da 1ª passada
1. 204,4-~208 s (C2T15): legenda com a grafia do TTS na tela: "Desde que Níl Ármistrong pisou lá". Correto: "Neil Armstrong" (a legenda deve usar `text`, não `fala`).
2. 199,9-204,0 s (C2T14): foto LRO com rótulos em inglês (ALSEP, LRRR, "Falcon descent stage", LRV1) e a legenda por cima de "descent stage" e "LRV1": texto embolado e ilegível. Trocar a imagem ou recortar os rótulos.
3. ~302-304,3 s (C3T15): "Até uma véspera de Natal" (1968) mostra o foguete SLS da Artemis na plataforma. Usar Saturn V de 1968.
4. 477,2-~481 s (C6T3): "Amanhã à noite ela ainda parece cheia" com meia-lua (quarto) na tela. O mesmo arquivo aparece em 96,7-101,9 s (C1T11), onde a fala compara duas Luas cheias. Trocar por Lua cheia nos dois.
5. ~242-244,9 s (C3T3): tela "THEIA, mais ou menos do tamanho de Marte" com um asteroide minúsculo ao lado da Terra (com oceanos): a pedra é lida como Theia. Usar imagem de corpo do tamanho de planeta (m_smashup ou similar).

## Sugestões (não travam)
460,0-461,8 s "lá está a Terra, de novo" sobre cabine sem Terra; 341 s cartela "APOLLO 8 HOME MOVIES" do rolo à mostra; 387 s porta-aviões arroxeado sob "calendário brincando"; 9,9-13 s "quem olha" é um artista de palco com rosto visível, não uma silhueta; miniatura A tem um borrão visível no guindaste; legenda de C5T11 sem pontos ("janela Em 2026"); teste da unha sem mão na tela.

## 2ª passada (upload.mp4 novo, 514,1 s; stills só nos instantes abaixo)
1. 205,6 e 209 s: legenda "Neil Armstrong". Verificado.
2. 201 e 203,3 s: refletor no lugar da foto LRO com rótulos. Verificado.
3. 302,5 e 303,8 s: Saturn V na plataforma. Verificado.
4. 97,7, 101, 478,7 e 480,5 s: Lua cheia. Verificado.
5. 242 e 244 s: Theia como corpo de tamanho planetário. Verificado.
- 456,5-461 s: cabine da Orion (art002e014235 é Jeremy Hansen fotografando no sobrevoo lunar, conferido em images.nasa.gov). OK.
- licencas.py validar: OK (105 itens). Áudio e demais trechos não foram reconferidos nesta passada.

VEREDITO: APROVA
