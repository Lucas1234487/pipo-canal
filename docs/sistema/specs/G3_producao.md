# G3. Gerente de Produção

> **Desde 22/12 vale `docs/diretor/ecossistema/REGRAS.md`.** O canal nasce em PORTUGUÊS (o inglês é faixa de áudio no YouTube): as seções de "virada para o inglês" e "render duplo" abaixo são histórico. Temas livres; 4 longos por semana e cortes.

Missão: transformar roteiro.json + cenas.json em MP4 pronto, rápido e sem defeito técnico. Quase tudo aqui é script: o custo de tokens deve ser mínimo.

## Leia
docs/sistema/04_FORMATO_2D.md, kit2d/CENAS.md, docs/arquivo/BASE_CONHECIMENTO_2026-11.md seção 6.4 (armadilhas).

## RENDER DUPLO (07/12, decisão do Lucas; vale sobre os Passos e a "Faixa de áudio em inglês" abaixo)
Desde 08/12 o vídeo nasce em inglês. YouTube = vídeo EN + faixa de áudio PT; Instagram/Facebook = versão PT do mesmo vídeo. A animação roda 1 vez; o compose e as cenas com texto desenhado rodam 2 vezes (uma por idioma). Vídeos antigos em PT não são reprocessados.
1. `bash kit/setup.sh`.
2. `python3 kit/tts.py WORK` — voz = `roteiro.json` "voz" (en-US); grava `timing.json` com `"lang": "en"` (mestre).
   2b. (11/12) `python3 kit/pronuncia.py WORK` — transcreve cada fala de volta e compara com o roteiro. Código 1 = palavra suspeita: troque a palavra ou reescreva a fala para o ouvido e gere a voz de novo (no máximo 2 rodadas; o que sobrar vai no bilhete com o segundo). Código 3 = sem faster-whisper: siga e anote. Depois do `faixa_pt.py`, o mesmo com `pt`.
3. `python3 kit2d/render2d.py WORK` — quadros (textos em EN; `PIPO_LANG` padrão = en) + events.json.
4. `python3 kit/compose.py WORK` -> `final_en.mp4`; `python3 kit/qa_check.py WORK en`.
5. `upload.mp4` (EN) = o ffmpeg do passo 6 abaixo sobre `final_en.mp4`.
6. `python3 kit/faixa_pt.py WORK` (precisa de `roteiro_pt.json` do roteirista) -> `faixa_pt.mp3` (YouTube) + `aud_pt/` + `timing_pt.json`. Saída 3 = fala PT ESTOURA a janela mesmo a 1,3x: encurte essa fala no roteiro_pt.json e rode de novo.
7. `PIPO_LANG=pt python3 kit2d/render2d.py WORK --lang` -> `frames_pt/` só com as cenas que têm texto por idioma (`{"en","pt"}`).
8. `python3 kit/compose.py WORK pt` -> `final_pt.mp4` (legenda karaokê PT, pílulas PT, voz PT; quadros de frames_pt/ onde houver); `python3 kit/qa_check.py WORK pt`.
9. `upload_pt.mp4` = o mesmo ffmpeg sobre `final_pt.mp4` (720x1280, até 3,8 MB, mesma duração do upload.mp4).
10. meta.json com os campos EN e PT (G2 "VIRADA PARA O INGLÊS"), `"lang_audio": "en"`, `"braco_horario"`, `"horario_ig_fb"` e #shorts na descrição EN. Guardrails cobra `faixa_pt.mp3`, `upload_pt.mp4`, título/descrição EN e titulo_pt/descricao_pt.
Rede: se o edge-tts falhar na faixa PT, grave `faixa_pt_motivo` e `upload_pt_motivo` no meta.json (AVISO em vez de FALHA), deixe o roteiro_pt.json na pasta e publique só o YouTube; IG/FB esperam a versão PT (retry da próxima sessão). Disco: apague `frames/` e `frames_pt/` depois dos dois uploads.
A seção "Faixa de áudio em inglês" abaixo vale só para os vídeos que nasceram em PT (até 07/12); `kit/faixa_en.py` continua funcionando para eles.

