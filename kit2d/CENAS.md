# cenas.json: como escrever um vídeo 2D do PipoPop

Você escreve só este arquivo. O motor desenha tudo, amarra cada ação a uma palavra da narração e grava o som.

```
python3 kit/tts.py WORK                   # narração + WORK/timing.json (já pronto? pule)
python3 kit2d/render2d.py WORK --previa   # folha WORK/previa.jpg, 1 quadro a cada 1,5 s (2 s de espera). Itere aqui.
python3 kit2d/render2d.py WORK --quadros 1,90,300   # quadros soltos em WORK/prev/
python3 kit2d/render2d.py WORK            # todos os quadros + events.json + qa_scene.json (~35 s para 22 s de vídeo)
python3 kit/compose.py WORK               # legenda, som, -14 LUFS -> WORK/final_pt.mp4
python3 kit/qa_check.py WORK pt           # revisão; olhe WORK/qa_sheet_pt.jpg com os seus olhos
```

## 1. Regras de ouro
- A tela é 1080x1920. Posição `x`, `y` vai de 0 a 1 (0,5 = centro). É o CENTRO do elemento.
- A legenda (07/12: 60 px, posição POR TRECHO) fica onde a `decupagem.json` manda (`"legenda": {"y"}`, `"topo"` = 0,23, `"baixo"` = 0,76; sem a chave, "baixo": faixa 0,72-0,80). Nada com texto ou rosto na faixa do trecho. Formato e regras: docs/sistema/roteiro/decupagem.md, "Legenda: onde e de que cor"; a faixa sai de `kit/legenda.py` (`faixa_do_trecho(decupagem, t)`).
  Com a Pipo no piso (pés em y ~0,90+) o "baixo" cobre o rosto dela: peça ao roteirista outra posição para o trecho (ex.: M de balcão, y 0,45 com motivo).
- Margens: `x` entre 0,08 e 0,92 para textos. O render avisa (QA) se algo invadir a legenda ou sair da zona segura.
- Algo muda a cada 1,5 a 3 s. Quadro 1 já mostra o conflito, sem depender do som.
- Ordem dos elementos = ordem de desenho (o último fica na frente).

## 2. Tempo: `"em"` é uma palavra da narração
- `"em": "sessenta"`: no início da palavra (acentos e maiúsculas não importam).
- A busca começa no início da cena: a mesma palavra mais adiante é achada sozinha.
- `"sessenta#2"`: a 2ª vez que a palavra aparece no vídeo inteiro.
- `"linha3"`: início da linha 3 do roteiro (começa em 0).
- Número: segundos (`"em": 1.5`). `"depois": 0.2` atrasa a ação.
- Duração: `"dur": 0.5` (segundos) ou `"ate": "horas"` (até o FIM dessa palavra).
- Palavra que não existe na narração dá erro com a lista de palavras válidas.

## 3. Estrutura
```json
{
 "paleta": "tomate",
 "musica": "percussao",
 "cenas": [
  {"em": 0, "cenario": "chapado", "paleta": "uva", "padrao": "raios",
   "elementos": [ {"id": "cal", "tipo": "calendario", "x": 0.5, "y": 0.25, "acoes": [ ... ]} ],
   "acoes": [ {"em": "dias", "faz": "soco"} ]}
 ]
}
```
Topo: `paleta` (padrão), `musica` (apelido ou caminho em assets/musica), `musica_inicio` (s), `whoosh_nos_cortes` (true/false/apelido),
`volume_whoosh` (0,22), `silencios` ([[a, b]] em segundos: tira a música), `sfx` (extras: [["assets/sfx/...", t, volume]]), `cauda` (0,6 s).

Cena: `em` (corte; a 1ª é sempre 0), `cenario`, `paleta`, `padrao` (no chapado/celular), `zoom` (1,0), `deriva` (aproximação lenta automática, 0,025; 0 desliga),
`elementos`, `acoes` (de câmera). Cada cena nova começa do zero: elementos não passam de uma cena para outra.
Opcionais da cena: `transicao` (seção 4.2), `energia`/`calma` (fundos animados), `fundo_foto` (seção 4.3),
`brilho` (0 a 2, padrão 1: escurece/clareia cenário e personagens; textos e cartões não mudam; anime com a ação de câmera `brilho`),
`chuva` (true: chuva caindo em qualquer cenário, por cima do fundo e atrás dos personagens; nos cenários internos com janela vira gotas no vidro,
`"chuva": "tela"` força a chuva na tela toda) e `chuva_forca` (0 a 2, padrão 1).

## 4. Cardápio
Paletas: tomate, mostarda, petroleo, uva, menta, cobalto, noite, rosa, laranja (troque a cada cena: dá ritmo).

Cenários simples: `chapado` (cor + padrão: raios, bolinhas, listras, chuva, nada) · `celular` (tela gigante; `hora`, `cor_tela`).

### Cenários em camadas (kit2d/cenarios2.py)
Fundo condizente com a história e com vida própria (algo sempre se mexe, sem roubar a cena). Três camadas: fundo, meio e FRENTE.
A frente (mesa, balcão, painel, encosto do banco, cerca...) é desenhada DEPOIS dos personagens: esconde as pernas de quem está atrás.
`pipo`, `humano`, `bicho` e `porta` ficam atrás da frente; textos, cartões, setas etc. ficam por cima dela. Mude com `"camada": "meio"` ou `"topo"`.

Opções da cena: `luz` (dia, tarde, noite: noite = abajur/lâmpadas com halo quente e janela escura com lua; tarde = laranja com raio de sol; os personagens pegam só um pouco da cor e não perdem contraste) ·
`ceu` (só o céu das janelas) · `vida`: false (congela as animações) · `chuva`: true (gotas escorrendo na janela nos internos; chuva caindo nos externos e no chapado) · `frente`: false (sem camada da frente).

| cenário | o que tem (vida) | âncoras |
|---|---|---|
| sala | janela com cortina balançando, nuvens, pássaro, carrinho ao longe, ventilador de teto, relógio, porta, luminária; `cor_sofa`. Sentado no sofá: só os braços do sofá ficam na frente, pernas e pés aparecem | sofa_assento, sofa_esq, sofa_dir, porta, janela, quadro, relogio, chao |
| escritorio | persiana, mural de post-its, monitor com texto rolando, café com vapor, luminária, relógio (mesa na frente) | cadeira, em_pe, mesa, monitor, janela, quadro, relogio |
| quarto | janela (noite por padrão), cama, criado-mudo com abajur, ventilador, pôster | cama, em_pe, janela, abajur, poster |
| cozinha | geladeira com ímãs, janela com cortininha, panela com vapor, utensílios balançando (balcão na frente) | balcao, geladeira, fogao, pia, janela, relogio |
| rua | prédios, loja com toldo, semáforo trocando (`sinal` fixa: verde, amarelo, vermelho), poste, carro passando na frente | calcada, calcada_esq, calcada_dir, loja, semaforo, poste, ceu |
| onibus | ônibus urbano visto da frente para o fundo: corredor, bancos azuis com gente, barras amarelas, catraca girando com cobrador de boné, gente em pé segurando a barra, cidade passando nas janelas, carro vindo no vidro de trás, botão PARE (encosto azul da frente) | banco, banco_dir, em_pe, janela, pare |
| escola | lousa (`lousa`: "texto\nde giz"), relógio, carteiras (carteira na frente) | carteira, professor, lousa, relogio |
| carro | de frente para quem está dentro: rua com placas (CENTRO, 60, PARE) passando no vidro de trás, cheirinho e milhinho de miçangas no retrovisor, rádio e saídas de ar, volante com as mãos de quem dirige. `vista`: "motorista" = rua vindo no para-brisa com placas, mãos no volante, mostradores. `maos`: false tira as mãos; `pele`, `manga_cor` | motorista, carona, para_brisa, retrovisor, radio |
| casa_natal_fora | fachada à noite (padrão), pisca-pisca correndo, árvore acesa na janela, vizinho com MUITO mais luz, estrelas, cerca com luzinhas na frente | quintal, quintal_esq, quintal_dir, porta, janela, vizinho, ceu |
| sala_natal | árvore piscando, presentes, festão, ventilador de teto e de pé (calor), mesa da ceia com peru soltando vapor na frente | mesa, arvore, presentes, ceia, centro, janela |
| loja | vitrine com gente passando, araras, placas piscando (`placa` "-50%", `placa2` "PROMO"), balcão com caixa na frente | caixa, centro, vitrine, placa, placa2 |
| supermercado | corredor em perspectiva, produtos com rótulos inventados (Milho Pipo, Café Sem Sono, Leite da Vaca Feliz, Pipoca Pipo com a carinha dela...), etiquetas de preço, cartazes OFERTA! e LEVE 3 PAGUE 2 balançando, placa de preço (`preco`), alguém cruzando no fundo, carrinho na frente | carrinho, corredor, placa, fundo |
| praia | ondas, espuma indo e voltando, sol girando, barquinho, gaivota, guarda-sol; cadeira de praia na frente se alguém senta | areia, areia_dir, cadeira, guarda_sol, mar, ceu |
| festa | bandeirinhas, balões, globo e feixes de luz coloridos girando, velas, confete caindo na frente (noite por padrão) | centro, esq, bolo, globo |
| cidade_noite_alto | cidade vista do alto: serra e lua, rio com reflexos e ponte iluminada, avenidas com faróis (brancos vindo, vermelhos indo), prédios variados com antena piscando, janelas acendendo, letreiros de neon | ceu, cidade, lua |
| espaco_terra | Terra à noite girando com luzes das cidades piscando, atmosfera, satélite passando | espaco, terra, satelite, flutuando |
| hospital | monitor cardíaco com traçado correndo e bipe, soro pingando, persiana, leito | leito, medico, monitor, janela |
| academia | teto com 3 fluorescentes acesas (a do meio pisca às vezes; continuam acesas com `luz` noite), parede viva com faixas diagonais e logo PIPO FIT (`logo`), placa SEM DOR SEM GANHO (`cartaz`, aceita \n), espelho com gente malhando refletida, rack de agachamento vermelho com alguém agachando (sobe e desce, anilhas coloridas na barra) e toalha pendurada, bebedouro com galão borbulhando, suporte de halteres coloridos com caixinha de som pulsando e soltando notas, piso de borracha preto com granulado colorido, esteira na frente (km subindo) | esteira, halteres, espelho, cartaz, logo, rack, bebedouro, som |
| restaurante | luminárias balançando, cardápio (`cardapio`), garçom passando ao fundo, pratos com vapor e toalha xadrez na frente | mesa, mesa_dir, garcom, cardapio |

