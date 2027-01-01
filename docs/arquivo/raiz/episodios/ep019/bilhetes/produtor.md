# Bilhete do produtor, ep019 H (olhos pra frente parte 3)
- upload.mp4 58,9 s, 3,38 MB, pico -1,2 dBFS, qa_check APROVADO. Estouro da Pipo em 44,68 s ("tudo"), silencio 44,28-44,68, riser 42,2.
- Som: misterio (offset 10, voz 18,7-22,6 dB acima) ate o estouro; aventura por sfx (ganho 0,105, 17-25 dB) do estouro ate o fim. Whoosh em cada corte, agua, chuva, grilo, erro da agulha.
- Motor novo: humano2 "olhos_lado" (0-1, anima com muda); bicho "macaco" (mira, braco_dir, bracos); icones cafe, agulha, livro, alvo, leque, selfie, msg, galho, inseto; cenario "floresta"; rua com "faixa": true. Teste: kit2d/testes/macaco e ep019cena.
- Gerador: WORK/gen_cenas.py (timing -> cenas.json). Musica/ganho da aventura ajustados direto no events.json apos o render (mesmos valores no gerador).
- Riscos: o "contador" do quadro 1 e recriado nas cenas 2 e 10 (mesma posicao/estilo, nao o mesmo objeto); mae e "idoso" sem oculos; macaco so tem vista frente.
- Correção: legenda com tracking (kit/compose.py draw_caption, o I de TIVESSE colava); errado 28,82 -3 dB, errado 29,60 -6 dB, ohh -3 dB, carimbo IMPOSSÍVEL com carimbo.ogg; olhos da Ana deslizam a partir de 20,40 (inverte) com squash/escala/pula; botões finais y .43. Re-render, compose, qa APROVADO, pico -1,2 dBFS.
