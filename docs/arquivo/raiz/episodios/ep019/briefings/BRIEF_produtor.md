# Brief do PRODUTOR — ep019 (H, série "olhos pra frente" PARTE 3 e final: primatas + regra invertida) — vai ao ar DOM 29/11/2026 19h09

Você é o produtor único (O2 cenário + O3 som + O4 montagem). Sozinho, sem subagentes. Rode tudo de /home/claude/pipo-canal.
WORK = /home/claude/2026-11-29_H (roteiro.json APROVADO pelo Diretor + fatos.md; não mude as falas).
PRAZO DURO: upload.mp4 + meta.json + qa_check APROVADO até 16h00 (Brasília: `TZ=America/Sao_Paulo date`). Constância > perfeição.

## Leia (só isto)
docs/sistema/specs/O2_cenario.md, O3_sonoplastia.md, O4_montagem.md; docs/diretor/cadernos/O2.md, O3.md, O4.md (últimas lições); kit2d/CENAS.md; docs/diretor/series/olhos_pra_frente.md (parte 3). Partes anteriores (mesmo elenco de bichos, NÃO repetir estrutura de cenas, paleta de abertura nem música de abertura): episodios/ep013/cenas.json (parte 1) e episodios/ep015/cenas.json (parte 2: abertura mostarda, música viagem).