Âncoras: em qualquer elemento, `"ancora": "sofa_assento"` no lugar de `x`, `y` (com `dx`, `dy` opcionais, em fração da tela).
Assento: o quadril do personagem vai no assento e a frente cobre as pernas. Chão: os pés no chão. As outras são pontos (o centro do elemento vai ali).
Personagem sem `escala` ganha a escala certa da âncora. `move` também aceita âncora: `{"faz": "move", "para": "porta"}`.
Âncora errada dá erro com a lista das âncoras do cenário.

Porta que abre: `{"id": "pt", "tipo": "porta", "ancora": "porta", "acoes": [{"em": "toc", "faz": "muda", "prop": "abre", "para": 1, "dur": 0.5, "som": "porta"}]}`
e, DEPOIS dela na lista, o humano com `"ancora": "porta"` e `{"faz": "entra", "jeito": "aparece"}`: ele aparece no vão e o batente fica na frente dele.
A porta também funciona no chapado (`largura`, `altura`, `cor`, `dentro` = cor da luz do outro lado).
Cenários: `chapado` (cor + padrão: os animados da seção 4.2 ou os antigos raios, bolinhas, listras, chuva, nada) · `sala` (sofá; `cor_sofa`) · `escritorio` · `quarto` · `celular` (tela gigante de smartphone moderno genérico, sem logo: bordas finas, ilha no topo, barrinha embaixo; `hora`, `cor_tela`).

