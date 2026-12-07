# Decupagem do vídeo (2ª passada do roteirista, desde 06/12, pedido do Lucas)

**Por quê:** o produtor deduzia as cenas do roteiro e errava proporção e camadas: Pipo em cima do peito de personagem (C raptor, H "última frase"), caminhão e mãe menores que o Tiago. Agora o roteirista diz TUDO o que compõe a tela em cada trecho e o produtor executa sem adivinhar.

## Virada para o inglês (07/12, decisão do Lucas)
- A decupagem é do vídeo MESTRE, em inglês: `fala` ancora no `timing.json` EN. A versão PT usa os mesmos trechos e tempos (a fala PT cabe na janela da EN; não há decupagem PT).
- **A Pipo não fala.** `pipo.reacao` e `pipo.gesto_final` são gesto, expressão e som; a pergunta final, se houver, é do narrador (na fala) ou da tela (`texto_tela`).
- `texto_tela[].texto` vai nas duas línguas: `{"en": "SHE INSPECTS", "pt": "ELA FISCALIZA"}`. O kit2d desenha uma vez por idioma só as cenas com texto (`PIPO_LANG=pt kit2d/render2d.py WORK --lang`). Meça pelo mais longo (em geral o PT) para caber na zona segura.
- **Unidades:** a dos EUA em destaque e a convertida ao lado, menor e apagada: `{"texto": {"en": "30 FT", "pt": "9 M"}, "sub": {"en": "9 m", "pt": ""}, "em": 2.1, "posicao": {...}}`. Na versão PT a tela mostra o métrico em destaque (e a fala PT usa métrico/°C/R$).

## Fluxo (duas passadas, o MESMO roteirista Opus)
1. **1ª passada:** a história (`roteiro.json`, como hoje: núcleo + espinha + cartão; README.md).
2. **Juiz** (`juiz.md`) aprova a história. Nada de decupar antes disso.
3. **2ª passada:** com a história FECHADA (texto e `timing.json` do tts, se já houver), o mesmo roteirista escreve `WORK/decupagem.json`. Não muda fala nenhuma; se precisar mudar, volta ao passo 1.
4. `python -I kit/decupagem.py WORK` (saída 0 = passa). O `kit/gancho.py WORK` também chama: AVISO se faltar o arquivo, FALHA se inválido.
5. O produtor (G3/O2) lê a decupagem e GERA o `cenas.json` a partir dela (o `cenas.json` passa a ser derivado).

## Trecho, não "cena"
Um trecho é qualquer intervalo de tempo em que a composição da tela é uma só (pode ser meio segundo de reação ou 4 s de câmera andando). O roteirista corta onde a tela muda. Os trechos cobrem o vídeo inteiro, do 0 ao fim, **sem buraco nem sobreposição** (tolerância 0,06 s).

## Régua única de proporção (nunca em cadeia)
- `escala` de todo elemento é relativa a UMA régua: **adulto = 1,0 de altura** (~1,65 m). Nunca "metade da mãe", "do tamanho do Tiago".
- `plano` aplica a perspectiva: `frente` x1,0, `meio` x0,75, `fundo` x0,5.
- O pixel é do script: `altura_px = escala x 537,6 x fator do plano x zoom` (`kit/decupagem.py --px 0.62 frente 1.3`). Com zoom 1 dá px de MUNDO.
- A régua bate com a **TABELA DE ALTURAS** do `fila/2026-12-06_C/gen_cenas.py` (1 m = 326 px; humano = 672 x escala do motor): adulto de referência (moça, escala de motor 0,80) = 537,6 px = 1,0; Pipo 131 px = 0,244 (escala de motor 0,20); mesa 0,456; bancada 0,539; estante 1,628; caixa 0,141; caderno 0,208. Tabela completa: `python -I kit/decupagem.py --tabela`.
- Mesma pessoa = mesma escala em TODOS os trechos (a do cast, ±8%). Perto/longe é o `plano` e o zoom da câmera, nunca a escala.
- Faixas aceitas: adulto 0,85-1,15; idoso 0,80-1,10; adolescente 0,80-1,05; criança 0,45-0,85; bebê 0,25-0,50; Pipo 0,18-0,35; bicho 0,05-1,6; objeto 0,01-3,0 (caminhão ~2,0; carro ~0,9; geladeira ~1,1; porta ~1,25); cenário 0,05-40.
- Adulto nunca menor que criança no mesmo trecho (já com o plano aplicado).

## Formato do decupagem.json
Topo:
- `duracao_s` (usado quando não há `timing.json`), `pilar`.
- `cast[]`: `{id, nome, especie: humano|bicho|pipo, idade: adulto|idoso|adolescente|crianca|bebe, escala_base, roupa (roupa e cores), folha_poses}`. **Todo personagem com folha de poses** (`folha_modelos.jpg` da pasta, ou a folha do `kit2d/poses.py`); a Pipo (`id: "pipo"`) está sempre no cast.