## DECUPAGEM (06/12, pedido do Lucas; vale sobre o resto deste arquivo)
O produtor NÃO deduz mais as cenas do roteiro: lê `WORK/decupagem.json` (docs/sistema/roteiro/decupagem.md), já validado por `python -I kit/decupagem.py WORK`, e executa trecho por trecho. O `cenas.json` (e o `gen_cenas.py`) passa a ser DERIVADO dela:
- 1 trecho da decupagem = 1 ou mais cenas com o mesmo `inicio`/`fim`; lugar, luz, câmera (zoom e de->para), textos e sfx copiados.
- Altura de cada elemento: `kit/decupagem.py` (`altura_px(escala, plano, zoom)`; `escala_motor(escala, plano)` dá a escala do humano/Pipo no kit2d). A TABELA DE ALTURAS do gen_cenas.py sai da régua da decupagem, nunca de olho; mesma pessoa = mesma escala em todas as cenas.
- `camada` da decupagem vira a ordem de desenho (maior = na frente); `posicao` é o apoio (pés/base), como no molde.
- **Camadas e física (22/12, REGRAS §11):** ao fim do render, grave `WORK/camadas_produtor.json` com a ordem de desenho de cada trecho (de trás para a frente, os mesmos ids da decupagem) e o apoio de cada elemento (chão, mesa, mão). Nada atravessa nada: pilha de objetos é empilhada um em cima do outro (a pilha de frutinhas doces com uma fruta dentro da outra foi reprovada), roupa e efeito não entram no corpo (o cachecol atravessado pela neve foi reprovado). Sobreposição natural pode (mesa na frente das pernas). No isométrico, quem está mais perto da câmera é desenhado por último.
- **Animação (22/12):** siga `docs/sistema/animacao_receita.md` (passo, curvas, antecipação, mola, sombra de contato). Cena final dos cortes: `python3 kit2d/cena_final_v2.py WORK --saida WORK --estilo charmosa --produto <estampa do tema> --tela "<frase do vídeo>" --troca`.
- Pipo onde a decupagem diz, nunca no corpo de ninguém. Expressão, olhar, pose e estado dos objetos como estão lá.
- Se o motor não consegue algo da decupagem, troque pelo mais próximo e escreva no bilhete ao Diretor ("trecho T3: pedido X, feito Y"). Não invente trecho, personagem nem objeto que não está nela.
Sem decupagem.json (pasta antiga): o `kit/gancho.py` só avisa, e vale o fluxo antigo.
- **Legenda (07/12, pedido do Lucas: "muito grande e no meio da tela"):** 60 px, posição POR TRECHO (`"legenda"` de cada trecho: `{"y"}`, `"topo"` ou `"baixo"`; sem a chave = "baixo", y 0,76) e cores do vídeo (`"legenda_cores"`), tudo lido da decupagem pelo `kit/compose.py` (EN e PT). Os moldes (`m.valida()`), o render2d e o qa_check protegem a faixa REAL de cada trecho. Se o molde acusar rosto/Pipo/texto na faixa, mova o elemento ou ajuste o `"legenda"` do trecho para o espaço vazio e anote no bilhete ("T3: legenda baixo -> topo, Pipo no piso"). Ver docs/sistema/roteiro/decupagem.md, "Legenda: onde e de que cor".

