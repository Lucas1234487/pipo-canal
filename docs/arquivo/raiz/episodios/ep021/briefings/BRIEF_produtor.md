# Brief do PRODUTOR — ep021 (M, momento: "ano que vem eu começo" — promessa de ano novo funciona) — vai ao ar SEG 30/11/2026 18h33

Você é o produtor único (O2 cenário + O3 som + O4 montagem). Sozinho, sem subagentes. Rode tudo de /home/claude/pipo-canal.
WORK = /home/claude/2026-11-30_M (roteiro.json APROVADO pelo Diretor + fatos.md; NÃO mude as falas).
PRAZO DURO: upload.mp4 + meta.json + qa_check APROVADO até 15h00 (`TZ=America/Sao_Paulo date`). Constância > perfeição.

## Leia (só isto)
docs/sistema/08_HISTORIAS_E_VISUAL.md §2 (REGRAS VISUAIS); docs/sistema/specs/O2_cenario.md, O3_sonoplastia.md, O4_montagem.md; últimas lições de docs/diretor/cadernos/O2.md, O3.md, O4.md; kit2d/CENAS.md (o motor ganhou HOJE sombra de contato automática, `flutua`, câmera cx/cy, pose `deitado`, `quarto_v2`, objetos ventilador/chinelo; veja o fim do arquivo); docs/pesquisa/fichas/QKqaDvM87uc.md (vovó sentada atrás da mesa em primeiro plano = o padrão a perseguir). Exemplo de HOJE para aprender o que deu certo e errado: /home/claude/2026-11-30_C (gen_cenas.py, qa_claude.md). Para NÃO repetir: fila/2026-11-29_M/cenas.json (abertura uva/tomate, música percussao) e o C de hoje (quarto à noite, música misterio).

## Lições do C de hoje (obrigatórias)
- O QA pegou: Pipo flutuando sem sombra, objetos no ar sem "flutua", botões finais como bloco de palavra, mão sem braço, e o TERÇO DE BAIXO DA TELA VAZIO (chão escuro sem ação). Hoje: enquadre mais perto (câmera cx/cy) para a mesa/objetos ocuparem a parte de baixo, e todo objeto citado na fala APARECE na tela naquela fala.
- Pop do estouro tem que somar no áudio (HP300 do mix na janela do estouro >= 6 dB acima da voz), disparado ~0,1 s antes da palavra.

## Este vídeo: melhoria visível (roteiro.json "melhoria_aplicada"; copie para o meta.json)
3 CAMADAS DE VERDADE: fundo = quarto/escritório de dia com o CALENDÁRIO DE PAREDE desenhado; meio = a moça SENTADA (cadeira) com sombra de contato; frente = ESCRIVANINHA em primeiro plano tapando a cintura dela, com caderno, caneta, caneca. Se o motor não tiver "escrivaninha de primeiro plano", crie-a no kit2d (tampo em perspectiva, 2 tons + brilho na borda, pés), registre em kit2d/CENAS.md, com 1 teste em kit2d/testes/escrivaninha/. Objetos DESENHADOS (nunca bloco com nome): calendário cuja folha de NOVEMBRO vira para DEZEMBRO (animado), tênis de academia empoeirado, prato de salada, livro, caderno de promessas, celular com grupo "AMIGOS" (genérico, sem números de curtidas). Cada cena com "lugar" e "liga_com".

## Passos
1. `python3 kit/tts.py WORK` -> timing.json (esperado 28-38 s).
2. cenas.json seguindo as "shot" do roteiro.json. Obrigatórios:
   - QUADRO 1 legível sem som (até 0,3 s): moça na escrivaninha, calendário virando, tênis empoeirado; texto topo (y >= 0,145) "ANO QUE VEM EU COMEÇO".
   - Pipo aparece cedo (espiga, SENTADA na mesa, com sombra), nunca parada enquanto a voz fala; ESTOURA em "metade" (linha 5) com flash e pop audível; depois "forma": "pipoca", apoiada, inteira (x 0,15-0,85), fora da faixa da legenda (y 0,60-0,72).
   - Barras 46% (grande) x 4% (minúscula) legíveis; estudo = prancheta com gráfico desenhado, calendário passando 6 folhas; boneco no sofá com controle (pode ser corte rápido para a sala, apoiado no sofá).
   - FINAL coerente com a última fala: a mesma escrivaninha, caderno aberto com "MINHA PROMESSA: ____" e celular com o grupo "AMIGOS"; acaba logo depois da fala.
   - VARIEDADE: paleta de abertura diferente de uva, tomate e da noite do C (dia claro: "menta"/"pessego"/"ceu" ou outra); música diferente de percussao e misterio (adventure-intro-title-cinematic-epic baixa, ou outra de assets/musica); estouro com efeito diferente do C de hoje e do zoom_blur.
   - Corte/troca de enquadramento a cada 2-3 s, nada parado > 3 s, textos curtos em PT correto.
3. Som (O3): virar de página no quadro 1, tênis (tum), caneta riscando, estouro audível, silêncio 0,3 s antes de "metade", voz 18-24 dB acima da música, pico <= -1 dBFS. NUNCA edite aud/*.wav à mão.
4. `python3 kit2d/render2d.py WORK` -> `python3 kit/compose.py WORK` -> `python3 kit/qa_check.py WORK pt` até APROVADO. Extraia em resolução cheia 0,3 s, um quadro por fala, o do estouro e o último segundo em WORK/qa_quadros/ + folha.jpg e OLHE: alguém flutuando? fundo/objeto bate com a fala? bloco com nome? terço de baixo vazio? Pipo na borda/sob a legenda? português?
5. WORK/upload.mp4 (720x1280, até 3,8 MB) e WORK/meta.json no formato de /home/claude/2026-11-30_C/meta.json:
   - titulo (<= 50): "Ano que vem eu começo? Prometer funciona 📅"
   - descricao 2-4 frases: um estudo da Universidade de Scranton (EUA, Norcross e colegas, 2002) acompanhou pessoas por 6 meses: 46% de quem fez promessa de ano novo ainda estava firme, contra 4% de quem só queria mudar; então pode prometer, só não deixa pra segunda; manda pro amigo do "segunda eu começo"; + hashtags.
   - hashtags, comentario_fixado, interacao, humor, aposta ("ousado"), melhoria_aplicada, vs_anterior: do roteiro.json. "abaixo_do_qa": false. horario_sugerido "2026-11-30 18:33". tema "promessa de ano novo funciona (46% x 4%)", emocao "culpa reconhecida -> alívio e 'vou prometer'", reconhecivel "calendário, tênis parado, 'segunda eu começo', dezembro", estilo_animacao, versao_pipo, musica, meme, erro_proposital "nenhum", foto_real false, voz, duracao, titulo_en, descricao_en.
6. Apague WORK/frames DEPOIS do último compose. Bilhete curto em WORK/bilhetes/produtor.md e 1 lição datada (até 3 linhas) no fim de docs/diretor/cadernos/O4.md. NÃO faça commit nem push.

## Retorno ao Diretor (até 10 linhas)
Caminho do upload.mp4, duração, tamanho, pico dBFS, qa_check, segundo do estouro, escrivaninha/teste (caminho), caminho da folha de quadros, riscos.