Cada trecho em `trechos[]`:
| campo | o que é |
|---|---|
| `id` | T1, T2... |
| `inicio`, `fim` | em segundos |
| `fala` | o pedaço da fala que ancora o trecho (tem que existir no timing.json) |
| `enquadramento` | `close` / `medio` / `geral` (zoom padrão 1,8 / 1,3 / 1,0) |
| `camera` | `{tipo: parada|zoom|pan|acompanha, de: {zoom, x, y}, para: {zoom, x, y}, alvo}`; de/para obrigatórios fora de `parada`; `alvo` em `acompanha` |
| `lugar`, `luz` | lugar do molde/estilo e luz/hora (dia, fim de tarde, noite de abajur...) |
| `elementos[]` | ver abaixo |
| `texto_tela` | `[{texto, em, posicao, sub?}]` (pode ser vazio); `texto` = `{"en", "pt"}`; `sub` = unidade convertida |
| `sfx` | `[{som, em}]` (pode ser vazio) |
| `liga_com` | continuidade com o trecho anterior (no T1: "abre o vídeo; emenda com o fim do loop") |
| `foco_espectador` | o que TEM que ser notado; o detalhe de rever (`contrato.detalhe_rever`) aparece em algum trecho |
| `pipo` | `{onde, reacao}`; no último trecho também `gesto_final` (o pedido da Pipo, dentro do loop, F3: GESTO, a Pipo não fala) |
| `loop` | só no último: `{volta_para: "<id do 1º trecho>", como: "o que do último quadro casa com o quadro 0"}` |

Elemento:
`{id, tipo: personagem|objeto|cenario, escala, plano: frente|meio|fundo, camada (z: número maior fica na frente), posicao {x, y}, pose, acao, expressao, olhar, movimento {de, para, velocidade, easing}, estado}`.
- `posicao` é o APOIO (pés/base), como no molde: `x` = `esq|centro|dir` ou 0-1; `y` = `alto|meio|baixo` ou 0-1 (os terços valem o centro do terço: 1/6, 1/2, 5/6). Use número para o y dos pés no chão do lugar.
- Personagem: `pose` (ou `acao`), `expressao` e `olhar` (camera, outro id, objeto) obrigatórios. Objeto: `estado` obrigatório (aberto, cheio, ligado, amassado...).
- `movimento`: `de`/`para` são posições `{x, y}`; `velocidade` lenta|media|rapida; `easing` linear|entra|sai|entra_sai|salto.
- Duas coisas na mesma `camada` dão AVISO: diga quem fica na frente.

## Regras duras (FALHA no validador)
1. Schema completo (campos acima) e ids únicos.
2. Trechos cobrem do 0 ao fim do vídeo e ao fim da fala, sem buraco nem sobreposição.
3. Escala dentro da faixa do tipo/idade; mesma pessoa com a escala do cast; adulto nunca menor que criança.
4. **A Pipo nunca no corpo de ninguém:** a caixa estimada da Pipo (posição, de e para do movimento) não pode encostar na do corpo de outro personagem, nem ter a mesma posição e camada. Pipo ao lado, no chão ou num móvel.
5. Todo personagem do cast com `folha_poses`; todo personagem dos trechos está no cast.
6. Último trecho com a Pipo nos elementos, `pipo.gesto_final` e `loop.volta_para` = id do 1º trecho.