Elementos (`tipo`) e as propriedades que aceitam (todas podem mudar com `muda`):
| tipo | para que | propriedades |
|---|---|---|
| pipo | a Pipo (espiga cansada, sobrancelha levantada) | `segura`: "celular"; `aponta_para` [dx, dy] (um braço aponta com o dedo) ou `pose`: "apontando"; `olhar`: camera, celular, esq, dir, cima, baixo; `sobrancelha` 0 a 1,2; `palpebra` (0,42 cansada; 0 aberta); `boca`: reta, o, sorriso, sorriso_torto, triste; `forma`: "pipoca" (já estourada; também segura e aponta) |
| humano | pessoa (cartoon editorial, kit2d/humano2.py; detalhes na seção 4.1) | `preset` (elenco fixo, seção 4.2), `idade`, `corpo`, `cabelo`, `cabelo_cor`, `barba`, `pele`, `roupa`, `calca`, `sapato`, `manga`, `expressao`, `olhar`, `pose`, `aponta_para`, `segura`: "celular", `assento`, traços (4.2) e acessórios `oculos`, `bone`, `mochila`, `avental`, `gravata`, `fone` |
| celular | smartphone moderno na mão (genérico, sem logo) | `tela`: feed (rolando), boca (come coisas), texto; `linhas` (tela texto); `cor_tela`; `cor_corpo`; `dedao`: true (polegar rolando) |
| calendario | folhinha do mês | `titulo`, `comidos` (quantos dias viraram buraco), `cor` |
| fluxo | folhinhas voando de A para B | `de`, `para`: id de elemento ou [x, y]; `ritmo` (por s), `vida` (s), `adianta` (s já em voo no 1º quadro), `cor` |
| relogio | despertador | `horas` (fatia colorida 0 a 12), `giro` (voltas/s dos ponteiros), `cor` |
| contador | número grande | `valor`, `prefixo`, `sufixo`, `casas`, `tam`, `cor`, `fundo` (true) |
| barra | barra que cresce para cima; `y` = BASE | `valor`, `max`, `altura` (px), `largura`, `pilha` [{valor, cor, rotulo}], `total` (texto no topo), `nome` (embaixo), `lado_rotulo` |
| texto | título com contorno | `texto` (aceita \n), `tam`, `cor`, `fundo` (#hex vira pílula) |
| comentario | card de comentário SEM curtidas | `nome`, `texto`, `cor_avatar`, `largura` |
| seta | seta desenhada | `vetor` [dx, dy] em px, `curva`, `progresso` 0 a 1, `cor` |
| carimbo | carimbo torto | `texto`, `cor`, `inclina`, `tam` |
| rachadura | tela trincada | `progresso` 0 a 1 |
| bloco | cartão/painel (split, antes e depois) | `largura`, `altura`, `cor`, `texto`, `tam` |
| foto | foto real CC0/domínio público numa polaroide (kit/imagens.py) | `arquivo` (caminho), `largura` (px), `altura`, `legenda`, `credito`, `zoom_lento` |
| meme | formato de meme redesenhado no nosso estilo (seção 4.1) | `formato`, `revela`, `largura`, `altura` (900), `pers`, `pers_a`/`pers_b`, textos do formato |
| split | tela dividida em 2 ou 3 painéis, cada um com a sua mini-cena (seção 4.4) | `paineis`, `direcao` (lado, pilha), `largura` (960), `altura` (900), `meio` ("VS"), `contorno` (16), `tam_rotulo` |
| mapa | mapa estilizado (kit2d/mapa.py, sem precisão cartográfica) | `qual`: brasil, mundo, america_sul; `regioes` (ou `estados`): true pinta as 5 regiões; `destaque`: lista de cidades com ponto brilhando (`"bauru"` ou `{"cidade", "rotulo", "cor", "lado"}` ou `{"lon", "lat", ...}`); `largura`, `cor` (terra), `cor_mar` (false tira), `titulo` |
| arvore_natal | árvore de Natal solta com pisca-pisca correndo e estrela com halo | `altura` (560 px), `luzes` 0 a 1 (anime para acender), `luz`: "noite" (brilho mais forte) |
| bicho | bicho no traço da casa (kit2d/bicho.py; detalhes e exemplo na seção 4.5) | `especie`: pombo, gato, vaca, galinha, cavalo, coelho; `olhos`: lado, frente (gato é sempre frente); `vista`: frente, perfil, cima; `campo` (graus, só em cima), `cego`, `alcance` (620); `olhar`; `expressao`: neutro, desconfiado, julgando, assustado, feliz; `pose`: parado, bicando, agachado, voando (aves); `anda`; `cor`, `cor2` |
| casa | fachada solta (a da casa_natal_fora) | `largura` (520), `altura` (460), `cor` (parede), `telhado`, `luzes` 0 a 1 (o pisca-pisca acende da esquerda para a direita e a janela esquenta), `natal` (false tira pisca-pisca e guirlanda) |

Todo elemento: `id`, `x`, `y`, `escala`, `rot` (graus), `alpha`, `espelha`, `pode_sobrepor` (true = não acusar texto sobreposto), `camada` (meio/topo).
`arvore_natal` e `casa` ficam na camada do meio (como cenário: escurecem com o `brilho`); para deixar acesas no escuro use `"camada": "topo"`.
Cidades do `mapa`: sao_paulo, rio, brasilia, salvador, manaus, belem, fortaleza, recife, porto_alegre, curitiba, belo_horizonte, goiania,
florianopolis, natal, campo_grande, cuiaba, porto_velho, boa_vista, macapa, sao_luis, teresina, joao_pessoa, maceio, aracaju, vitoria, palmas,
rio_branco, campinas, bauru, birigui; mundo: nova_york, los_angeles, cidade_do_mexico, buenos_aires, londres, paris, lisboa, madri, roma, moscou,
cairo, lagos, joanesburgo, dubai, mumbai, pequim, xangai, toquio, seul, sydney, polo_norte. Com `escala` 1 e `y` 0,34 o mapa do Brasil fica entre y 0,08 e 0,60.

### 4.4 Tela dividida (`"tipo": "split"`)
Cada painel é uma mini-cena desenhada inteira (cenário, chuva, elementos com âncoras e ações amarradas às palavras, frente do cenário),
recortada e encolhida para caber no painel, com contorno grosso entre eles.
- Painel: `cenario` (nome de cenário ou de padrão animado, ex. "bokeh"), `paleta`, `elementos`, `rotulo` ("VOCÊ"), `cor_rotulo`, `rotulo_pos` (cima/baixo),
  `foco` [x, y] (ponto da mini-cena que fica no centro do painel, padrão [0,5, 0,42]), `zoom` (1,35 lado a lado; 1,0 empilhado), `brilho`, `chuva` e as opções do cenário.
- `direcao`: "lado" (colunas, padrão) ou "pilha" (linhas). Use `x` 0,5 e `y` 0,34: a caixa (960 x 900) fica entre y 0,10 e 0,58, fora da legenda.
- QA: as caixas dos elementos de dentro saem com id `split/elemento` e os rótulos contam como texto do split.
```json
{"id": "sp", "tipo": "split", "x": 0.5, "y": 0.34, "meio": "VS", "paineis": [
  {"cenario": "sala", "rotulo": "VOCÊ", "brilho": 0.6, "elementos": [{"id": "a", "tipo": "pipo", "ancora": "sofa_assento", "segura": "celular"}]},
  {"cenario": "casa_natal_fora", "rotulo": "VIZINHO", "foco": [0.75, 0.45],
   "elementos": [{"id": "b", "tipo": "humano", "preset": "vizinho_exagerado", "ancora": "quintal_dir", "pose": "comemorando"}]}]}
```

### 4.5 Bichos (`"tipo": "bicho"`, kit2d/bicho.py)
Com `escala` 1 o bicho tem ~420 px de altura (pés em +205 px do centro). Conta como personagem: respira, fica atrás da frente do cenário, aceita âncora de chão/assento
(`"ancora": "calcada"`) e o QA acusa `rosto_na_faixa_legenda` como no humano. Vida própria: pisca, respira, mexe rabo e orelha; com `move` (ou `"anda": true`) anda sozinho e o pombo balança a cabeça.
- `olhos`: "lado" = como é de verdade (de frente, um olho em cada borda da cabeça; de cima, nas laterais) · "frente" = os dois juntos na cara, com sobrancelha: lê como cara de gente.
- `vista`: "frente" (encara a câmera), "perfil" (olha para a direita; `"espelha": true` vira), "cima" (visto do alto, cabeça para cima).
- Em "cima": `campo` (graus; real: pombo 340, cavalo 350, vaca 330, galinha 300, coelho 360; gente ~190) desenha o cone de visão translúcido saindo dos olhos; `cego`: true pinta a zona cega de vermelho.
  Anime com `{"faz": "muda", "prop": "campo", "para": 190, "dur": 1.2}`. `alcance` = raio do cone em px.
- Ações: entra, sai, move (anda), escala, pula, treme, squash, soco, muda, `olha`, `expressao`, `pose`. `voando` só vale para pombo e galinha.
- Custo: ~5 ms por bicho por quadro (o humano custa ~8); o cone soma ~7 ms (desenhado em 1/4 da resolução, em cache).
```json
{"id": "pb", "tipo": "bicho", "especie": "pombo", "vista": "perfil", "olhos": "lado", "ancora": "calcada_esq", "expressao": "desconfiado",
 "acoes": [{"em": "imagine", "faz": "muda", "prop": "olhos", "para": "frente", "som": "pop"},
           {"em": "anda", "faz": "move", "para": "calcada", "dur": 2}]},
{"id": "vc", "tipo": "bicho", "especie": "vaca", "vista": "cima", "x": 0.5, "y": 0.34, "escala": 0.8, "campo": 330, "cego": true,
 "acoes": [{"em": "frente", "faz": "muda", "prop": "campo", "para": 190, "dur": 1.2}]}
```

### 4.6 Dinossauros, cenário Cretáceo e ícones (ep015, 28/11/2026)
- `bicho` ganhou 2 espécies (kit2d/bicho.py, seção DINOSSAUROS; teste em kit2d/testes/dino): `tiranossauro` (olhos sempre "frente"; `abre` 0 a 1 = boca, `ombros` 0 a 1 = dá de ombros com os bracinhos, `pose` "rugindo" / "ombros"; `silhueta`: true = sombra escura com olhos acesos; vistas frente, perfil, cima [2 cones que cruzam num alvo: `campo` = abertura de cada cone, `alcance` = distância do alvo, `mira`: false tira a régua], `cranio` [com lupa] e `pegada`) e `bicodepato` (`olhos` "lado" ou "frente"; `crista`; `suor`; vistas frente, perfil [pose bicando come samambaia], cima [`campo`, `cego`] e `planta` [samambaia solta]).
- Cenário `cretaceo` (cenarios2.py): samambaias e cicas balançando, vulcão fumegando com brasas e cinzas; `luz` dia, tarde ou noite; âncoras chao, chao_esq, chao_dir, vulcao, ceu. Chão em y 940: pés dos bichos em y ~1000 (`y` = (1000 - 205*escala)/1920).
- Elemento `icone` (kit2d/icones.py): `qual` curtir (joinha pulsando), churrasqueira (espeto, chamas, fumaça), macaco (silhueta), arvore (Y de parentesco: `dx`, `dy`, `rotulo`), lupa.
- `espelha: true` agora funciona (antes o elemento sumia): o render preserva o sinal da escala.

### 4.1 Memes (`"tipo": "meme"`, kit2d/memes.py)
Regra do canal: o meme é a ESTRUTURA redesenhada (painéis, rótulos, nossos personagens). Nunca a foto original de meme famoso, nunca pessoa real.
Use `x` 0,5 e `y` 0,335 com `escala` 1: a caixa (900 x 900) fica entre y 0,10 e 0,57, fora da legenda. Textos nunca ficam abaixo de 48 px (quebram linha).
- `revela`: quantos painéis/níveis já apareceram (padrão: todos). Comece em 1 e anime: `{"em": "palavra", "faz": "muda", "prop": "revela", "para": 2}`; cada painel entra com pop.
- `pers`: identidade do personagem (padrão Pipo; ex. `{"tipo": "humano", "cabelo": "coque", "pele": "escura"}`). O formato põe a expressão; `pers_a`/`pers_b` sobrepõem por painel.
- `tam` ajusta o texto principal; `cor_a`, `cor_b`, `cor_cena` trocam as cores dos painéis.

| formato | painéis | textos e opções |
|---|---|---|
| aprova_reprova | 2: recusa com a mão / aponta aprovando | `nao`, `sim` |
| expectativa_realidade | 2: EXPECTATIVA (céu degradê, raios girando, arco-íris, estrelinhas) / REALIDADE (cinza, rachado, faixa torta, chuva, mosca voando). Anime `revela` 1 a 2 com `dur` 0,7 a 1: a REALIDADE despenca de cima, quica, levanta poeira e faz o painel de cima tremer | `foto_a`/`foto_b` (CC0 de kit/imagens.py, polaroide) ou `texto_a`/`texto_b`; sem nada: Pipo feliz / Pipo acabada; `rotulo_a`/`rotulo_b`, `cor_a`, `cor_b` |
| ninguem_eu | 2: "Ninguém:" vazio / "Eu:" + cena | `texto` (o que vem depois de Eu:), `ninguem`, `eu` |
| pov | 2: faixa POV / cena | `texto`, `expr` (choque, feliz, acabado, maroto, nada, nervoso) |
| plot_twist | 2: cena / plot twist. Anime `revela` 1 a 2 com `dur` 0,8 a 1,2: na 1ª metade a tela dá um giro inteiro, na 2ª o carimbo vem da câmera e bate (tremor, rajada branca, estrelas explodindo e girando), a Pipo leva susto com "?!" saltando | `texto` (faixa em cima), `carimbo`, `cor_carimbo`, `expr` (antes do twist) |
| eu_explicando | 2: eu no quadro rabiscado / "eles:" com cara de nada | `texto` (vira "eu explicando X"), `eles`, `eles_pers` (lista de pessoas) |
| cerebro_niveis | 3 ou 4 níveis, cérebro cada vez mais brilhante | `niveis`: lista de textos |
| botoes_dificil | 2: dois botões vermelhos com dedo indeciso / personagem suando | `botao_a`, `botao_b` |
| grafico_mentiroso | 2: gráfico subindo / despenca e fura o chão (ou explode para fora) | `texto` (título), `direcao`: despenca ou explode, `valor` (ex. "-99%") |
| legenda_choque | 1 ou 2: texto gigante tremendo com linhas de impacto / personagem chocado (só com `pers`) | `texto` (vira maiúsculo), `cor_explosao` |

Formatos das trends de out/nov 2026 (pesquisa, fontes e um exemplo de cada em docs/pesquisa/2026-11-24_memes_em_alta.md):
| formato | trend | painéis / animação | textos e opções |
|---|---|---|---|
| carregando | Recharged / "carregando 1% a 100%" | 1; anime `nivel` (0 a 100) com `muda` + `dur`: a bateria enche e a Pipo levanta; no 100 vira pipoca | `texto` (faixa), `nivel`, `vira_pipoca` (false mantém espiga), `cor_cena` |
| estagios | "5 estágios de ser..." | 1 por estágio (3 a 6), a cara da Pipo piora a cada linha | `texto` (vira "N estágios de X") ou `titulo`, `estagios` (lista), `exprs` (lista) |
| retrospectiva | "sinto que não fiz nada esse ano" | 1 por mês (12), o último fica dourado | `texto` (faixa), `meses` (lista curta, 1 ou 2 palavras), `rotulos` (troca JAN..DEZ), `colunas`, `destaque` |
| carta_noel | "Querido Papai Noel, eu visto tamanho..." | 2: carta / resposta à mão circulada, Pipo espiando com lápis | `inicio`, `tamanho`, `cor_cena` |
| soft_launch | soft launch (My Moon My Man, sem o áudio) | 2: cortina com sombra e "?" / cortina sobe: coração com o "amor" + carimbo | `texto` (faixa), `amor`, `carimbo` (OFICIAL) |
| remoendo | "paid me no mind" (ler a mesma mensagem de novo e de novo) | 1 + leituras: balão da mensagem / 4 caras, cada uma com uma ênfase | `de`, `mensagem`, `leituras` (lista), `exprs`, `cor_avatar` |
| vai_vai_vai | "go go go" | 2; anime `revela` de 1 a 2 com `dur`: os VAI brotam um a um e a Pipo treme | `texto` (faixa), `progresso` (0,99), `rotulo` (texto do visor), `grito` (VAI) |
| nao_nao_sim | "não, não, não... SIM!" | 1 por item: carimbo NÃO + cara de recusa; o último é o SIM com festa | `itens` (lista, o último é o SIM), `nao`, `sim`, `cor_sim` |
| nao_julgamos | "a gente escuta e não julga" | 3: roda de conversa / balão da confissão / a plateia reage (um sorri, outro sua) | `titulo`, `confissao`, `reacao` (balãozinho opcional), `ouvintes` (lista de humanos), `reacoes` (expressões) |
| distraida | "getting robbed" (vidrada no celular) | 2; anime `revela` de 1 a 2 com `dur`: a mão entra, agarra o saco e arrasta | `texto` (faixa), `roubado` (etiqueta do saco), `hora` (relógio de parede), `cor_luva` |

```json
{"id": "m", "tipo": "meme", "formato": "aprova_reprova", "x": 0.5, "y": 0.335, "revela": 1,
 "nao": "estudar com antecedência", "sim": "estudar na noite da prova",
 "acoes": [{"em": "linha1", "faz": "entra", "jeito": "pop", "som": "pop"},
           {"em": "noite", "faz": "muda", "prop": "revela", "para": 2, "som": "pop2"}]}
```

### 4.2 Fundos animados e transições (kit2d/fundos.py)
Prefira estes aos antigos (cor chapada e listras). Valem no `chapado` e viram o papel de parede da tela no `celular`.
Todos usam as cores da paleta, se mexem sozinhos e baixam o contraste no centro (onde ficam Pipo e texto).
Na cena: `energia` 0 a 1 (padrão 0,6: velocidade e quantidade) e `calma` 0 a 1 (quanto o centro fica mais liso).

| padrao | o que é | quando usar | extras |
|---|---|---|---|
| gradiente_vivo | 3 cores da paleta girando e respirando, brilhos suaves | neutro, explicação | |
| bokeh | círculos desfocados subindo em 3 profundidades | clima, nostalgia, sonho | |
| formas | confete: triângulos, círculos, zigue-zague, estrelinhas caindo e girando | festa, lista, curiosidade | |
| espiral | espiral hipnótica girando | choque, virada, "o quê?" | `velocidade` (1) |
| halftone | retícula de HQ pulsando em onda | humor, quadrinho | |
| ondas | faixas onduladas com contorno (lava) | transição de assunto, calma | |
| raios_hq | speed lines de HQ pulsando, miolo limpo | impacto, revelação | |
| grade_retro | chão synthwave com grade andando, sol listrado, montanhas | anos 80, tecnologia, "antigamente" | |
| ceu | céu com sol/lua e nuvens em parallax | ao ar livre, tempo, clima | `ceu`: dia, tarde, noite (estrelas cintilando) |
| espaco | estrelas em parallax, nebulosa, planeta com anel, estrela cadente | ciência, "imagine", tamanho das coisas | |
| papel_rasgado | tiras de papel colorido rasgado deslizando | colagem, lista, antes e depois | |
| luzes | pisca-pisca em fios, piscando em sequência | Natal, Ano Novo, festa | |
| cidade | céu noturno + prédios com janelas acesas em parallax | cidade, noite, trabalho | |

`transicao` (na cena que ENTRA): o 1º quadro da cena nova se mistura com o último da anterior.
`wipe_diagonal` (faixa colorida varre na diagonal), `zoom_blur` (a cena velha explode em zoom), `papel` (a cena velha rasga ao meio),
`flash_cor` (flash na cor de destaque), `mergulho` e `emergir` (seção 4.3). `transicao_dur` em s (0,25; mergulho/emergir 0,5).
Use no máximo uma a cada 2 ou 3 cortes: o resto é corte seco (o whoosh já entra sozinho).
```json
{"em": "virou", "cenario": "chapado", "padrao": "espiral", "paleta": "cobalto", "energia": 0.9, "velocidade": 1.4, "transicao": "zoom_blur", "elementos": [...]}
```

### 4.3 Foto real em tela cheia e mergulho no desenho
`fundo_foto` na cena: foto CC0/domínio público (kit/imagens.py) cobrindo a tela, com Ken Burns e parallax de 2 camadas
(atrás desfocada e lenta; na frente nítida, maior, com máscara radial no foco). Vinheta e textura de papel por cima; elementos 2D por cima normalmente.
- `estilo`: real, duotone (2 cores da paleta: casa com o desenho), posterizada (poucas cores + contorno de tinta), pintada (suavizada, cor viva).
- `kb_de` / `kb_para`: [zoom, x, y], x e y = ponto da FOTO (0 a 1) que fica no centro; vai de um ao outro ao longo da cena (padrão [1, 0,5, 0,5] -> [1,18, 0,5, 0,45]).
- `parallax` (true), `vinheta` (0,45). Ponha `"deriva": 0` (o Ken Burns já move a câmera).
- `"transicao": "mergulho"` na cena 2D seguinte: a câmera mergulha num ponto da foto (`mergulho_em` [x, y] da TELA) e a cena nova nasce dali numa íris que abre, com flash.
  `"emergir"` é o inverso (a cena 2D fecha numa íris e a foto se afasta do ponto). Bom para abrir o vídeo: foto real -> mergulho -> nosso mundo.
```json
{"em": 0, "fundo_foto": "WORK/img/foto1.jpg", "estilo": "real", "kb_de": [1.0, 0.45, 0.5], "kb_para": [1.6, 0.47, 0.47], "deriva": 0, "elementos": [...]},
{"em": "cidade", "cenario": "chapado", "padrao": "cidade", "paleta": "noite", "transicao": "mergulho", "mergulho_em": [0.5, 0.45], "elementos": [...]}
```
Custo: os fundos animados somam ~10 a 30 ms por quadro (camadas suaves em 1/4 da resolução, sprites em cache); o render fica até ~1,2x o tempo dos fundos antigos.

Ações de elemento (`"faz"`), sempre com `em`; `som` e `volume` opcionais em qualquer uma:
- `entra` (`jeito`: pop, carimba, desliza_esq, desliza_dir, sobe, desce, cai, aparece). Se o elemento tem `entra`, ele fica invisível antes.
- `sai` (pop, desliza_esq, desliza_dir, some)
- `move` (`para` [x, y]) · `escala` (`para`) · `gira` (`para` graus) · `curva`: suave, rapido, elastico, linear
- `muda` (`prop`, `para`): qualquer propriedade; número anima, texto troca na hora
- `conta` / `cresce` (`para`): anima `valor` (contador, barra)
- `squash` (`forca` 0,2) · `soco` (zoom punch no elemento) · `pula` (`altura`) · `treme` (`dur`, `forca`) · `pisca` (`ritmo`, `dur`; com `"brilho": true` não some:
  ganha halo pulsando atrás, clareia e solta estrelinhas; `cor` do halo) · `mastiga` (celular com tela boca)
- `olha`, `sobrancelha`, `boca`, `palpebra`, `expressao`, `pose` (`para`) · `estoura` (Pipo vira pipoca com partículas)

Ações de câmera (em `acoes` da cena): `soco` (zoom punch, `forca` 0,12) · `treme` · `zoom` (`para`) · `pan` (`para` [x, y] do centro) · `inclina` (graus) · `flash` · `congela` (`dur`: freeze; use no fim)
· `brilho` (`para` 0 a 2, `dur`/`ate`): "as luzes acendendo" = cena com `"brilho": 0.15` e `{"em": "acendeu", "faz": "brilho", "para": 1, "dur": 0.6}`.
Cuidado: zoom e pan empurram o que está embaixo para a faixa da legenda. Prefira `soco` no elemento.

Sons (`som`): pop, pop2, pop3, pops, estouro, whoosh, slide, impacto, impacto2, vidro, queda, metal, madeira, carimbo, tique, porta, passos, mastiga, mastiga2, arroto, ooh, fofo, coracao.
Sons de meme (assets/sfx/memes/, mesmo volume entre si): boom ("vine boom"), disco (arranhão de disco), violino_triste, badumtss, palhaco (buzina),
riser (suspense 1,6 s), dundun ("dun dun dunnn"), ohh (plateia), risada (plateia), grilo, certo (ding), errado (buzzer), dinheiro (ching),
glitch, gongo, apito_sobe, apito_desce, boing, fa e fa2 (o "FAAH" com eco, nosso; fa = voz grave, fa2 = voz aguda). Use `volume` 0,6 a 0,9.
Músicas: percussao, misterio, viagem, aventura. Tudo CC0 (assets/LICENCAS.md). Não use arquivo de fora de assets/.

### 4.1 Humano em detalhe
- `idade`: adulto (padrão), crianca (cabeça bem maior, corpo curto), idoso (leve corcunda, rugas, cabelo grisalho e óculos por padrão; `"oculos": false` tira).
- `corpo`: magro, medio (padrão), forte, curvilineo (feminino de cartoon: ombro delicado, cintura fina, quadril marcado, coxas afinando; mãos passam por fora do quadril).
- `cabelo`: curto, longo (franja e mechas com pontas), coque, cacheado, black_power, careca, rabo_de_cavalo, trancas. `barba`: true (cheia), "bigode", "cavanhaque".
- `cabelo_cor`: preto, castanho, loiro, ruivo, grisalho, branco, azul, rosa ou "#hex". `pele`: clara, media, morena, escura. `roupa`, `calca`, `sapato`: "#hex". `manga`: curta (padrão) ou longa.
- `expressao`: neutro, feliz, gargalhada, bravo, surpreso, triste, chorando (lágrimas), nervoso (gota de suor), envergonhado (bochecha corada), apaixonado (olhos de coração), cansado,
  charmoso (sorriso de canto, olho brilhando), esforco (dente cerrado, cara de quem levanta peso), ofegante (boca aberta puxando ar, língua de fora). Pisca sozinho. As sobrancelhas mudam suave na troca.
- `pose`: em_pe (padrão), sentado (com banquinho; `"assento": false` para sentar no sofá do cenário), bracos_cruzados, maos_na_cabeca, acenando, apontando (`aponta_para`: [dx, dy], direção na tela), comemorando,
  muque (os dois bíceps para cima), mao_na_cintura (as duas mãos na cintura, cotovelos para fora: pose confiante), correndo (braços balançando), caido (deita no chão com a cabeça para a esquerda e rola: o "cai-cai"; ocupa ~1,6x a largura, deixe espaço à esquerda).
  Troque com `{"em": "palavra", "faz": "pose", "para": "comemorando"}` (ou `muda` com `prop` "pose"): os braços e as pernas giram até a pose nova em 0,38 s.
- `segura`: "celular" (com pose em_pe ou sentado) põe as duas mãos no celular; `"olhar": "celular"` acende a tela no rosto.
- Acessórios: `oculos`, `bone`, `mochila`, `avental`, `gravata`, `fone`, `toalha` (no ombro). Use true ou uma cor ("#hex").
- Roupa feminina elegante (combina com `corpo` curvilineo): `vestido` "#hex" (vestido midi evasê com barra balançando; sentado vira saia nas coxas),
  `cintura_alta`: true (calça de cintura alta numa peça só com a blusa por dentro, bolso e braguilha), `cinto` "#hex", `gola` "canoa" (decote alto de ombro a ombro).
- Medidas (escala 1): pés em y +338 px do centro para todas as idades; rosto do adulto entre -334 e -138; criança e idoso têm o rosto mais baixo; sentado desce o corpo 66 px.
  Com `escala` 0,8 e `y` 0,36 o rosto do adulto fica entre 0,22 e 0,30. Rosto nunca na faixa da legenda do trecho (padrão 0,72-0,80): o QA acusa `rosto_na_faixa_legenda`.
- Exemplo: `{"id": "vo", "tipo": "humano", "x": 0.7, "y": 0.36, "escala": 0.85, "idade": "idoso", "cabelo": "coque", "expressao": "feliz", "pose": "acenando", "avental": true}`


### 4.2 Humano: assinatura, traços peculiares e elenco fixo
Assinatura do canal (todo humano tem, não precisa pedir):
- Bochecha-grão: em cada bochecha, um grãozinho de milho rosado com brilho branco (o mesmo grão do corpo da Pipo).
- Olho com a pálpebra da Pipo: olhos grandes, meio cobertos por uma pálpebra da cor da pele.
- Cabeça de borracha: quando a `expressao` troca, a cabeça estica (surpreso, bravo, nervoso, apaixonado) ou amassa (as outras) e balança por 0,5 s.

Traços (combine à vontade; a piada é o traço, nunca o grupo: nada de raça, etnia, religião, deficiência ou corpo como humilhação):
- `cabeca`: oval (padrão), feijao, pera, quadrada, lua (cara de lua cheia). `queixo`: normal, quadrado, furinho. `pescoco`: curto, normal, longo ou px.
- `nariz`: normal, bolinha, batata, pontudo, adunco, arrebitado. `orelhas`: normal, abano.
- `dentes`: normal, separados, dentuco (aparece até de boca fechada), aparelho, banguela (os outros aparecem com a boca aberta: feliz, gargalhada, bravo).
- `sobrancelha`: "fina", "grossa", "monocelha". `cilios`: true. `sardas`, `olheiras`: true. `pinta`: true, "esq" ou "dir".
- `cabelo` extras: topete, moicano, calvicie (coroa careca com a "ponte" de fios), franja_reta, arrepiado. `barba`: também "bigodao".
- `brilho`: true (aura de galã: estrelinhas e dente que brilha) ou "sutil".
- Roupa: `estampa` (natal, havaiana, listras, xadrez), `manga` "regata", `pochete`, `faixa` (testeira). `oculos_tipo`: redondo, ponta, fundo_de_garrafa (aumenta os olhos), escuro; `oculos_cor`.
- Beleza (para personagem bonito de verdade, não caricato): `olhos` "grandes", `iris` "#hex" (íris colorida), `cilios` "longos" (delineado com gatinho + cílios curvos),
  `sobrancelha` "arqueada" (feita, afina na ponta) ou "marcada" (mais grossa, masculina), `labios` "#hex" (lábio colorido; boca aberta ganha contorno da cor),
  `blush`, `aura` "#hex" (brilho suave atrás da cabeça), `cabelo` "volumoso" (cabelão com volume, franja varrida, brilho e balanço) com `luzes` "#hex" (mechas),
  `cabelo` "ondulado" (topo ondulado com mecha na testa), `cabelo` "sereia" (cabelão até a cintura com ondas largas, franja varrida, anel de brilho e mechas na frente dos ombros balançando),
  `olhos` "marcantes" (amendoados com o canto de fora levantado, íris enorme em degradê com raios e dois brilhos, delineado com gatinho, cílios curvos afinando, sombra suave; `sombra_olho` "#hex" ou false),
  `cabeca` "delicada" (rosto em coração, queixo fino), `nariz` "delicado", `brincos` "gota" (pontinho de ouro com gotinha balançando), `barba` "rala" (por fazer), `jaqueta` "#hex" (blazer aberto; as mangas ficam da cor dela), `colar`, `brincos` ("#hex" = argola, "brilhante").
- Esporte (sem futebol): `corpo` "maromba" (ombrão, cintura fina, bíceps), `bronzeado`, `veia` (na testa, pulsando), `segura` "garrafa" (galão de academia; `garrafa_cor`),
  `cabelo` "raspado", `relogio` "#hex", `numero` (número de peito, ex. "42"), `suor` (gotas voando), `chuteira` (travas no sapato; só no neymaro).
- Cores de cabelo novas: platinado, castanho_escuro, caramelo, dourado, mel (boa para `luzes` em loiro).

Elenco fixo (`"preset": "nome"`; qualquer propriedade no elemento vale por cima; lista em kit2d/elenco.py):
vizinho_exagerado, tia_do_zap, gala, crush, crush_ele, chefe, estagiario, vovo_turbo, crianca_terrivel, tiozao_do_churrasco, nerd, marombeiro (alias: esportista),
maratonista, neymaro, influencer, seu_ze_da_banca.
- gala x crush: o gala é o bonitão CARICATO (topete, brilho exagerado, dente que brilha); crush e crush_ele são bonitos de verdade (olhos com íris, sobrancelha feita, cabelo com brilho, roupa estilosa, aura sutil). Não troque um pelo outro.
- crush (refeita em 25/11/2026, pedido do dono: "loira de olho azul com um corpão"): cabelo sereia dourado com luzes mel, olhos marcantes azuis, rosto delicado, batom,
  corpo curvilineo com blusa vermelha justa de gola canoa, jeans de cintura alta com cinto, sapatilha vermelha, brinco gota. Elegante, nada revelador.
  Variações: `"vestido": "#2F6FE4", "cinto": "#F2C14E"` (vestido midi) e `"pose": "mao_na_cintura"`.
- marombeiro: braços enormes, regata, garrafinha gigante, veia na testa, bronze, pose muque. maratonista (de domingo): faixa, relógio, roupa neon, número 42, suor, ofegante, pose correndo.
- neymaro: EXCEÇÃO à regra de futebol/pessoa real, aprovada pelo dono em 24/11/2026 (só este preset). Caricatura simpática: moicano platinado, faixa, brilhante na orelha, sorrisão,
  chuteira colorida, camisa amarela GENÉRICA. Nunca ponha escudo, número 10, patrocínio, logo de clube/seleção/marca nem o nome real. Pose comemorando; `"pose": "caido"` + `"expressao": "chorando"` faz o cai-cai.
Ex.: `{"id": "chefe", "tipo": "humano", "preset": "chefe", "x": 0.7, "y": 0.36, "escala": 0.85, "acoes": [{"em": "prazo", "faz": "expressao", "para": "surpreso"}]}`
Use os mesmos nomes de preset nos vídeos para virarem personagens recorrentes.
### 4.2 Reações de meme (ação de câmera `"faz": "reacao"`)
O efeito cômico dos memes virais (o "aughhh", o vine boom, o arranhão de disco) refeito com som livre e a nossa câmera. Nunca áudio ou vídeo original de desenho, filme ou streamer.
```json
"acoes": [{"em": "prova", "faz": "reacao", "estilo": "boom", "alvo": "pipo"}]
```
- `estilo` (abaixo), `alvo` (id de elemento ou [x, y]; padrão: o 1º personagem da cena; em personagem a câmera mira o rosto), `dur` (0,4 a 1,2 s),
  `forca` (1,0; multiplica o zoom/tremor), `som` (troca o som; `false` = mudo), `som_dur` (corta o som em N s), `volume` (0,8).
- Cada reação traz o seu som (já cortado para não atropelar a narração). Não ponha `som` de novo na mesma ação.
- Durante a reação a câmera fica presa dentro do cenário, e o QA não acusa legenda/zona segura (o zoom passa por cima de propósito).

| estilo | o que acontece | som | quando usar |
|---|---|---|---|
| boom | zoom rápido no alvo, tremor leve, vermelho e contraste, vinheta, congela 0,4 s (0,9 s) | boom | revelação, fala absurda, "olha isso" |
| disco | congela o quadro, tira a cor, tarja "*para tudo*" no topo (`texto`, `texto_y` 0,1; `"texto": ""` tira) (1,0 s) | disco | virada: "e aí deu tudo errado", interromper a história |
| triste | tira a cor + azul, vinheta, zoom lento (1,2 s) | violino_triste (2,6 s) | derrota, fracasso fofo, "e o salário acabou" |
| dramatico | 3 cortes secos de zoom no rosto, no tempo do dun dun dunnn (1,2 s) | dundun (2,2 s) | suspense falso, revelação exagerada |
| ohh | linhas de impacto brancas de mangá + soco leve (0,9 s) | ohh (2,0 s) | indireta, "ele não sabia...", golpe baixo |
| grilo | tudo congela, o alvo pisca duas vezes, cor some um pouco (1,2 s) | grilo | piada sem graça, silêncio constrangedor |
| fa | zoom seco + tremor forte + flash branco (0,7 s) | fa | grito de susto/indignação, "FAAH" |

Regra de dose: no máximo 2 reações por vídeo, nunca duas seguidas da mesma; pausa na narração ajuda (a reação dura até 1,2 s e o som passa disso).

## 5. Exemplos
### A) Celular comendo o calendário (quadro 1 com conflito)
```json
{"musica": "percussao", "cenas": [
 {"em": 0, "cenario": "chapado", "paleta": "uva", "padrao": "raios", "elementos": [
   {"id": "cal", "tipo": "calendario", "x": 0.5, "y": 0.25, "comidos": 9,
    "acoes": [{"em": "sessenta", "faz": "muda", "prop": "comidos", "para": 24, "ate": "ano"}]},
   {"id": "voo", "tipo": "fluxo", "de": "cal", "para": "cel", "adianta": 0.8},
   {"id": "cel", "tipo": "celular", "x": 0.52, "y": 0.48, "escala": 0.9, "rot": 9, "tela": "boca", "dedao": true,
    "acoes": [{"em": 0, "faz": "mastiga", "dur": 3}, {"em": "dias", "faz": "soco", "som": "mastiga"}]}]}]}
```
### B) Número que explode (contador + relógio que esmaga a tela)
```json
{"em": "mas", "cenario": "chapado", "paleta": "tomate", "elementos": [
  {"id": "rel", "tipo": "relogio", "x": 0.5, "y": 0.47, "escala": 0.28, "horas": 4,
   "acoes": [{"em": "vira", "faz": "muda", "prop": "giro", "para": 5},
             {"em": "vira", "faz": "escala", "para": 1.35, "ate": "sessenta"},
             {"em": "horas#2", "faz": "escala", "para": 2.6, "dur": 0.18, "curva": "rapido"}]},
  {"id": "rach", "tipo": "rachadura", "x": 0.55, "y": 0.43, "acoes": [{"em": "horas#2", "faz": "entra", "jeito": "aparece", "som": "vidro"}]},
  {"id": "n", "tipo": "contador", "x": 0.5, "y": 0.17, "valor": 4, "sufixo": " h",
   "acoes": [{"em": "vira", "faz": "conta", "para": 1460, "ate": "sessenta", "som": "tique"}]}],
 "acoes": [{"em": "horas#2", "faz": "treme", "forca": 26}, {"em": "horas#2", "faz": "soco", "som": "impacto"}]}
```
### C) Pessoa + comentário + carimbo + estouro da Pipo
```json
{"em": "linha2", "cenario": "escritorio", "paleta": "menta", "elementos": [
  {"id": "ana", "tipo": "humano", "x": 0.68, "y": 0.42, "escala": 0.8, "cabelo": "coque", "cabelo_cor": "ruivo", "roupa": "#E8452C",
   "acoes": [{"em": "audio", "faz": "expressao", "para": "bravo"}]},
  {"id": "c1", "tipo": "comentario", "x": 0.5, "y": 0.12, "nome": "@grupo_da_firma", "texto": "áudio de 4 minutos",
   "acoes": [{"em": "audio", "faz": "entra", "jeito": "desliza_dir", "som": "slide"}]},
  {"id": "pipo", "tipo": "pipo", "x": 0.25, "y": 0.40, "escala": 0.8,
   "acoes": [{"em": "minutos", "faz": "estoura", "som": "estouro"}]},
  {"id": "st", "tipo": "carimbo", "x": 0.3, "y": 0.52, "texto": "VISTO", "cor": "#2A3FD1", "acoes": [{"em": "ok", "faz": "entra", "jeito": "carimba", "som": "carimbo"}]}]}
```

## 6. Antes de entregar
1. `--previa` e olhe: algo parado mais de 3 s? texto pequeno? personagem pequeno demais (Pipo: `escala` 0,75 a 1)?
2. Render completo: as linhas `QA:` no fim apontam texto na legenda ou fora da zona segura. Corrija posição, não ignore.
3. compose + qa_check e olhe a qa_sheet com os seus olhos.


### 4.7 Sombra de contato, pernilongo e quarto v2 (ep020, 30/11/2026)
- **Sombra de contato automática** (render2d.py, `sombra_contato`): todo `humano`, `pipo`, `bicho` e os objetos apoiados (`ventilador_chao`, `flor_vaso`, `despertador`, `pernilongo` com `pousado: true`) ganham uma elipse escura suave (alpha 0,35, borda desfocada) na base, desenhada ANTES do personagem; encolhe e clareia quando ele pula. Desligue num elemento com `"flutua": "motivo"` (obrigatório escrever o motivo: voo, queda, fantasma) ou `"sombra": false`; desligue em tudo com `"sombra_contato": false` no topo do cenas.json (ou `SOMBRA_CONTATO = False` em render2d.py). Ajustes: `sombra_larg`, `sombra_dy`. Teste: `python3 kit2d/testes/sombra_contato/teste_sombra.py` (renderiza 1 quadro com e sem sombra e confere por pixel).
- **`pernilongo`** (kit2d/pernilongo.py): corpo listrado em 2 tons com brilho, 6 pernas finas, tromba, antenas (macho: plumosas), asas translúcidas com borrão de batida. De perfil olhando para a direita (`espelha: true` vira). Escala 1 = ~330 px; pés em y +128. `pousado` (true: pés no chão; false: voa balançando), `sexo` ("femea"/"macho"), `lacinho` (true/"#hex", fêmea), `batida` 0 a 1 (borrão das asas), `ondas` (ondinhas de som), `tromba` (graus; `bebe`: true pulsa como quem toma néctar), `expressao` (neutro, decidida, feliz, assustado), `guardanapo`, `garfo`, `cor`/`cor2`.
- **Objetos do quarto** (kit2d/objetos_quarto.py): `ventilador_chao` (`ligado`, `vento`, `cor`; pés em y +372), `chinelo` (mão com chinelo; `alcance` alonga o braço, `cor`, `cor_tira`, `manga`, `pele`, `bate`), `flor_vaso` (`brilha`), `ovos` (`qtd`), `nuvem_ar` (puffs de CO2: `vetor` [dx,dy] px, `rotulo`, `ritmo`, `vida`), `despertador` (`hora`), `notas` (`u` 0 a 1: duas notas que se encontram numa dourada), `coracao`, `gota`, `estrelas`, `lencol` (`altura` anima, `largura`; origem na base).
- **`humano` pose `deitado`**: de costas na cama, cabeça à esquerda, só respira (`inclina` em rad ajusta o ângulo). Cubra o corpo com `lencol` (camada meio, depois do humano).
- **`quarto_v2: true`** na cena: chão de tábuas em perspectiva, criado-mudo mais largo com despertador digital (`hora_despertador`: "3:00") e vaso com flor no parapeito; sem ventilador de teto.
- **Câmera por cena**: `cx`, `cy` (centro inicial, 0,5) junto de `zoom`: close/plano de janela no MESMO cenário. Texto em tela: mundo = c + (tela - 0,5)/zoom, tamanho = tam/zoom.

### 4.8 Escrivaninha em primeiro plano e objetos de mesa (ep021, 30/11/2026; kit2d/escrivaninha.py; teste kit2d/testes/escrivaninha)
- Cenário `escrivaninha` (dia): parede com janela e quadro, encosto da cadeira ATRÁS de quem senta; a FRENTE é a escrivaninha (tampo em perspectiva em 2 tons com brilho na borda, espessura, gaveta, 2 pés), que tapa a cintura. Âncora `cadeira` (humano `pose: "sentado"`, `assento: false`, escala 1,2); `mesa_esq/centro/dir`, `calendario`, `janela`. Tampo: y 0,61 a 0,93. Pipo e objetos em cima da mesa levam `"camada": "topo"` (por cima do tampo, com sombra de contato).
- Paletas novas: `pessego`, `ceu`.
- Objetos (todos desenhados, 2 tons + brilho): `calendario_parede` (`mes` float: 0 NOVEMBRO, 1 DEZEMBRO, 2 JANEIRO... até SETEMBRO; a parte decimal é a folha virando, anime com `muda` + `dur`; `riscado` dias com X na folha de novembro; `marca` [folha, dia] circula um dia), `tenis` (`poeira` 0 a 1: camada cinza, teia, grãos), `prato_salada`, `livro`, `caneca` (vapor), `caneta`, `caderno` (`modo` "lista" com `itens`, `riscos` 0 a 4 / `modo` "promessa" com `escrita` 0 a 1), `mao_escreve` (antebraço + mão + caneta; a origem é a ponta da caneta), `celular_amigos` (`bolhas` 0 a 4, `vibra`, sem números), `prancheta` (`progresso` desenha o gráfico), `controle`.
- QA: `barra` conta como caixa de texto do tamanho do trilho inteiro (reprova na faixa da legenda): para barras no meio da tela use `bloco` + `texto`.
- Pipo espiga: a checagem é pela faixa REAL do trecho (corpo > 35% ou rosto > 25% sob a legenda reprova no `m.valida()`; no H, 20%/10%).

### 4.9 MOLDE do pilar C e a sala de vó (ep022, 01/12/2026; kit2d/moldes/C.py, kit2d/sala_vo.py; teste kit2d/testes/molde_C/teste_molde.py)
- **Molde C** (`from moldes.C import Molde`; `m = Molde("sala_vo", timing)`): um LUGAR só do começo ao fim (`LUGARES`: `quarto_noite` do ep020 e `sala_vo`), câmera por cena (`m.cam(zoom, cx, cy)`), **3 planos** (fundo = `m.obj(..., plano="fundo")` camada meio atrás de quem atua; personagem = `m.pipo/m.humano/m.ancorado` com os PÉS no chão e sombra de contato automática; frente = o cenário traz o seu primeiro plano que tapa (mesa de centro) e `m.obj(..., plano="frente", sobre="mesa")` põe objetos em cima), chão em perspectiva (do cenário). Tudo em coordenadas de TELA com y = APOIO do objeto (nunca o centro): o molde acha o centro pela base registrada em `BASE_SOMBRA`.
- Função de montagem: `m.cena(em, cam, liga, fundo=[...], personagem=[...], frente=[...], textos=[m.texto(...)])` (tempos por `m.tw(linha, palavra)` / `m.lin(i)`), `m.monta(sfx, musica, silencios)` e `m.salva(cfg, WORK)`. Cada cena sai com `lugar` e `liga_com`.
- **`m.valida()`** (roda antes do render; levanta SystemExit): objeto flutuando (base acima do chão sem `sobre=` nem `parede=True`), pendurado no teto, texto na faixa da legenda do trecho (decupagem; sem ela o padrão 0,72-0,80), rosto de humano ou Pipo na faixa, superfície inexistente, cena sem personagem, sem lugar/liga_com.
- Exemplo de uso completo: `fila/2026-12-01_C/gen_cenas.py` (17 cenas, sala de vó). Para um lugar novo: acrescente a entrada em `LUGARES` (cenário, luz, paleta, `chao_y`, `superficies`) e o cenário em kit2d.
- **Cenário `sala_vo`** (kit2d/sala_vo.py): papel de parede florido, porta aberta à esquerda, tapete de crochê e chão de tábuas em perspectiva; a FRENTE é a mesa de centro com toalhinha de crochê (tampo em perspectiva, tapa o chão). Opções: `sepia` (0 a 1), `frente` (false tira a mesa). Âncoras: `porta`, `poltrona` (sentado, `assento: false`), `tapete`, `mesa_centro`.
- Objetos novos (todos desenhados, 2 tons + brilho): `poltrona` (`parte`: tudo/fundo/frente), `trico` (agulhas clicando), `novelo` (`rola`, `fio`), `bolo` (de fubá numa toalhinha de crochê; `fatia`, `vapor`), `estante` (livros velhos; `solta` 0 a 1 puxa um livro aberto), `armario` (porta aberta, roupas, bolinhas; `naftalina` 1 a 0 encolhe virando fumaça), `relogio_parede` (`giro` voltas/s, negativo = ponteiros para trás), `fitas_cheiro` (`vetor`, `icones`: livro, naftalina, bolo, baunilha, cafe, coracao; `u`, `n`), `medidor_nariz` (`valor` 0 a 100, `rabo_ang`), `balao_cerebro` (`sino`, `mute`, `fundo_balao`), `guiche` (RECEPÇÃO + porta EMOÇÃO E MEMÓRIA, `porta`), `sentido` (`qual`: olho/ouvido/mao, `senha`), `fava_baunilha`, `bolinha_naftalina`, `pantufa`, `plaquinha` (`texto`), `onda_vento`. Gato = `bicho` especie gato. Sombra de contato registrada para poltrona, estante, armário, novelo, bolo, pantufa, plaquinha, sentido, guiche.

### 4.10 MOLDE do pilar M e a cozinha de adulto (ep023, 01/12/2026; kit2d/moldes/M.py, kit2d/cozinha_m.py; teste kit2d/testes/molde_M/teste_molde.py)
- **Molde M** (`from moldes.M import MoldeM`; `m = MoldeM(timing)`): especialização do molde C para a cozinha de adulto à noite (cenário `cozinha` do cenarios2). `m.cam_balcao(z, cx, topo=0.64)` põe o tampo do balcão em y 0,64 da tela (cabeça da mãe acima da faixa da legenda); `m.mae(c, wx, 1.2, expr, tela=...)` = mãe em pé atrás do balcão em plano médio, com celular na mão e `tela` desenhada; `m.pipo_piso(c, wx)` = Pipo no PISO na frente do armário (no balcão o rosto cairia na faixa da legenda); `m.O(c, ..., wx, wy)` objeto em coordenadas de mundo; `m.dado(...)` = número enorme + rótulo + fonte; `m.texto` já entra com pop baixo (volume 0,3).
- **`m.valida()`**: além do C, acusa mãe pequena (escala de tela < 1,8), dado "N SEGUNDOS" com menos de 120 px, Pipo com os pés acima de y 0,90, celular fora de escala com a mãe (0,35 a 0,95 da escala dela), tampo do balcão fora de 0,56 a 0,86 e terço de baixo vazio.
- **Humano com `tela`** (humano2): `segura: "celular"` + `tela`: chamada (FILHA + coração, botões), story, msgs (`n` 0 a 3), agenda (FILHA salva com foto), filha, grupo (`envio` 0 a 1); `toque` 0 a 1 aperta o botão. Tudo desenhado na parte de cima do celular (as mãos cobrem a de baixo).
- **Objetos** (kit2d/cozinha_m.py): `celular_pe` (celular em pé no balcão com a mesma tela), `onda_rosto` (anel de barras de áudio com o rosto de um estranho de boné; `u`, `fumaca`), `faixa_audio` (`ate` enche os 3 s, `tesoura`, `voa` + `vetor`), `contador` (anel + número grande, `valor` 10 a 0), `relogio_cozinha` (`giro`), `balao_msg` (`texto`, `lado`), `ima_palavra` (bilhete preso por ímã), `bule`.
- **Trilha**: `musica_ganho` no cenas.json (events `music_gain`, lido pelo kit/compose.py) deixa a trilha mais presente sem mexer no ducking; troca de faixa = `silencios` + trecho da outra faixa em `sfx` (`[[arquivo, ini, dur, fade], t, ganho]`).


### 4.11 MOLDE do pilar H e o prédio (ep024, 01/12/2026; kit2d/moldes/H.py, kit2d/predio_h.py; teste kit2d/testes/molde_H/teste_molde.py)
- **Molde H** (`from moldes.H import MoldeH`; `m = MoldeH(timing)`): especialização do C/M para UM prédio com vários lugares: `corredor` (portas numeradas, granito em perspectiva), `hall` (escaninhos 101 a 704, elevador, prateleira de mármore na frente), `elevador` (por dentro), `salao` (azulejo, fogão de duas bocas, bancada com pia, mesa comprida com toalha na FRENTE) e `portaria` (fachada, guarita, calçada, meio-fio, rua com carro estacionado NA rua). A cena escolhe o lugar: `m.cena(em, "corredor", cam, liga, fundo, personagem, frente, textos)`; `m.camw(zoom, wx, wy)` = câmera centrada num ponto de mundo; `m.O(c, id, tipo, wx, wy, s)` objeto em px de mundo; `m.pessoa(c, id, wx, lugar)` pessoa com os pés no chão do lugar; `m.pipo_em(c, wx, wy, s, sobre)` Pipo apoiada; `m.porta(c, "702", wx, abre, olho, luz)` porta com a BASE NO CHÃO.
- **Escala real**: pessoa 175 cm = 672 px (escala 1); porta de apartamento 2 m = 760 px na MESMA escala da pessoa; `predio_h.REAL_CM` dá o tamanho real da panela (31 cm), pedra (10), concha (35), saleiro (12), prato (24), tigela (15), cenouras (25) e bengala.
- **`m.valida()`**: porta fora do chão ou fora de escala com a pessoa, objeto fora da escala real, objeto flutuando, superfície inexistente, pendurado no teto, pessoa fora de escala, rosto na faixa da legenda, texto na legenda, nada no terço de baixo, Pipo sem apoio/sombra, lugar/liga_com vazios.
- **Humano com `cracha`** (humano2): crachá desenhado preso na camiseta com o número ou o nome; `{"faz": "muda", "prop": "cracha", "para": "JORGE"}` faz o pop (a regra escondida número -> nome).
- **Objetos** (predio_h.py): `porta_apto` (`num`, `abre`, `olho`, `luz`; dentro: sala com mesa de dois lugares e UM prato), `capacho`, `panfletos`, `sapateira`, `panela` (`agua`, `fervendo`, `pedra`, `vapor`), `pedra`, `concha`, `saleiro`, `saquinho_cenoura`, `legumes` (`qual`), `tigela`, `prato_sopa`, `fogao` (`chama`), `escaninhos` (`lurdes`), `painel_elevador`, `bengala`, `pia`, `carro_rua`, `pano_prato`. Tela `grupo` do celular aceita `titulo`.
- Limite conhecido: sem cenário de escada (a subida é o corredor do 7º com `move`); mão da pessoa não segura panela/prato (objeto desenhado na frente do tronco, com `flutua` declarado).

### 4.12 Molde C ganha a festa de firma (ep025, 02/12/2026; kit2d/festa_firma.py; lugar `festa_firma` em kit2d/moldes/C.py; teste kit2d/testes/molde_C)
- `Molde("festa_firma", timing)`: cenário `festa` sem o bolo, com ladrilho no chão e a MESA DO BUFÊ com toalha em primeiro plano (superfícies `mesa`/`balcao`, y 1706; chão y 1420; pessoas com os pés em ~1540). Opções da cena: `desfoque` (0 a 1) e `escuro` (0 a 1) deixam a festa desfocada e escura (final limpo).
- Objetos: travessa, refri, copo, presente, caixa_som, baloes_fala, medidor_decibel, fitinha_nome (etiqueta MARCOS), mao_boca, balao_pens, portaria_cerebro (porteiro + cordinha), mesinha_trabalho, capa_heroi. Exemplo: fila/2026-12-02_C/gen_cenas.py.

### 4.13 Molde M ganha a sala de sofá (ep026, 02/12/2026; kit2d/sala_sofa.py; `MoldeM(timing, "sala_sofa")` em kit2d/moldes/M.py; teste kit2d/testes/molde_M/teste_sala_sofa.py)
- Cenário `sala_sofa` (noite, luz de abajur + brilho azul da TV pintados no cenário): janela com o prédio em frente, prateleira de discos e caixinha, abajur, SOFÁ inteiro no fundo (encosto, assento, braços com topo onde a Pipo se apoia), tapete e, na FRENTE, a mesa de centro (tampo em perspectiva). Superfícies: `braco_esq`/`braco_dir` 1165, `assento` 1285, `almofada` 1240, `mesa` 1715, `piso` 1530, `tapete` 1600.
- API: `m.cam_sala(z, cx, cy)` (1,4 / 0,56 / 0,60: rosto de quem senta em y ~0,33, mesa em 0,85+), `m.homem(c, wx, 1.0, expr, ...)` e `m.crianca(c, wx, s_mundo=0.6, sentada=True)` (SENTADOS no sofá; escala 1,0 = 175 cm; criança em pé no tapete cai na faixa da legenda), `m.pipo_sofa(c, wx, wy, sobre="braco_dir")` (sombra_larg 1,9), `m.O(...)` para objetos de mundo.
- `m.valida()` na sala: Pipo só em braço/almofada/assento/mesa, sombra_larg >= 1,6, Pipo fora da faixa da legenda do trecho; adulto em escala 0,9 a 1,15; rosto fora da faixa da legenda; dado ("N ANOS", "N EM CADA") com >= 100 px; terço de baixo ocupado (apoio em y >= 0,70).
- Objetos: `almofada` (`afunda`), `fone`, `caixinha` (`toca`), `lp` (`poeira` 0 a 1: capa velha, teia, etiqueta 2014), `notebook` (`linhas`), `brinquedos`, `tv_sala` (`modo` capas/azul, `vel`), `vizinhos` (`u`), `grade_gente` (`acesos`), `lembranca` (`u`). Telas do celular novas: `retro`, `regua` (`ponteiro`, trava em 30,5), `amigo` (`envio`).
- Limites: humano sentado não aponta (pose `apontando` levanta); `fone` precisa ser cor em texto ("#2B2233"), nunca true. QA do render: texto precisa de y >= 0,07 e x entre 0,03 e 0,97 mesmo no pop de entrada (use `tam` <= 128 em linha de 12 letras).

### 4.14 Molde H ganha o quarto do bebê e o cachorro (ep027, 02/12/2026; kit2d/quarto_bebe.py, kit2d/cachorro.py; lugar `quarto_bebe` em kit2d/moldes/H.py; teste kit2d/testes/molde_H/teste_quarto_bebe.py)
- Lugar `quarto_bebe` (interior do 303 à noite): forro de gesso em perspectiva, berço, cômoda com abajur de lua, janela, tapete. `m.forro(c, id, wx, rach=, fio=, queda=, po=, marcas=)` (rachadura que cresce, pó, placas caindo no quarto VAZIO). Objetos: `carrinho` (moisés, capota verde-oliva, `alca`, `dir`), `bebe_colo` (`acordado`), `abaixo_assinado`, `moldura_rec`, `tela_enquete` (`sim`/`nao`), `gravura_gelert`, `cracha_sindico`; porta_apto com `interior: "escuro"`.
- Bicho `cachorro` (caramelo, orelha esquerda dobrada, coleira vermelha com plaquinha): `m.cao(c, id, wx, lugar, s, dy, vista="perfil"|"frente", pose="sentado", alta, late, puxa, espelha, po, rabo_vel)`.
- `m.cena(..., excecao="motivo")` dispensa a regra de ter humano (quarto vazio, close do cachorro, gravura). Texto em cena com zoom/pan deriva da zona segura: evite zoom em cena com texto.

### 4.15 Quarto do "e se o oxigênio sumisse" (ep028, 03/12/2026; kit2d/oxigenio.py; molde C, `quarto_noite`)
- Objetos: `pulmoes` (`xis` 0..1), `cronometro` (`valor`), `ondas_ouvido` (`vao`, `u`), `manometro_5` (`cai`), `garrafa_pet` (`estufa`), `aviao_janela` (`u`, `larg`, `alt`), `orelha_grande` (`xis`), `pedra_o` (`u`), `chao_racha` (`u`), `corte_chao` (corte aberto abaixo da linha do piso; `u`: 12 de 26 grãos com a letra O), `homem_agarrado`; `aviao_janela` aceita `vaso` [dx, dy]; cenário `quarto`: `sem_cama`.
- `humano`: pose `maos_nas_orelhas` e `bochecha_cheia: true` (prendendo o ar). Cenário `quarto`: `cama_inclina` (graus).


## Ceia (kit2d/ceia_m.py, 2026-12-03_M)
Objetos: `travessa_arroz` (`chuva`, `brilho_f`), `prato_monte` (`n` 0 a 9), `passa_solta` (`rastro`), `pisca_fio`, `ventilador_mesa`, `folhinha`, `balao_roma` (`fase` verao/inverno/mesa, `seca` 0 a 1).
Humano com objeto na mão: `mao_d`/`mao_e` = [x, y] locais (ou lista de pontos + `k_d`/`k_e`), `vai_d`/`vai_e` = [dx, dy, hz], `item_d`/`item_e` = garfo, colher, tigela, passa, abanador. Pipo: `segura` "passa" ou "cacho" (duas mãos no objeto).

## Rei Midas (kit2d/midas.py, 2026-12-03_H)
Cenários: `midas_salao` (`ouro` 0..1, `passaro` "vivo"/"ouro"/false, `janela`, `jx`, `tocha`, `colunas`), `midas_jardim`, `midas_jantar` (mesa na frente). Objetos: `mi_braco` (braço + mão grande, `pts` [ombro, cotovelo, pulso] em px, `ang`, `ouro` 0..1), `mi_menina_costas`, `mi_rosa`, `mi_maca`, `mi_coluna`, `mi_pedestal`, `mi_bau`, `mi_vaso`, `mi_arvore` (`roxo`), `mi_deus`, `mi_porta` (`abre`), `mi_pao`, `mi_brilhos` (`per` fecha o loop), `mi_cartela` (`cap`, `sub`).
Humano: `coroa`, `manto`, `tunica`, `ajoelhado` 0..1, `sem_braco` -1/1, `mao_ouro` 0..1, `mao_tipo`, `passo` (correndo de frente), `saia_simples`, `sem_piscar`, `item_d`/`item_e` = moeda, pao, taca (`item_ouro`).

### Cozinha do gato (2026-12-04_C, mito do Gleipnir; kit2d/cozinha_c.py)
- Sobre o lugar `cozinha_noite` (moldes/M registra; serve ao molde C). O que é do balcão vai com `plano="frente"`; o de parede fica atrás.
- Parede/fundo: `janela_noite` (a cozinha chapada não tem janela), `geladeira_aberta` (centro em 195, 905), `clima_parede` (`cor`, `a`: luz fria/quente), `sombra_lobo` (`u` acende o olho), `chao_cozinha` (piso, tapete e pote de ração; em 540, 1600).
- Objetos: `ondinhas` (som que some, `u`), `clang` (`u`), `onda_passos`, `colher`, `gaveta`, `fita_magica` (`u`, `alt`, `dx`), `panelao` (`brilho`, `splash`), `raiz_pedra`, `barba_tufo`, `peixe_bafo`.
- Humano com caneca na mão: `item_d: "caneca"` + `mao_d` [128, -36].

## Natal / pisca-pisca (kit2d/natal_m.py, 2026-12-04_M)
Objetos: `fio_luz` (`pts` relativos, `cada`, `bolos` [[x,y,r]]), `bolo_luz` (`raio`, nó no meio), `arvore_pelada` (base), `caixa_enfeites` (base), `folha_mes` (`mes`).
Pipo com as mãos em objeto: `maos` [[x,y],[x,y]] locais, `vai_maos` [dx,dy,hz], `na_mao`: fio (`rabo`, `nos`), barbante (`cai`), caixa (`giro` em voltas), caixa_no (`seg`), papelao (`enrolado` 0..1). Anime com `muda`.

## Mary Celeste (kit2d/navio.py, 2026-12-04_H)
Cenários: `nv_conves` (`ouro` = versão "mito" dourada, `azul`, `rasgada`, `botes`), `nv_cabine` (`ouro`: botes na vigia), `nv_porao` (`agua`, `nivel`), `nv_escritorio` (`janela` "rua", `noite`), `nv_mesa` (mesa vista de cima). Elementos: `nv_primeiro`, `nv_barril` (`toca`), `nv_escotilha`, `nv_corrimao`, `nv_caderno`, `nv_suporte`, `nv_caixote`, `nv_mesa_cabine` (`posta`), `nv_armario`, `nv_tabua`, `nv_folha`, `nv_tinteiro`, `nv_lampiao` (`aceso`), `nv_mao`, `nv_papel` (`img` PNG de uma cena, `u` 0..1 = zoom-out "era papel", `bote`), `nv_revistas`, `nv_foto`, `nv_chapeu`, `nv_cachimbo`, `nv_costas` (adulto de costas), `nv_descendo`, `nv_flash`. Humano: `barba="bigode"`. Lugares no MOLDE H: `conves`, `cabine`, `escritorio_1884`.

## Gato de Schrödinger (kit2d/schrodinger_c.py, 2026-12-05_C)
Na sala_vo: `caixa_papelao` (`parte` fundo/frente, o bicho vai entre as duas; `aba` 0..1), `retrato` (físico de óculos, plaqueta 1935, `ri`), `atomo` (suporte; `decidido`, `alt`), `puf` (`u`), `balao_caixa`, `regua` (`vetor`).

## GTA VI / sala à noite (kit2d/gta_m.py, 2026-12-05_M)
Cenário `sala_noite_m` (misto; mesma geometria de `sala_sofa`, parede com janela, quadro, prateleira e abajur: close não fica em fundo liso).
Objetos: controle, mala (`x_u` 0 a 1 = X vermelho), folha_dia (`dia`, `mes`, `ano`), monte_notas (`nivel`, `larg`, `alt`), pilha_notas (`alt`, `nivel`),
tv_grande (`modo` selecao | cidade, `u`), luz_tv (`raio`). Tela de celular extra: `sumido`.

## Pulseiras (kit2d/pulseiras_h.py, H 05/12)
Cenários `ph_ponte` (passarela de estação, `noite`), `ph_quarto` (`dia`), `ph_mesa`. Elementos `ph_*`: braco (close do pulso com pulseira), clarao (`boom`, `flash`), faiscas, halo, caderno (`some`), caderno40 (`n`), nome, placa, multidao, relogio etc. Humano: `pulseira`="#cor", `pulseira_lado` (-1/1), `pk` (brilho).

## 16:9 (longos, 09/12)
Para um longo horizontal, o `cenas.json` ganha `"formato": "16:9"` no topo (ou o `capitulos.json`, ou `PIPO_FORMATO=16:9`). Sem o campo tudo continua 1080x1920, byte a byte. A tela de saída é **1920x1080**; o que muda é o MUNDO de cada cena (campo `"mundo"`):
- `"coluna"` (padrão): o cenário vertical de sempre (1080x1920, estilos, humanos, objetos). A câmera mostra uma FAIXA de 1080x607 px do mundo: **zoom 1 já enche a largura** (escala de base 1,778). `cx`, `cy` e `x`, `y` seguem frações do mundo 1080x1920; como só 31,6% da altura aparece, `cy` manda no enquadramento (pés/mesa em y 0,6 a 0,9 pedem `cy` ~0,7 e zoom 1 a 1,4; rosto de gente em y 0,35 pede `cy` ~0,4). **Zoom < 1 é proibido** (o QA acusa `camera_fora_do_mundo`: laterais vazias). Plano geral é tipo C.
- `"largo"` (padrão quando a cena tem `fundo_foto`): mundo de 3413x1920 (altura 1920 px, a régua da decupagem não muda); mídia pronta em tela cheia com Ken Burns (`kb_de`/`kb_para` = [zoom, x, y] do foco na foto) e a Pipo/textos por cima, com `x`, `y` frações do mundo largo. Escala de base 0,5625 (zoom 1 = mundo inteiro); a Pipo desenhada com `escala` 0,5 mede ~54 px de altura na tela: chegue o `zoom` (1,8 a 3) para ela ter 18 a 35% da altura (LP3). Estilo do cenário (`estilo`/`lugar`) não existe no largo: só `fundo_foto`.
- Cenário largo novo (tipo C) ainda não existe: só o plano geral em foto.
Zonas do 16:9 (frações da tela): legenda y 0,80 a 0,93 (fonte 64, largura máx 0,70; o compose a coloca sozinho, centrada); texto e pílulas x 0,05 a 0,95, y 0,06 a 0,78 (pílula de título em y 0,10); rosto e corpo da Pipo fora da faixa da legenda. O render2d usa essas zonas no QA (`fora_zona_segura`, `rosto_na_faixa_legenda`).
Render por capítulo: `render2d.py WORK --de T0 --ate T1` (s, numeração global dos quadros, pula o PNG que já existe: retomável) para cada capítulo, depois `render2d.py WORK --fecha` (confere os quadros, junta o QA e grava events.json); `compose.py WORK en OUT --partes` monta um bloco por capítulo (`parte_capNN.mp4`) e UMA mixagem de áudio. Cada cena de longo grava `"trecho": "CnTk"` (o `kit/cortes.py gera` usa para o corte vertical).

`luz_foco` (cena, 11/12): `{"x", "y", "raio", "forca", "cor"}` em fração da tela; clareia o foco do espectador e escurece as bordas em tom quente. Texto de tela dentro da área clara ou forca <= 0.35. Ver docs/sistema/estilos_polimento.md.
