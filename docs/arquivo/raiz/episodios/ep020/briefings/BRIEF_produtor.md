# Brief do PRODUTOR — ep020 (C, curiosidade: o zumbido do pernilongo é uma cantada) — vai ao ar SEG 30/11/2026 12h07

Você é o produtor único (O2 cenário + O3 som + O4 montagem). Sozinho, sem subagentes. Rode tudo de /home/claude/pipo-canal.
WORK = /home/claude/2026-11-30_C (roteiro.json APROVADO pelo Diretor + fatos.md; NÃO mude as falas).
PRAZO DURO: upload.mp4 + meta.json + qa_check APROVADO até 09h30 (`TZ=America/Sao_Paulo date`). Constância > perfeição.

## Leia (só isto)
docs/sistema/08_HISTORIAS_E_VISUAL.md §2 (REGRAS VISUAIS: o QA reprova se faltar); docs/sistema/specs/O2_cenario.md, O3_sonoplastia.md, O4_montagem.md; últimas lições de docs/diretor/cadernos/O2.md, O3.md, O4.md; kit2d/CENAS.md (cenário `quarto`, elementos); fichas de referência docs/pesquisa/fichas/QKqaDvM87uc.md (padrão visual: apoio, sombra, primeiro plano). Para NÃO repetir: fila/2026-11-29_C/cenas.json (abertura mostarda, música viagem, estouro zoom_blur).

## MELHORIA DO MOTOR (obrigatória, 1º vídeo do dia; rumo ao "2D com cara de 3D")
Faça em kit2d UMA melhoria geral, com teste em kit2d/testes/sombra_contato/ (script que renderiza 1 quadro PNG e confere algo por pixel):
1. Sombra de contato automática: todo `humano`, `pipo`, `bicho` e objeto apoiado ganha uma elipse escura suave (alpha ~0,35, desfocada) na base, desenhada ANTES do personagem, salvo `"flutua": "motivo"` na cena. Um parâmetro global para desligar.
2. Objeto novo DESENHADO `pernilongo` (kit2d/biblioteca.py ou bicho.py): corpo listrado em 2 tons + brilho, 6 pernas finas, tromba, asas translúcidas com borrão de batida (oscilação rápida), `pousado` true/false, `lacinho` (fêmea), `sexo`. Registrar em kit2d/CENAS.md.
Se sobrar tempo: chão do `quarto` em perspectiva (tábuas convergindo) e leve desfoque nas camadas de fundo. Não quebre episódios antigos (rode o teste e um render curto).

## Este vídeo: melhoria visível (está no roteiro.json "melhoria_aplicada"; copie para o meta.json)
UM lugar só, coerente com a fala, do começo ao fim: o `quarto` à noite (cama, abajur, janela com lua, criado-mudo com relógio, ventilador de chão). Variações de câmera (close na orelha, close na cabeceira, plano da janela) são o MESMO quarto. Cada cena do cenas.json leva "lugar" e "liga_com" (a frase da fala que ela mostra). A pessoa fica DEITADA na cama (ou sentada nela) com sombra de contato; a Pipo apoiada no criado-mudo/mesa; pernilongo pousado na cabeceira com sombrinha. Nada de fundo liso com personagem solto, nada de bloco com nome escrito: ventilador, chinelo, relógio, flor do vaso e ovinhos são desenhados.

## Passos
1. `python3 kit/tts.py WORK` -> timing.json (esperado 33-42 s; se passar de 45 s, avise).
2. cenas.json seguindo as "shot" do roteiro.json. Obrigatórios:
   - QUADRO 1 legível sem som (até 0,3 s): pessoa na cama de olhos arregalados, pernilongo grande perto da orelha com ondinhas, texto topo (y >= 0,145) "ZZZZ = CANTADA?".
   - Pipo aparece cedo (espiga), nunca parada enquanto a voz fala; ESTOURA em "fêmea" (linha 5) com flash e pop audível; depois "forma": "pipoca", inteira no quadro (x 0,15-0,85) e fora da faixa da legenda (y 0,60-0,72).
   - Fêmea com lacinho; macho tomando néctar na flor do vaso da janela; nuvenzinha da respiração indo até a orelha; relógio 3:00; tapa na própria orelha com estrelinhas.
   - FINAL coerente com a última fala: no mesmo quarto, ventilador de chão DESENHADO à esquerda e mão com chinelo DESENHADA à direita + botões "VENTILADOR" x "CHINELO"; acaba logo depois da fala.
   - Duplo sentido leve (a "cantada") só na fala; nada sexual na imagem.
   - VARIEDADE: paleta de abertura diferente de mostarda e uva (noite: "noite"/"petroleo"/"cobalto escuro" casa com o quarto); música diferente de viagem e percussao (cc0-mystery ou a-mystery-travel em volume baixo, ou outra de assets/musica); estouro com efeito diferente do zoom_blur.
   - Corte/troca de enquadramento a cada 2-3 s, nada parado > 3 s, textos curtos em PT correto.
3. Som (O3): zumbido de pernilongo (procure em assets/sfx; se não houver, gere com kit/sfx_procedural.py um tom ~500 Hz com vibrato, CC0 nosso) no quadro 1 e quando ele aparece, sem cobrir a voz; tapa; estouro audível no celular; silêncio 0,3 s antes de "fêmea"; voz 18-24 dB acima da música. Pico do upload <= -1 dBFS. NUNCA edite aud/*.wav à mão.
4. `python3 kit2d/render2d.py WORK` -> `python3 kit/compose.py WORK` -> `python3 kit/qa_check.py WORK pt` até APROVADO. Extraia em resolução cheia os quadros 0,3 s, um por fala, o do estouro e o último segundo em WORK/qa_quadros/ + folha.jpg e OLHE: alguém flutuando? fundo bate com a fala? objeto como bloco? Pipo na borda/sob a legenda? português?
5. WORK/upload.mp4 (720x1280, até 3,8 MB) e WORK/meta.json completo no formato de fila/2026-11-29_C/meta.json, mais: "melhoria_aplicada" e "vs_anterior" (do roteiro.json), "abaixo_do_qa": false.
   - titulo (<= 50): "Pernilongo no ouvido: o zumbido é uma cantada 🦟"
   - descricao 2-4 frases: o zumbido é a asa batendo centenas de vezes por segundo; macho e fêmea afinam o tom até um harmônico em comum (Cator et al., Science, 2009); só a fêmea pica, porque precisa de sangue para os ovos, e acha a gente pelo gás carbônico da respiração; manda pra quem dá tapa na orelha; + hashtags.
   - hashtags, comentario_fixado, interacao, humor, aposta ("seguro"): do roteiro.json. horario_sugerido "2026-11-30 12:07". tema "por que o pernilongo zune no ouvido (cantada afinada)", emocao "identificação e riso -> 'então é ela'", reconhecivel "quarto à noite, cama, ventilador, chinelo, zumbido", estilo_animacao, versao_pipo, musica, meme, erro_proposital "nenhum", foto_real false, voz, duracao, titulo_en, descricao_en.
6. Apague WORK/frames DEPOIS do último compose. Bilhete curto em WORK/bilhetes/produtor.md (inclua a melhoria do motor e o teste) e 1 lição datada (até 3 linhas) no fim de docs/diretor/cadernos/O2.md. NÃO faça commit nem push.

## Retorno ao Diretor (até 10 linhas)
Caminho do upload.mp4, duração, tamanho, pico dBFS, qa_check, segundo do estouro, melhoria do motor + teste (caminho), caminho da folha de quadros, riscos.
