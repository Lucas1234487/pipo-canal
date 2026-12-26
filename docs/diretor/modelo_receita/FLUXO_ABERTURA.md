# Fluxo de criação da abertura (v1, 25/12/2026)

Do fato ao short, usando o `PADRAO.md` v1.3. Vale para short novo e para corte de longo. É guia, não trava: ideia boa que foge daqui pode passar, desde que isso fique anotado.

## 1. Escolher o assunto
- A pessoa já pensa nisso, já ouviu isso ou já passou por isso. Fato solto ("você sabia que...") não passa.
- Tem dois lados em cena: quem ameaça e quem vai levar.
- Tem uma virada verdadeira, que começa com "só que...".
- Duas fontes para cada fato, antes do roteiro.

## 2. Escrever 3 aberturas, cada uma com um tipo de frase
Tipos que mais seguram: "eu tentando...", fala de alguém entre aspas, "todo mundo / toda vez / ninguém", "quando... até que...", pergunta, "se...". Conferir com `python3 kit/padrao.py --frase "..."`.
- Sem número, sem data, até 15 palavras, no alto da tela.
- Não entrega a resposta. O título também não.

## 3. Escolher a receita
Uma das dez do `PADRAO.md`. Não repetir a receita nem o tipo de frase dos dois últimos shorts. Precisa de 5 dos 8 itens ou mais.

## 4. Desenhar os 5 primeiros segundos
| Tempo | Imagem | Som |
|---|---|---|
| 0,0 s | os dois personagens, frase no alto, algo prestes a acontecer | já alto, sem crescer |
| 0 a 0,3 s | gesto começando | alguém fala, rápido |
| 0,5 a 1 s | o gesto para no meio | primeira pancada |
| 1 a 2,5 s | parado, tensão | mais baixo que o começo |
| 1,5 a 3 s | **arranque** | pancada junto |
| até 4 s | primeira troca de cena | sem buraco na fala maior que 0,8 s |
| 4 a 5 s | **virada**, com algo mexendo | "só que..." |
| depois | número, se houver, escrito e não falado | narração rápida |

O desfecho do gesto só vem depois da virada.

## 5. Conferir antes de mostrar ao Lucas
1. `python3 kit/padrao.py fila/<pasta>` e `python3 kit/guardrails.py fila/<pasta>`.
2. Quadros de 0, 1, 2, 3 e 4,5 s lado a lado: dá para entender sem som? A frase se lê no celular?
3. Lugar na base (`codigo/quem_fica/nossos_nota.py`): abaixo de 60, refazer a abertura antes de renderizar o resto. Referência: escola 87 a 90; mediana dos nossos publicados, 64.

## 6. Publicar e aprender
- `meta.json` leva `"padrao": {"frase", "versao", "receita", "itens", "opcionais"}`.
- Medir com 40 h: pulo no Instagram, "quantos ficaram" no YouTube. Com a curva da semana: quem passa do 5º ao 10º segundo.
- A cada 8 shorts, refazer a conta com os nossos números. O que não se repetir em casa sai do padrão, mesmo que funcione na base.