## Lições de hoje (ep017/ep018) — obrigatórias
- NUNCA edite WORK/aud/*.wav à mão. Ganho/duck só por parâmetros do cenas.json/compose.
- Pico de áudio do upload <= -1 dBFS (o ep018 usou alimiter=limit=0.76 no encode do upload).
- Contadores animados (%, anos, copos) precisam JÁ estar no valor final quando a voz diz o número.
- Textos/chips legíveis no celular (nada com menos de ~40 px de altura de letra em 1080p). Português correto nos textos.
- Pipo nunca encostando em placas/botões/barras; inteira no quadro; fora da faixa da legenda.

## Recursos novos que este vídeo pede (motor vivo; faça o mínimo, com teste curto em kit2d/testes/ se mexer em código)
1. Ana com OLHOS NAS LATERAIS DA CABEÇA (como pombo) e a transição dos olhos indo da frente para os lados (linha 6). Se humano2.py não tiver, acrescente uma opção (ex.: "olhos_lado": true) que afasta os olhos para as bordas do rosto, em perfil-ish; mantenha o padrão intacto quando a opção não vier.
2. Primata pequeno em árvore (linhas 3-4). Se bicho.py não tiver espécie de primata, acrescente "macaco" simples (no traço dos outros bichos, olhos na frente) OU use foto real CC0 de primata (lêmure/társio) em tela cheia via kit/imagens.py com mergulho para o 2D (proveniência em WORK/img/proveniencia.tsv + crédito na descrição). Escolha o que couber no prazo.

## Passos
1. `python3 kit/tts.py WORK` -> timing.json (esperado 55-65 s; se passar de 66 s, avise).
2. cenas.json seguindo as "shot" do roteiro.json. Obrigatórios:
   - QUADRO 1 legível sem som: cozinha de manhã, Ana com olhos do lado derramando café fora do copo; contador "COPOS ERRADOS: 3" (y >= 0,145, entra até 0,3 s; o guardrails REPROVA se o 1º texto de 3+ palavras não entrar até 0,3 s); "PARTE 3" pequeno no canto.
   - O contador "COPOS ERRADOS" é o MESMO objeto do quadro 1 e na linha 10 vira 4 (já 4 quando a voz diz "quarto").
   - Linha 2: SPLIT pombo (olho do lado) x rosto humano (olho na frente), "?" gigante.
   - Mergulho (fundos.py) para floresta antiga; primata com linhas de mira entre galhos, pula e pega um inseto; texto "HIPÓTESE".
   - Linha 6: carimbo "REGRA INVERTIDA" + os olhos da Ana deslizando para os lados (a regra acontecendo).
   - Rua com faixa (leque de visão largo), agulha errando a linha, selfie só com uma orelha (celular genérico).
   - Linha 11: clima fechado (noite/petroleo, padrao chuva, música mistério), Ana triste no sofá.
   - Linha 12 (virada): casa da mãe (humana mais velha, olhos normais) com leque de visão "de mãe" em volta (fogão, porta, foto da filha). PIPO ESTOURA em "tudo" (flash, pop, troca para paleta quente e música aventura); depois "forma": "pipoca".
   - Linha 13: SPLIT tiranossauro da parte 2 x mãe; etiquetas "CAÇADOR" / "QUEM CUIDA".
   - Linha 14: "foto de família da série" (pombo, tiranossauro, Ana) + lição na tela.
   - Fim: 2 botões "NA FRENTE / DO LADO", "FIM DA SÉRIE", Pipo pipoca; acaba logo depois da fala.
   - Nada de violência; nada de símbolo religioso.
   - Corte a cada 2-3 s, troca de paleta, fundo com vida, nada parado > 3 s, nada na faixa da legenda (y 0,60-0,72), textos curtos em PT.
   - VARIEDADE: paleta de abertura diferente de mostarda (parte 2), tomate (ep018) e da parte 1; música de abertura diferente de viagem e percussao.
3. Som (O3): som em toda entrada, café caindo, erro na agulha, grilo na selfie, chuva no clima fechado, silêncio 0,3-0,4 s antes de "tudo", estouro audível no celular, voz 18-24 dB acima da música. Só CC0 de assets/.
4. `python3 kit2d/render2d.py WORK` -> `python3 kit/compose.py WORK` -> `python3 kit/qa_check.py WORK pt` até APROVADO. Extraia em resolução cheia quadros 0,5 s, linha 6, linha 10, o estouro, linha 13 e o último segundo numa folha WORK/qa_quadros/folha.jpg e olhe com os seus olhos.
5. WORK/upload.mp4 (720p, até 3,8 MB, pico <= -1 dBFS) e WORK/meta.json completo no formato de /home/claude/pipo-canal/fila/2026-11-28_H/meta.json (com serie "olhos_pra_frente", parte 3, relacionado "ep015 (parte 2)"):
   - titulo (<= 50): "E se o seu olho fosse do lado? 👀 Parte 3"
   - descricao 2-4 frases: ficção — e se a gente tivesse olho do lado, como o pombo; os fatos são reais: os primeiros primatas viviam em árvores e a principal hipótese é que o olho na frente ajudava a calcular o pulo de galho e pegar inseto (Cartmill, 1974; visão em profundidade); olho do lado dá quase 360 graus de visão, o nosso cerca de 180; parte 3 de 3 da série Olhos pra frente; + hashtags (+ crédito de foto CC0 se usar).
   - hashtags, comentario_fixado, interacao, humor, aposta ("evolucao"): do roteiro.json. horario_sugerido "2026-11-29 19:09". tema "olhos pra frente parte 3: primatas e regra invertida", emocao "riso -> tristeza leve -> ternura com a mãe", reconhecivel "café da manhã, atravessar a rua, linha na agulha, selfie, ligar pra mãe", estilo_animacao, versao_pipo, musica, meme, erro_proposital "nenhum", foto_real, voz, duracao, titulo_en, descricao_en.
6. Apague WORK/frames DEPOIS do último compose. Bilhete curto em WORK/bilhetes/produtor.md e 1 lição datada (até 3 linhas) no fim de docs/diretor/cadernos/O4.md. NÃO faça commit nem push (o Diretor commita o que você mudar em kit2d/).

## Retorno ao Diretor (até 10 linhas)
Caminho do upload.mp4, duração, tamanho, pico dBFS, qa_check, segundo do estouro, recursos novos (arquivos mexidos + teste), caminho da folha, riscos.