## Exemplo completo (3 trechos; validado em `kit/testes/test_decupagem.py`; falas do exemplo ainda em PT, de 06/12: num vídeo novo a `fala` é a EN do timing.json)
```json
{
  "pilar": "M",
  "duracao_s": 9.0,
  "cast": [
    {"id": "mae", "nome": "Mãe", "especie": "humano", "idade": "adulto", "escala_base": 1.0,
     "roupa": "blusa verde-oliva #6B7F3A, calça jeans #2B3A67, chinelo", "folha_poses": "folha_modelos.jpg"},
    {"id": "tiago", "nome": "Tiago", "especie": "humano", "idade": "crianca", "escala_base": 0.62,
     "roupa": "camiseta amarela #F2C14E, bermuda azul", "folha_poses": "folha_modelos.jpg"},
    {"id": "pipo", "nome": "Pipo", "especie": "pipo", "escala_base": 0.244,
     "roupa": "espiga amarela, folhas verdes", "folha_poses": "folha_modelos.jpg"}
  ],
  "trechos": [
    {"id": "T1", "inicio": 0.0, "fim": 3.2, "fala": "Sua mãe não pergunta se você comeu.",
     "enquadramento": "medio", "camera": {"tipo": "parada", "zoom": 1.3},
     "lugar": "cozinha_maquete", "luz": "noite, luz amarela da cozinha",
     "elementos": [
       {"id": "mae", "tipo": "personagem", "escala": 1.0, "plano": "frente", "camada": 3, "posicao": {"x": 0.62, "y": 0.86},
        "pose": "mao_na_cintura", "expressao": "desconfiada", "olhar": "tiago"},
       {"id": "tiago", "tipo": "personagem", "escala": 0.62, "plano": "frente", "camada": 4, "posicao": {"x": 0.3, "y": 0.88},
        "pose": "em_pe", "expressao": "assustado", "olhar": "camera"},
       {"id": "prato", "tipo": "objeto", "escala": 0.05, "plano": "frente", "camada": 5, "posicao": {"x": 0.3, "y": 0.7},
        "estado": "cheio, intocado", "acao": "na mão do Tiago"},
       {"id": "pipo", "tipo": "personagem", "escala": 0.244, "plano": "frente", "camada": 6, "posicao": {"x": 0.88, "y": 0.9},
        "pose": "em_pe", "expressao": "surpreso", "olhar": "prato"}
     ],
     "texto_tela": [{"texto": {"en": "SHE INSPECTS", "pt": "ELA FISCALIZA"}, "em": 0.1, "posicao": {"x": "centro", "y": "alto"}}],
     "sfx": [{"som": "whoosh", "em": 0.0}],
     "liga_com": "abre o vídeo; é o quadro em que o loop emenda",
     "foco_espectador": "o prato cheio na mão do Tiago",
     "pipo": {"onde": "no chão, à direita da mãe", "reacao": "arregala os olhos para o prato"}},
    {"id": "T2", "inicio": 3.2, "fim": 6.5, "fala": "Ela fiscaliza.",
     "enquadramento": "geral", "camera": {"tipo": "pan", "de": {"zoom": 1.0, "x": 0.45, "y": 0.5}, "para": {"zoom": 1.0, "x": 0.6, "y": 0.5}},
     "lugar": "cozinha_maquete", "luz": "noite; farol do caminhão passa pela janela",
     "elementos": [
       {"id": "caminhao", "tipo": "objeto", "escala": 1.9, "plano": "fundo", "camada": 1, "posicao": {"x": 0.75, "y": 0.5},
        "estado": "passando na rua, farol aceso", "movimento": {"de": {"x": 1.1, "y": 0.5}, "para": {"x": -0.2, "y": 0.5}, "velocidade": "media", "easing": "linear"}},
       {"id": "mae", "tipo": "personagem", "escala": 1.0, "plano": "frente", "camada": 3, "posicao": {"x": 0.6, "y": 0.86},
        "pose": "apontando", "expressao": "brava", "olhar": "prato"},
       {"id": "tiago", "tipo": "personagem", "escala": 0.62, "plano": "frente", "camada": 4, "posicao": {"x": 0.28, "y": 0.88},
        "pose": "em_pe", "expressao": "envergonhado", "olhar": "chao"},
       {"id": "pipo", "tipo": "personagem", "escala": 0.244, "plano": "frente", "camada": 6, "posicao": {"x": 0.87, "y": 0.9},
        "pose": "em_pe", "expressao": "rindo", "olhar": "camera"}
     ],
     "texto_tela": [], "sfx": [{"som": "motor_passando", "em": 3.4}],
     "liga_com": "mesma cozinha e mesmas posições do T1; a câmera abre para mostrar a janela",
     "foco_espectador": "o caminhão no fundo (menor por estar longe, não por ser pequeno)",
     "pipo": {"onde": "no chão, à direita", "reacao": "ri tapando a boca"}},
    {"id": "T3", "inicio": 6.5, "fim": 9.0, "fala": "Viu o prato no canto? E é por isso que",
     "enquadramento": "close", "camera": {"tipo": "zoom", "de": {"zoom": 1.3, "x": 0.6, "y": 0.6}, "para": {"zoom": 1.8, "x": 0.75, "y": 0.75}},
     "lugar": "cozinha_maquete", "luz": "noite, luz amarela da cozinha",
     "elementos": [
       {"id": "mae", "tipo": "personagem", "escala": 1.0, "plano": "frente", "camada": 3, "posicao": {"x": 0.45, "y": 0.86},
        "pose": "bracos_cruzados", "expressao": "desconfiada", "olhar": "tiago"},
       {"id": "pipo", "tipo": "personagem", "escala": 0.244, "plano": "frente", "camada": 6, "posicao": {"x": 0.85, "y": 0.9},
        "pose": "apontando", "expressao": "maroto", "olhar": "camera"}
     ],
     "texto_tela": [], "sfx": [{"som": "pop", "em": 7.8}],
     "liga_com": "o zoom sai da mãe e fecha na Pipo",
     "foco_espectador": "o prato que enche sozinho no canto (detalhe de rever)",
     "pipo": {"onde": "no chão, à direita, fora do corpo da mãe", "reacao": "olha para a câmera",
              "gesto_final": "aponta o prato no canto e levanta a sobrancelha"},
     "loop": {"volta_para": "T1", "como": "'E é por isso que' emenda em 'Sua mãe não pergunta...'; a mãe volta à mão na cintura do T1"}}
  ]
}
```
