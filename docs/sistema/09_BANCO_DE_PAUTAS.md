# 09. Banco de pautas fortes (pedido do Lucas, 02/12/2026)

> **07/12 (Lucas): BANCO APAGADO.** `dados/banco_pautas.jsonl` não existe mais e o canal nasce em inglês para os EUA. O tema vem do pesquisador de tendências (G1) dentro do gênero do Diretor. Deste arquivo continuam valendo só o **§3 (filtro "chama atenção", 5 notas, >= 7)** e o **§5 (direitos)**; o bloco "pauta" agora é `{tema, tendencia: {fonte, sinal}, atencao}` (kit/pauta.py). Famílias, rotação e reabastecimento (§1, §2, §4, §6) ficam como histórico.

Vale para G1, Diretor, O1/roteirista e QA. Onde divergir de PAUTAS.md, G1, G2 ou 08_HISTORIAS, vale este no que é ESCOLHA DE TEMA. Formato (abertura A2, duração, loop) não muda aqui: E3 julga em 09/12 e E4 em 11/12.

## 0. Por que existe (o que deu errado)
O Lucas pediu em 26/11 e 30/11 histórias que já funcionam (creepypasta, terror, lendas, mitologia, filmes, livros) e mundos com regras ("e se o oxigênio parasse por 5 segundos?"). Isso ficou escrito em 08_HISTORIAS §1, mas:
1. o G1 diário só pesquisa "curiosidade ou cotidiano" e o assunto do dia; nada transformava a lista de fontes em pauta;
2. na posse curta da produção (13:30) o Diretor lê ESTADO + GUARDRAILS + G2, e o 08 só aparece lá dentro, depois da pauta escolhida;
3. a carteira "2 seguros" virou "seguro de direito autoral": lendas de domínio público que ninguém conhece (sopa de pedra, cão de Gelert), com aposta baixa;
4. o "e se" ficou sem pilar: o H virou "história inspirada" e o C, "curiosidade do cotidiano".
Palavras do Lucas (02/12): "Só coisa que não chama tanta atenção... essas coisas que chamam atenção porque já funcionam... os exemplos são mínimos, expanda, transcenda."

## 1. Duas trilhas, nunca uma no lugar da outra
- M = ATUALIDADE (não muda): o G1 pesquisa todo dia o assunto do momento (a retrospectiva do ano foi elogiada). Cite pelo nome as marcas, apps e nomes que o público conhece (no caso das retrospectivas: Spotify, YouTube e os outros que lançaram), não só um genérico "app de música".
- H e C = BANCO: `dados/banco_pautas.jsonl`, temas que já provaram que prendem. O Diretor pega a próxima pela rotação (`python3 kit/pauta.py proximas`, que também aparece no ESTADO) ou troca por outra do banco ou uma nova que passe no filtro do §3.
- Pedido do Lucas continua passando na frente de tudo.

## 2. Famílias
H (história, 45 a 65 s):
| família | o que é | exemplo |
|---|---|---|
| H-REGRAS | terror de regras: o novato recebe a lista de regras do lugar; uma regra é quebrada; virada | regras do porteiro da noite do condomínio |
| H-LENDA | lenda urbana do Brasil e do mundo, contada no mundo do público | Loira do Banheiro na firma, a carona da estrada |
| H-CLASSICO | conto de terror em domínio público, recontado | A Pata do Macaco, Dorian Gray com filtro |
| H-MITO | mitologia grega, nórdica, egípcia antiga, folclore japonês: como narrativa antiga | Midas abraça a filha, Orfeu no último degrau |
| H-MISTERIO | mistério real com 2 fontes e virada verdadeira | Mary Celeste, faroleiros de Flannan |
| H-MUNDO | um mundo com UMA regra física ou social e gente vivendo nele | o ar some 5 s todo dia ao meio-dia |
| H-RELEITURA | premissa de filme ou livro famoso relida em outro lugar | Feitiço do Tempo no dia da prova |
C (conhecimento, 18 a 26 s em loop enquanto durar o E4):
| família | o que é | exemplo |
|---|---|---|
| C-ESE | "e se" físico, com a parte especulativa marcada | e se o oxigênio sumisse 5 s; átomos 1% maiores |
| C-TELA | o filme/desenho x a verdade | o raptor de Jurassic Park era do tamanho de um peru |
| C-MITO | mito por trás de palavra ou coisa do dia a dia | o gato e a corrente do Fenrir; pânico vem de Pã |
| C-CORPO | o corpo de quem assiste no limite | 11 dias sem dormir; você fica cego a cada piscada de olho |
| C-MISTERIO | mistério famoso resolvido em 20 s | o Bloop era gelo |
| C-PARADOXO | experimento mental que dá briga nos comentários | navio de Teseu, Monty Hall |
| C-COTIDIANO | a curiosidade do dia a dia que já fazíamos | no máximo 1 a cada 3 C |

Transcender (regra, não enfeite): os exemplos do Lucas são o piso. Para cada pauta nova, cruze uma família com o mundo do público (condomínio, firma, grupo da família, ônibus, mercado, vó) ou com outra família (mito + gato; clássico + filtro de celular; regras + WhatsApp). Família nova pode nascer (ex.: "objetos amaldiçoados", "experimentos reais assustadores", "linha do tempo de um lugar"); registre-a em kit/pauta.py (FAMILIAS) e aqui.