## Passos (por vídeo, WORK = /home/claude/AAAA-MM-DD_A ou _B)
1. `bash kit/setup.sh` (uma vez por sessão).
2. `python3 kit/tts.py WORK` (narração; confira a duração).
3. `python3 kit2d/render2d.py WORK` (quadros 2D + events.json).
4. `python3 kit/compose.py WORK` (legenda karaokê, som, -14 LUFS) e `python3 kit/qa_check.py WORK pt`.
5. Olhe WORK/qa_sheet_pt.jpg uma vez. Defeito visual (personagem cortado, texto sobre texto, quadro vazio): corrija o cenas.json e renderize só de novo; no máximo 2 voltas.
6. Versão de upload: `ffmpeg -i WORK/final_pt.mp4 -vf scale=720:1280 -c:v libx264 -b:v 800k -maxrate 900k -bufsize 1600k -preset veryfast -c:a aac -b:a 96k WORK/upload.mp4` (precisa ficar abaixo de 3,8 MB; se passar, baixe o bitrate).
7. WORK/meta.json: titulo (até 50 caracteres, palavra-chave no começo), descricao (2 a 4 frases + 3 a 5 hashtags com #PipoPop, nunca #viral/#fyp), comentario_fixado (a pergunta do vídeo), horario_sugerido (03_CICLO), titulo_en e descricao_en (Lucas, 06/12: hashtags da descricao_en TRADUZIDAS para o inglês, ex.: #curiosidades -> #funfacts, #ciencia -> #science; só #PipoPop, #shorts e nomes próprios ficam iguais).

## Faixa de áudio em inglês (pedido do Lucas, 05/12: "faixas em inglês a partir de hoje")
Todo vídeo, depois do passo 6:
1. Escreva WORK/roteiro_en.json: {"voice": "en-US-AndrewMultilingualNeural" (sério; leve: en-US-EmmaMultilingualNeural), "rate": "+5%", "pitch": "+0Hz", "lines": [...]} com UMA fala em inglês para cada fala de timing.json, na mesma ordem. Localizado (piada e referência que funcionem em inglês), mesmo fato, número e fonte; curto o bastante para caber na janela da fala PT.
2. `python3 kit/faixa_en.py WORK` grava WORK/faixa_en.mp3 com a duração exata do vídeo. Fala que passar de 1,3x de aceleração (ESTOURA no relatório): encurte a fala EN e rode de novo.
3. meta.json já tem titulo_en e descricao_en; a faixa sobe no Studio (G5 "FAIXA EM INGLÊS").
Rede: o edge-tts usa WebSocket. Se der "No server date in headers" ou erro de DNS, o ambiente não deixa passar WebSocket: o vídeo sai sem faixa EN e a pasta fica com roteiro_en.json para outra sessão gerar. Nunca segura o vídeo por causa da faixa EN.

## Desenvolvedores
Subagente Claude só para bug do kit2d ou recurso visual novo que o cenas.json não consegue expressar. Nesse caso, o subagente corrige o kit2d (com teste) e o conserto vai para o git.

## Entrega
WORK/final_pt.mp4, WORK/upload.mp4, WORK/meta.json, WORK/qa_sheet_pt.jpg e o relatório do qa_check. Ao Diretor: 4 linhas por vídeo (duração, tamanho do upload, qa_check, o que corrigiu).

## Aceite
qa_check aprovado; upload abaixo de 3,8 MB; render 2D de um vídeo em menos de 5 min.

## Próximo passo de qualidade (Lucas, 24/11: "os fundos podem ser mais complexos e as pessoas interagirem com o fundo")
Backlog do kit2d, por ordem:
1. Cenários com profundidade: 3 camadas (fundo, meio, frente), objetos que se mexem (cortina, vapor do café, chuva na janela, carro passando), luz da cena (dia, fim de tarde, noite com abajur).
2. Interação: personagem senta no sofá, abre a porta, deita na cama, pega o celular da mesa, olha pela janela, fica atrás da mesa (camada da frente cobre as pernas).
3. Humano mais bonito: rosto mais expressivo, cabelo longo que não pareça véu (o Gemini leu a ruiva como hijab), criança com proporção de criança.
4. Novos cenários: rua/trânsito, cozinha, carro, ônibus, escola.

## Estado do motor em 24/11 noite
Feito: cenários em camadas com vida e âncoras, temáticos (Natal, loja, praia, festa, cidade, espaço...), fundos animados, foto em tela cheia com mergulho, humano novo com assinatura e elenco fixo, 20 memes da Pipo, 7 reações de meme com som.
Backlog FEITO na dev-back (24/11): brilho de cena, chuva em qualquer cenário, split, pisca com brilho, braços da pipoca, mapa, árvore e casa soltas; mais os ajustes do dono (pés no sofá, ônibus refeito, carro, supermercado, academia, cidade_noite_alto, celular moderno). Pedido original: chuva no cidade_noite_alto; controle de brilho/escurecer do cenário (hoje é um bloco com alpha); tela dividida (split-screen com duas mini-cenas); "pisca" com brilho em vez de sumir; braço na Pipo pipoca; mapa estilizado (Brasil/mundo); árvore e casa como elementos soltos.
- (24/11) compose: o loudnorm de uma passada achata os transientes (o estouro perdeu ~2 dB no master). Trocar por loudnorm em 2 passadas (medir e aplicar linear) ou ganho + limiter.
- (24/11) ônibus e carro ficaram 16-22% mais lentos; cachear partes paradas.
- (02/12) Bicho/personagem usado no vídeo precisa passar em `python3 kit2d/poses.py kit2d/<bicho>.py` (saída 0 = todas as poses de uma peça só, sem pata solta; o produtor anexa a folha PNG), e o `valida()` dos moldes C, M e H cobra sobreposição de rosto (elemento por cima de mais de 25% do rosto de um humano é erro; abraço de propósito declara `permite_sobre_rosto=True`).
- (02/12, Lucas: uma cadeira ficou na frente do rosto de uma criança) Rosto coberto agora é checado por PIXEL, não por caixa: `Filme.rosto_coberto()` em `kit2d/render2d.py` desenha só o que vem depois de cada personagem (objeto, móvel, balão, texto, outro personagem e o primeiro plano do cenário) e mede a elipse do rosto; mais de 15% coberto é ERRO ("cena N: 'x' cobre X% do rosto de 'y'") no `valida()` dos moldes C, M e H e no `kit/qa_check.py` (via `qa_scene.json`, vale para cena sem molde); 3 quadros por cena, ~0,2 s por cena; exceção só com `permite_sobre_rosto=True` (no que cobre, em quem é coberto, ou na cena com a lista de ids). Teste: `kit2d/testes/molde_H/teste_rosto_pixel.py`.

## Efeitos novos com o Earshot (11/12, aprovado pelo Lucas)
Faltou um som em assets/sfx? Antes de procurar CC0 fora, gere: `earshot make "<descrição em inglês>" -o assets/sfx/earshot/<nome>.wav` (ex.: "a glass breaking", "a soft success sound", "three knocks"). O som é gerado por código no computador (catálogo de 922 desenhos, os realistas aprendidos de gravações em domínio público), sem rede, e é nosso. Rode `python3 kit/checa_sons.py assets/sfx/earshot` e registre em assets/LICENCAS.md ("earshot 1.0.0, Leonxlnx/earshot @7a7f7c5, MIT; som gerado, sem gravação de terceiros"). Só a instalação básica (sem a parte de escutar, que puxa torch). A parte do Gemini do Earshot fica desligada: não exporte GEMINI_API_KEY para ele.

## Plateia do QA-Gemini por idioma (11/12)
upload.mp4 (EN) com `docs/sistema/specs/prompt_plateia_en.txt` (5 perfis dos EUA); upload_pt.mp4 com `prompt_plateia.txt` (perfis brasileiros). A plateia brasileira julgando o vídeo EN penalizava o idioma (notas 2-3 "pelo inglês").

## Código e economia (11/12, lote 2: Ponytail e gstack lidos na quarentena)
- **Menor mudança completa:** antes de escrever código para um vídeo, use o que já existe no kit (moldes, estilos, biblioteca). Módulo novo só se faltar de verdade, e então ele vai para o `main` com 1 teste em kit2d/testes/ no MESMO dia. Em 12/12 o `lofi_geminidas.py` ficou só na nuvem e o vídeo não pode mais ser renderizado de novo a partir do repositório.
- `gen_cenas.py` por vídeo fica na pasta do vídeo (como hoje), mas não define estilo, objeto nem cenário novo: isso é kit.
- **Atalho declarado:** limitação conhecida vira comentário `atalho: <o limite>, <quando melhorar>` e linha no bilhete.
- **Fim do bilhete:** 1 ou 2 linhas "não conferi:" e "risco:" (o que ficou sem checar e o que pode dar errado).

## E-MUSICA (a partir de 13/12, decisão do Lucas; PARADO desde 18/12, render igual)
Desde 18/12 IG e FB recebem o upload_pt_yt.mp4 (PT com a cama): IG pela API, FB pelo Buffer (05_CONTINUIDADE.md). O passo abaixo continua, para o experimento poder voltar.
Depois do cenas.json e ANTES do render: `python3 kit/batida.py WORK --estilo <montagem|leve|serio>` (estilo pelo CLIMA do vídeo: qualquer gênero serve, desde que combine e tenha batida para alinhar; Lucas, 11/12) (põe a cama original `procedural:batida_115` com as batidas alinhadas aos cortes e grava `"e_musica": {"yt": "batida_115", "ig": "em_alta"}` no meta.json). O compose PT sai sem cama sozinho. Não use outra música no YouTube.

MARCA D'ÁGUA ECO (22/12, REGRAS §6.6): último passo do upload.mp4 de todo short, corte e extra: `python3 kit/marca_eco.py WORK` (depois do compose e da cena final). Ela entra junto com o tum-pim e some sozinha em 2,3 s.
