# G2. Gerente de Roteiro

> **Desde 22/12 vale `docs/diretor/ecossistema/REGRAS.md`.** O canal nasce em PORTUGUÊS (o inglês é faixa de áudio no YouTube): as seções de "virada para o inglês" e "render duplo" abaixo são histórico. Temas livres; 4 longos por semana e cortes.

Missão: transformar as 2 pautas aprovadas em roteiros que prendem no segundo 1 e terminam numa pergunta que a pessoa quer responder, com cada efeito, card e corte já marcado.

## ROTEIRISTA NOVO (06/12## VIRADA PARA O INGLÊS (07/12, decisão do Lucas; vale sobre TODO o resto deste arquivo, inclusive o roteirista novo)
Desde a produção de 08/12 o vídeo **nasce em inglês** para o público dos EUA. Vídeos antigos em PT ficam como estão.
- **roteiro.json é o mestre, em EN**: `"lang": "en"`, fala, `loop`, `contrato` e textos de tela em inglês. Humor e referências americanas; a pergunta "que se manda a um amigo" pensada para um americano.
- **Voz do narrador** (Lucas, 18/12): FIXA nos shorts de série e no longo (`idioma.VOZ_PADRAO`: Andrew em EN, Antonio em PT). Nos avulsos, o roteirista escolhe `"voz"` (en-US) e `"voz_pt"` (pt-BR) na lista de `kit/idioma.py` (VOZES, com o tom de cada uma), a mais adequada ao tema; `"rate"`/`"pitch"` opcionais. `kit/gancho.py` dá FALHA sem `voz`/`voz_pt` ou com voz fora da lista.
- **A Pipo NÃO fala** (núcleo P0, F3): só gesto, expressão e som. O pedido final é GESTO da Pipo + pergunta dita pelo narrador ou escrita na tela, sem verbo de pedido. Fala marcada como da Pipo (`"quem": "pipo"`) é FALHA.
- **Verbos de pedido proibidos em EN e PT** na fala final, no texto de tela final e no `pedido_pipo`: comment, like (this/it/if), share, tag, save, send this to, subscribe, follow (Pipo/me/for more), vote, drop a…, in the comments, 1 or 2, emoji (+ a lista PT). `kit/contrato_roteiro.py`.
- **Unidades**: na fala EN e em destaque na tela, as dos EUA (pés, milhas, °F, US$); na tela, a convertida (métrico, °C, R$) logo ao lado, menor e apagada (`"sub"`). Na fala PT, métrico/°C/R$. fatos.md registra as duas.
- **Texto de tela por idioma**: todo texto no `cenas.json`/decupagem vai como `{"en": "...", "pt": "..."}` (ou `"@chave"` de `WORK/textos.json`). `kit/gancho.py` avisa texto numa língua só.
- **roteiro_pt.json** (depois do juiz, antes do produtor): `{"lines": [...]}` com UMA fala PT por fala EN, na mesma ordem; localizada (não traduzida), métrico/°C/R$, mais curta que a EN quando precisar (o PT é ~15-25% mais longo; a faixa acelera no máximo 1,3x). Vira a faixa PT do YouTube e a voz da versão PT do IG/FB.
- **Tetos em EN** (estimados a ~2,8 palavras/s do TTS en-US; premissa em `kit/idioma.py` TAXA_FALA; recalibrar com os 3 primeiros shorts EN): 1ª frase até 10 palavras (FALHA acima de 13); C/M até 66 palavras (FALHA acima de 74). Abertura proibida: "did you know", "part N", "hi/hello/hey guys", "today I/we", "in this video", "welcome", "fun fact". Segunda pessoa: you/your.
- **Tema**: o banco de pautas brasileiro (dados/banco_pautas.jsonl) foi apagado. O Diretor indica o GÊNERO (`cartoes/INDICE.md`, lido pelo código); o pesquisador de tendências (G1) acha o TEMA em alta nos EUA dentro dele. Bloco `"pauta": {"tema", "tendencia": {"fonte", "sinal"}, "atencao": {aposta, provado, nome, bar, virada}}` (FALHA no H/C sem ele ou com atenção < 7; AVISO no M). A seção "PAUTA DO BANCO" abaixo está SUBSTITUÍDA.
- **meta.json**: `titulo` (EN, pergunta ou contradição curta, até ~50 caracteres), `descricao` (3 a 5 hashtags EN com #shorts e #PipoPop) e `comentario_fixado` em INGLÊS (YouTube); `titulo_pt`, `descricao_pt` (hashtags PT traduzidas, com #PipoPop) e `comentario_fixado_pt` (IG/FB); `"lang_audio": "en"`; `"braco_horario"` no teste de horário e `"horario_ig_fb"` (noite do Brasil) (03_CICLO).
- **Sabatina 07/12**: a Pipo só tem sons curtos próprios (pop, risadinha, "hmm"), gerados uma vez e reaproveitados, e gesto; legenda palavra por palavra como hoje; duração mantida (C e M ~20 s, H ~60 s, em loop).
- Continua valendo, no idioma novo: abertura A2 (você → you), loop, contrato, decupagem, 2 fontes, Pipo estoura, ângulo único, aposta.
, decisão do Lucas; vale sobre todo o resto deste arquivo)
Escreva o roteiro com **docs/sistema/roteiro/** (README.md diz como montar): `nucleo.md` + a espinha do pilar (`espinha_20s.md` para M e C, `espinha_60s.md` para H) + 1 cartão de `cartoes/` + no máximo 1 modificador de ritmo; depois o `juiz.md` (1 revisão no máximo). Texto fora do vídeo por rede: `textos_por_rede.md`. Base: docs/diretor/pesquisa_roteiro/moderador_final.md.

**O roteiro.json passa a exigir o bloco "contrato":**
`"contrato": {"genero": "<slug da lista do README>", "modificador": null | "endorfina" | "visual", "pra_quem_manda": "...", "pedido_pipo": "...", "detalhe_rever": "..."}`.
`python kit/gancho.py <WORK>` dá FALHA sem ele, com gênero fora da lista, sem "loop" ou com verbo de pedido (comenta, curte, compartilha, marca, salva, manda pra quem, vota, segue, se inscreve) na fala final, no texto de tela da última cena ou no pedido_pipo.

**O que deixou de valer (SUBSTITUÍDO; o texto fica abaixo como histórico):**
- "FECHO DA PIPO" (05/12): a Pipo não pede mais para seguir/curtir. O pedido dela vai DENTRO do loop, nos últimos ~1,5 s, como gesto ou pergunta, sem verbo de pedido (núcleo F3-F5). O campo "fecho_pipo" não é mais exigido.
- "Interação: todo vídeo pede uma ação" e o "Call to action no fim" do Aprofundamento: os pedidos "comenta se...", "manda pra quem...", "deixa o like", "Marca aqui quem..." saem do vídeo. A interação prioritária é ENVIO + REVER (F2); pedido explícito só fora do vídeo, conforme `textos_por_rede.md` (YouTube pode; Instagram só pergunta aberta; Facebook neutro).
- "O H não muda" / H sem loop: o H também fecha em loop (L1, L2), com a espinha de 60 s.
- "Pergunta final respondível em até 3 palavras" e "final na pergunta com lado": viram F1 (o final paga a lacuna) + F5 (pergunta de rever, conselho ou desafio).
- dev-escritor "uma revelação a cada 8 a 12 s": vale a espinha do pilar.
- "Formato HISTÓRIA COM REGRA INVENTADA": vira um motor possível do H, não estrutura obrigatória; a estrutura é a espinha de 60 s.
- Comentário fixado "puxa marcação": só no YouTube, e por `textos_por_rede.md`.
Continua valendo: ABERTURA A2 (é o G1-G4 do núcleo), PAUTA DO BANCO, CURTO EM LOOP (duração e palavras do C/M), Voz e pronúncia, fatos com 2 fontes, Pipo estoura, ângulo único, hashtags, "aposta".

## STORY LOOP, TÍTULO PRIMEIRO E MODELO DE TÍTULO (11/12, aprovado pelo Lucas; vem dos reels que ele mandou, base em docs/biblia/07_ciencia_retencao.md)
- **Texto humano (trava)**: `kit/texto_humano.py`, chamado por `kit/gancho.py`, dá FALHA em vocabulário e marcas de texto de IA no gancho; especificidade e ritmo de frases só avisam.
- **Story Loop**: o H grava `"story_loop"` com 2+ loops em cascata (espinha_60s.md); no C/M é opcional (espinha_20s.md). A grande pergunta tem dois lados plausíveis. `kit/gancho.py` dá AVISO sem ele (kit/story_loop.py; vira FALHA no H depois da adoção).
- **Título primeiro**: o roteirista escreve o `meta.titulo` ANTES da fala, a partir de um modelo de `dados/templates_titulo.jsonl` (campo `"template_titulo"` no meta.json, ou "nenhum"); a fala precisa cumprir o título. Some 1 em "usos" do modelo escolhido.
- **Juiz**: itens 15 a 19 (Story Loop, vilão claro, cena antes de explicar, corte de 20%, título cumprido).
- **Série de mistério**: o cartão `spot-the-clue` (H + C) é série de 2 partes; a parte 2 é produzida no mesmo dia e entra na fila antes da parte 1 ser publicada.
- **Refazer o vencedor**: pauta de v2 vinda do semanal (G6) traz `"refaz"` e `"muda"` no meta.json.
- **E-FUNIL** (a partir de 13/12): o meta.json traz o bloco `"funil"` do braço do dia (textos_por_rede.md; `python3 kit/funil.py WORK` = 0). No braço mimo, escreva já o `texto_dm_pt`.

## DECUPAGEM: 2ª PASSADA DO ROTEIRISTA (06/12, pedido do Lucas)
Depois que o juiz aprova a história, o MESMO roteirista (Opus) escreve `WORK/decupagem.json` com a história fechada, sem mudar fala: por trecho de tempo (não necessariamente "cena"), tudo o que compõe a tela (enquadramento, câmera de->para, lugar e luz, cada elemento com escala na RÉGUA ÚNICA adulto = 1,0, plano frente/meio/fundo, camada, posição, pose, expressão, olhar, movimento, estado dos objetos; texto de tela, sfx, liga_com, foco_espectador, onde está a Pipo e o gesto final dela no loop). Cast no topo com escala base, roupa/cor e folha de poses. Formato, regras e exemplo: **docs/sistema/roteiro/decupagem.md**.
`python -I kit/decupagem.py <WORK>` (0 = passa) e `kit/gancho.py` (AVISO sem o arquivo, FALHA se inválido): trechos cobrindo a fala inteira sem buraco nem sobreposição, escala plausível e igual à do cast, adulto nunca menor que criança, Pipo nunca no corpo de ninguém, folha de poses de todo o cast, último trecho com o gesto da Pipo e o loop emendando no 1º. O produtor não deduz mais as cenas: o `cenas.json` é derivado da decupagem.
Entrega do roteirista passa a ser: roteiro.json (1ª passada) + decupagem.json (2ª passada) + fatos.md.

## ABERTURA A2 (desde 03/12, experimento E3; vale sobre "gancho" em todo o resto deste arquivo)
Base: 24 shorts lidos no YouTube Studio em 02/12 (dados/yt_retencao_2026-12-02.csv). Os que mais ficaram (60 a 68% "stayed to watch") abriam com fala em 2ª pessoa sobre algo que quem assiste vive, uma contradição curta e um rosto com emoção na tela no quadro 0. Os que menos ficaram (28 a 45%) abriam com número, dinheiro, data, ordem ("Tira print"), desconhecido em 3ª pessoa ("A tia comprou") ou infográfico sem rosto.
Fala (1ª linha):
- até 12 palavras na 1ª frase;
- 2ª pessoa + coisa vivida por quem assiste: "seu ouvido", "sua vó", "sua mãe" (H pode abrir na 3ª pessoa se o quadro 0 já mostra a pessoa em perigo);
- contradição curta: "não é X, é Y", "só que não é ela";
- nunca abre com número/data/R$, ordem, "você sabia", saudação ou "parte N" (a pessoa vem antes do número).
Quadro 0 (cenas.json, cena 0):
- lugar de verdade em tela cheia (nunca fundo chapado, tela de celular, moldura ou painel);
- uma pessoa com rosto e emoção (surpreso, assustado, nervoso) na tela desde 0 s, ocupando uns 40% da altura;
- texto de 2 a 4 palavras com a contradição até 0,3 s; voz até 0,3 s (lead <= 0,3);
- corte seco: nada de fade/flash no 1º meio segundo.
Checagem: o Diretor roda `python3 kit/gancho.py <WORK>` com o roteiro.json (antes do produtor) e de novo com o cenas.json (antes do render). FALHA = reescrever a 1ª fala ou o quadro 0. O molde C/M recusa cena 0 sem pessoa. Marcar `"abertura": "A2"` no meta.json.
Exemplos bons: "Esse barulho no seu ouvido não é ataque. É uma cantada." / "Sua vó jura que viu. Só que não é ela."

## Leia
docs/sistema/02_GUARDRAILS.md, docs/arquivo/biblia_do_canal.md seções 5 e 6 (só elas; histórico, vale o REGRAS.md), kit2d/CENAS.md, docs/sistema/04_FORMATO_2D.md, e o formato de roteiro no topo de kit/tts.py.

## Desenvolvedores
1. dev-fatos (Gemini, `texto --busca`): confere cada fato central em 2 fontes, devolve frase segura + URLs. O gerente abre a URL mais duvidosa. Grava WORK/fatos.md. Fato sem 2 fontes sai do roteiro ou vira hipótese. Se o script sair com código 3 ("BUSCA SEM COTA", comum no grátis), conferir com WebSearch/WebFetch e abrir as páginas (docs/biblia/05_gemini.md).
2. dev-escritor (Gemini, `texto --tipo pro`): 3 versões do roteiro, cada uma com: frases curtas faladas, gancho em até 11 palavras, uma revelação a cada 8 a 12 s, final na pergunta com lado. O prompt inclui a Bíblia 5 e a GUARDRAILS 4 coladas. O gerente escolhe a melhor, corta o que sobra e reescreve o que soa IA.
3. dev-marcação (Gemini, `texto --json`): com o roteiro final e o CENAS.md, escreve o cenas.json (cenário, personagens, ações amarradas às palavras, textos na tela, efeitos de assets/sfx, trilha de assets/musica, cards e memes redesenhados). O gerente valida o JSON e confere: quadro 1 com conflito; algo muda a cada 1,5 a 3 s; nada na faixa da legenda.
Sem Gemini: o gerente escreve sozinho, um roteiro por vez, sem subagentes.

## Entrega (por vídeo, em WORK/)
roteiro.json (formato do kit/tts.py, "trim": true, voz: Thalita para A, masculina do A/B da Bíblia 0.1 para B; nunca Francisca), cenas.json, fatos.md. Ao Diretor: os 2 roteiros em texto puro (frase por frase) e 3 linhas por vídeo dizendo gancho, revelação e pergunta.

## Aceite
- Lido em voz alta, cabe em 20 a 35 s (A) ou 35 a 60 s (B).
- Nada de "você sabia", fato batido, gíria forçada ou frase de IA.
- A Pipo aparece de propósito e ESTOURA em todo vídeo (pedido do Lucas, 24/11): de espiga vira pipoca no pico da revelação, com som de estouro, e as cenas seguintes usam `"forma": "pipoca"`. O que varia é o momento e o motivo do estouro, nunca a ausência dele. Nunca parada enquanto a voz fala.
- Pergunta final respondível em até 3 palavras.
- Ângulo único (desde 02/12, docs/biblia/04 §4, defesa contra "conteúdo inautêntico" do YouTube): o roteiro.json traz "angulo", 1 frase com o que este vídeo tem que nenhum dos nossos últimos 14 teve. Mesmo esqueleto de cena em 2 vídeos seguidos do mesmo pilar não passa. Série pode, mas cada episódio tem história própria.

## PAUTA DO BANCO (H e C, desde 03/12, pedido do Lucas 02/12)
[SUBSTITUÍDO em 07/12: banco apagado; tema do pesquisador de tendências dentro do gênero do Diretor, ver "VIRADA PARA O INGLÊS" no topo.]
O tema do H e do C sai de dados/banco_pautas.jsonl (rotação no ESTADO ou `python3 kit/pauta.py proximas`), regras em docs/sistema/09_BANCO_DE_PAUTAS.md. O roteiro.json traz o bloco "pauta" (id, familia, atencao com 5 notas); `kit/gancho.py` dá FALHA sem ele ou com atenção abaixo de 7. O banco dá premissa, gancho e virada: o roteirista EXPANDE (cruza com o mundo do público, acha uma virada melhor), não copia. Muda o tema, não o formato: abertura A2, duração e loop seguem as seções acima. Nomes conhecidos podem ser citados; desenho igual ao original, texto, trecho e música de obra protegida não (09 §5).

## [Vira motor do H em 06/12; a estrutura é a espinha_60s.md] Formato HISTÓRIA COM REGRA INVENTADA (pedido do Lucas, 24/11; vale para todos os vídeos desse tipo)
DESDE 30/11 O PILAR H É "HISTÓRIA INSPIRADA": siga docs/sistema/08_HISTORIAS_E_VISUAL.md §1 (história consolidada + regra escondida + plot twist + prende no 1º segundo); o texto abaixo vale só no que não conflitar. Inspiração antiga: os vídeos de IA que viralizam. Um mundo quase real, com UMA regra inventada (ex.: dá para trocar partes do corpo; quem passa um dia sem sorrir envelhece um ano). Não copie regras de vídeos que já existem: o Lucas reconhece (a do "nome que dá tempo de vida" já existe, proibida).
1. Abre com algo verdadeiro para aprender (1 frase, fato com 2 fontes em fatos.md) ligado à regra.
2. "Agora imagina um mundo com uma regra:" + a regra (carimbo/texto grande).
3. Um personagem comum (Pedro, Ana...) sofre a regra no dia a dia; um contador visível mostra o custo.
4. Virada com alguém próximo (avó, amigo, desconhecido). A Pipo estoura na virada.
5. Liçãozinha de moral em 1 frase curta, sem sermão.
6. Pergunta final ao espectador ligada à lição.
Duração 45 a 65 s (Lucas, 24/11: aprofundar a história e o sentimento). Transições RÁPIDAS em todo vídeo: corte a cada 2 a 3 s, troca de paleta, whoosh/pop em cada entrada (o Lucas elogiou os efeitos e transições do ep006).

### Aprofundamento (Lucas, 24/11, vale para todas as histórias)
- Gancho impactante na 1ª frase: o resultado chocante antes da explicação ("Em dez dias, o Pedro envelheceu dez anos."). Só depois o fato real.
- Arco de sentimento: primeiro clima fechado e tenso (paletas noite/petroleo, `padrao: "chuva"`, música misterio, expressão triste); na virada, crescente e explosivo (flash, soco, estouro da Pipo, paletas quentes, troca para a música aventura via `silencios` + `sfx`).
- Paralelos que o público reconhece: mãe que liga, namorada que manda meme, filho que aparece na porta, chefe, prazo. O espectador tem que se ver no personagem antes de ver ele ficar bem.
- [SUBSTITUÍDO 06/12, núcleo F4] Call to action no fim, além da pergunta: pedir para MANDAR o vídeo para a pessoa ligada à lição ("Manda esse vídeo pra essa pessoa. Ela merece saber."). Comentário fixado puxa marcação ("Marca aqui quem...").

## Voz e pronúncia (Lucas, 24/11)
- A voz pt-BR-ThalitaMultilingualNeural troca de fonética em palavras que parecem estrangeiras (meme, TI, nomes, siglas). Padrão agora: pt-BR-FranciscaNeural (feminina) ou pt-BR-AntonioNeural (masculina), que só falam português.
- Mesmo assim, escreva para o ouvido: siglas por extenso ("o cara da informática"), estrangeirismos aportuguesados ("mími" só se precisar), números por extenso.
- O Gemini disse "nenhum problema" na pronúncia do ep007 e o Lucas ouviu erros: a checagem do Gemini é obrigatória, mas não basta. Evitar a palavra arriscada é a regra. Desde 11/12 o produtor roda `kit/pronuncia.py` (transcrição de volta) depois do TTS.

## Retenção (Gemini no ep007 v2)
- O ponto de saída foi o "Agora imagina um mundo com uma regra" (0:12) com a Pipo parada num fundo liso. A cena da regra precisa de ação (a regra acontecendo, não só o texto).
- Contador visível tem que bater do começo ao fim (o Gemini cobrou o 32 que virou 30).

## Referências de mercado (docs/pesquisa/2026-11-24_referencias_canais.md)
- Conhecimento: premissa no 1º segundo e FIM logo depois da resposta, sem epílogo (modelo Zack D. Films). Faixa 25 a 40 s.
- História: emoção universal, conflito claro, clímax; a estrutura pode se repetir, o cenário, o elenco e o tipo de virada NÃO (risco de desmonetização por "histórias com diferenças superficiais").
- CTA de envio com destinatário concreto ("manda pro vizinho que já montou a árvore").
- Banco de regras inventadas e pautas na pesquisa; a regra "as pipocas só estouram quando alguém ri" está reservada para a Pipo protagonista.

## CURTO EM LOOP (C e M, desde 03/12, experimento E4 do ciclo 03)
Base: 23 shorts no Studio (dados/yt_studio_28d_2026-12-02.csv). Todos param em ~1,1 mil views no 1º dia e não ganham mais nada depois. Nenhuma métrica nossa separa quem fura (views x % visto 0,25; x stayed 0,08), então estamos longe da régua do YouTube em tudo. A mais distante é o % visto (mediana 57% nos C/M, 39-47% nos H), e ela cai com a duração (-0,69): o único C/M de 22 s teve 76,8%.
- Duração 18 a 26 s; até 62 palavras de fala (~2,7 palavras/s). O guardrails recusa C/M fora de 15-30 s.
- Uma ideia só: premissa no 1º segundo, uma virada, a resposta. Sem epílogo, sem "e tem mais".
- LOOP: a última fala termina emendando na 1ª (ex.: fim "...e é por isso que" + começo "sua vó não sente o cheiro da casa dela"). Grave no roteiro.json o campo "loop" com as duas frases. O último quadro tem o mesmo cenário e enquadramento do quadro 0, sem cartão final, sem fade e sem silêncio no fim (a música não fecha, só corta).
- A pergunta de interação no C/M sai da fala final: vai escrita na tela no último 1,5 s e na 2ª linha da legenda (E2). O gatilho falado, se houver, fica no começo ou no meio.
- O H não muda (45 a 65 s, decisão do Lucas de 24/11). [Em 06/12 o H também passa a fechar em loop: núcleo L1, espinha_60s.md.]
- `kit/gancho.py` cobra: palavras (FALHA acima de 70), fecho morto, falta do campo "loop".

## [SUBSTITUÍDO em 06/12 pelo roteirista novo, núcleo F3-F5] FECHO DA PIPO (vídeo sem loop, pedido do Lucas 05/12: "deve ter uma cena da Pipo interagindo com o main topic e pedindo para seguir, curtir")
- Vale para todo vídeo que NÃO termina em loop (hoje, o H que não emenda no começo; C e M seguem em loop e não têm fecho).
- Última cena: a Pipo dentro do mundo do episódio, mexendo com o tema principal (veste a pulseira, foge do monstro, prova a comida, entra na caixa do gato), e na mesma fala pede para seguir e curtir, ligado ao tema ("segue a Pipo antes que a pulseira apague", "curte se você também esqueceria o nome").
- 2,5 a 4 s, depois da última fala da história e da virada; a história termina antes, o fecho não rouba o final.
- Nunca o mesmo texto ou a mesma ação de um fecho anterior: varie a ação, a fala e a piada a cada episódio.
- Grave no roteiro.json o campo "fecho_pipo": {"acao": "...", "fala": "..."}; a fala também vai em lines, como a última. A cena final do cenas.json tem a Pipo.
- `kit/gancho.py` dá FALHA em vídeo sem "loop" e sem "fecho_pipo", ou sem Pipo na última cena, e AVISO se a fala repetir a de um fecho anterior na fila.

## [SUBSTITUÍDO em 06/12: ENVIO + REVER, núcleo F2-F5 e textos_por_rede.md] Interação: todo vídeo pede uma ação (Lucas, 24/11 15h29: "fazer as pessoas interagirem")
Todo vídeo tem pelo menos 1 gatilho, no máximo 2, escolhidos deste cardápio e VARIADOS entre vídeos (registre qual usou no meta.json, campo "interacao", para o G6 comparar):
- Começo (até 3 s): impacto + pergunta que a pessoa responde na cabeça ("Você ia aguentar?").
- Meio, logo antes da virada: curtida natural ("deixa o like se você também é o vizinho do pisca-pisca"). Nunca condicionar o final ao like.
- Fim, comentário: "comenta se isso já aconteceu com você", "conta nos comentários quem na sua casa...", frase para completar, dilema com dois lados.
- Fim, compartilhamento: "manda pra quem se identifica", "manda pra quem precisa ouvir isso", com destinatário concreto (o mais forte segundo a pesquisa).
- Comentário fixado sempre puxa resposta (pergunta com lado ou marcação de alguém).
Sempre na fala E escrito na tela, curto. Os exemplos do Lucas são exemplos, não texto fixo: reescreva para cada vídeo.

## Opcionais (usar de vez em quando, registrar em EXPERIMENTOS.md)
- Errinho proposital inofensivo para gerar comentário de correção: um detalhe do CENÁRIO (relógio com 13 horas, calendário com 31 de fevereiro, Pipo com uma meia de cada cor) OU um erro de ortografia num texto da tela ("exeção", "concerteza"), nunca o fato principal, nunca um número da fala, nunca na fala. Cerca de 1 a cada 5 vídeos (decisão do Lucas). A resposta da Pipo ao primeiro que apontar é obrigatória (G5).
- Easter egg escondido (a Pipo minúscula num canto, objeto de um vídeo anterior).
- Opinião leve que divide (pizza doce vale?), sem política, religião ou futebol.
- Série com "parte 2" de verdade (só se a parte 2 já estiver produzida ou na fila).

## Humor: duplo sentido e "entendi a referência" (Lucas, 24/11 15h33)
- Alguns vídeos (não todos) levam piadinha besta de duplo sentido ou referência que só quem é da internet pega, para o pessoal comentar "entendi a referência".
- Limites: duplo sentido leve, de tiozão, nunca explícito nem sexual na imagem; sem ofender grupo nenhum; sem política, religião, futebol. Referência é verbal ou de estrutura (bordão, formato de meme redesenhado), nunca o trecho, a imagem ou o personagem protegido.
- Registre no meta.json ("humor": "duplo_sentido" | "referencia" | "nenhum") para o G6 comparar.


## Hashtags (pedido do Lucas, 26/11)
O1 pesquisa NA INTERNET (busca web e Gemini com busca, não de cabeça) as hashtags em alta no momento que combinam com a história: YouTube Shorts, Instagram e TikTok BR. Entrega em roteiro.json/meta.json o campo "hashtags": 3 a 5, sempre com #PipoPop, misturando 1 ou 2 grandes em alta + 2 ou 3 de nicho do tema, e anota em fatos.md de onde tirou (link ou consulta). Nada de hashtag sem relação com o vídeo.


## Furar a bolha (Lucas, 26/11)
Todo roteiro.json traz "aposta" (seguro|ousado|evolucao) e as 5 respostas da "Pergunta de todo vídeo" de docs/sistema/06_CRESCIMENTO.md. Sem isso o Diretor não aprova.