## 3. Filtro "chama atenção" (obrigatório para H e C)
Notas de 0 a 2, escritas no roteiro.json:
1. aposta: o que está em jogo é vida, medo, mistério, o impossível ou o corpo de quem assiste (0 = fome leve, gentileza, mal-entendido);
2. provado: a família ou a premissa já prende em público (lenda/obra que todo mundo conhece, referência com muitas views, "e se" famoso) (0 = ninguém conhece);
3. nome: o público reconhece o nome ou a premissa em 1 segundo (Loira do Banheiro, Medusa, Jurassic Park, oxigênio);
4. bar: contada em 1 frase numa mesa de bar, todo mundo cala para ouvir o resto;
5. virada: a virada muda o sentido e dá vontade de comentar ou mandar.
Passa com 7 ou mais e sem zero em "aposta" nem em "provado". Calibragem: a sopa de pedra dá 2 (0,0,0,1,1) e o cão de Gelert, 4 (1,0,0,1,2): os dois reprovam. Reprova direto: fábula com lição como clímax, "história de bondade" sem perigo nem mistério, lenda que precisa ser explicada antes de prender.

Bloco no roteiro.json (o `kit/gancho.py` cobra para H e C; falta ou nota baixa = FALHA):
```
"pauta": {"id": "h-regras-porteiro", "familia": "H-REGRAS",
          "atencao": {"aposta": 2, "provado": 2, "nome": 1, "bar": 2, "virada": 2}}
```
Pauta fora do banco: `"id": "nova:<slug>"` e `python3 kit/pauta.py add '<json>'` no mesmo dia. Pedido do Lucas que repete família: `"pedido_lucas": true`.
Série com parte 2 (E6 do ciclo 07, "O mundo dos 5 segundos", a partir de 12/12): também leva o bloco "pauta" (família H-MUNDO, id `nova:<slug>` na 1ª parte); o campo "serie" do roteiro libera a repetição de família entre as partes.

## 4. Rotação
- H: família diferente dos 3 últimos H. C: diferente dos 2 últimos C, e o C-ESE volta sempre que não apareceu nos 2 últimos C (mundos com regra toda semana).
- Dentro da família, a primeira livre do banco; o Diretor pode pular uma que não fecha com o motor do dia (ex.: bicho novo sem folha de poses) e anota o motivo no handover.
- Carteira diária (06_CRESCIMENTO) continua: o campo "aposta" de cada pauta é sugestão; o dia ainda precisa de 1 ousado.
- Ao pôr o vídeo na fila: `python3 kit/pauta.py usar <id> <AAAA-MM-DD>` e commit do banco.

## 5. Direitos (decisão do Lucas, 02/12, substitui a trava de nomes do 08 §1)
- PODE citar pelo nome, na fala, no título e no texto da tela: marcas, apps, filmes, livros, personagens, conceitos e pessoas conhecidas do público ("Spotify", "Jurassic Park", "Slender Man", "Feitiço do Tempo").
- NÃO PODE: copiar texto da obra, usar trecho de vídeo, música ou áudio, logo, ou desenhar o personagem igual ao original (traço, roupa, cores marcantes); nem recontar uma obra protegida cena por cena. Releitura = premissa e virada próprias.
- Domínio público (Poe, Wilde, Stevenson, Irving, Jacobs, Collodi, mitos, lendas) pode ser recontado à vontade, com palavras nossas.
- (22/12) Política, religião e futebol liberados (REGRAS §2.4); a linha abaixo sobre mitologia segue como cuidado. Mitologia como história antiga (sem culto, oração, nem "isso é verdade"); fora: religiões vivas (orixás, deuses hindus, santos). Nada de "o universo foi ajustado por alguém" no C-ESE: fica na física.
- Terror leve: arrepio e virada, sem sangue, corpo, gore, suicídio ou criança em perigo realista. Lenda contada como lenda ("dizem que"); mistério real com 2 fontes em fatos.md; "e se" marca o que é cálculo e o que é chute.

## 6. Reabastecer (G1)
- Diário: `python3 kit/pauta.py livres`. Família com menos de 2 livres: o G1 (Gemini com busca) traz 3 pautas novas dela, com a prova (link e views da referência ou por que o público conhece), e o Diretor adiciona as que passam no §3.
- Semanal (domingo): 10 pautas novas no total, pelo menos 2 de família nova ou cruzada (transcender), e a leitura de quais famílias renderam mais views e curtidas (vira peso na rotação depois de 2 semanas de dados).
- A pesquisa de 02/12 (base deste banco): blogs de nichos de Shorts apontam terror de regras, histórias reais "inexplicáveis", creepypasta e "e se" entre os que mais rendem, com estrutura setup, escalada, virada e finais que pedem parte 2 (eliro.pro, fluxnote.io, kineclip.com; sem números confiáveis de retenção). No Brasil, lendas locais contadas com detalhe cinematográfico e "será que é real?" criaram audiência rápido (O Liberal; Fast Company Brasil 30/10/2026). As listas virais do "oxigênio por 5 segundos" afirmam coisas sem base (concreto desabando, ozônio sumindo em 5 s): a nossa versão corrige o viral, o que vira o gancho.
