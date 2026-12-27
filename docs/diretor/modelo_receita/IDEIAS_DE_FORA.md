# Ideias de fora para testar ou medir (26/12, 20h46)

> Segunda leva, com livros, política e marcas, já medida: `LIVROS_POLITICA_MARCAS.md`.

Pedido do Lucas: "Assim como tem esse do moneyball, e esses de ML que usamos, faça uma busca extensiva para encontrarmos algo para testar e/ou metrificar". Procurei em esporte, psicologia, cinema, música, ciência, redes e estatística. O que dava para medir com os nossos dados, medi no mesmo dia.

## Passaram: viram régua
| Ideia | De onde vem | O que deu nos nossos dados | Régua ou teste |
|---|---|---|---|
| **Pulo nos 3 primeiros segundos** | Em Stanford, a atividade do cérebro nos 4 primeiros segundos previu views no YouTube (Tong e colegas, PNAS 2020, pmc.ncbi.nlm.nih.gov/articles/PMC7104008) | 83 reels nossos. Pulo abaixo de 34%: 56% passaram de 800 pessoas alcançadas. Acima: 11%. Sorte daria em 0,0%. É o que mais anda junto com alcance (-0,50 descontando a época) | Meta: pulo abaixo de 30%. O cutucador fez 22,4% |
| **O olheiro acerta?** | No Moneyball, o time parou de confiar no palpite dos olheiros | 37 shorts em português com nota do Gemini antes de postar. Nota 7,5 ou mais: 2,05 inscritos e 21 curtidas por vídeo. Abaixo: 0,88 e 12. Sorte daria em 2% e 1%. O perfil que mais acerta curtida é o motoboy de 27 (0,41); o universitário cético quase não acerta (0,09). "Veria até o fim" não acerta nada | **Regra não adotada** (Lucas, 26/12 20h57: "Não sei não em"). Testei 4 cortes em só 37 vídeos, então a chance de sorte é maior que os 2%. Fica em prova: anotar a nota antes de sair, não barrar nada e conferir em 28/01 só com os shorts novos |
| **Mandar para alguém** | O chefe do Instagram diz que envio por alcance é um dos sinais que mais pesam para chegar a quem não segue | 16 envios em 50.642 pessoas alcançadas, em 83 reels. Quase zero. Salvar também anda com alcance (0,30) | Medir envios por mil alcançados. Os 5 de 7 s são o teste: "isso é a cara do fulano". Base: 0,3 por mil |

## Caíram: medi em 7.411 comparações do TikTok e não funcionam no vídeo curto
| Ideia | De onde vem | O que deu |
|---|---|---|
| Assunto comum com uma combinação rara | 17,9 milhões de artigos científicos: esse tipo tem o dobro da chance de virar referência (Uzzi, Science 2013) | Contrário: comum **sem** nada raro 1,08 ± 0,03; comum com par raro 1,01 ± 0,04; incomum 0,95 |
| Diferente na medida certa | 27 mil músicas da Billboard: as um pouco diferentes sobem mais (Askin e Mauskapf, 2017) | Plano: 48,9% e 51,3% (sorte 50%) |
| Explorar muito e depois focar | Artistas, diretores e cientistas entram na fase boa assim (Liu e colegas, Nature Communications 2021) | Plano: 49,6% |

Programas: `codigo/olheiro_gemini.py`, `codigo/nosso_instagram_sinais.py`, `codigo/pc/tres_ideias.py`.

## Para testar ou medir a seguir
| Ideia | De onde vem | Como fazer aqui |
|---|---|---|
| **Azarão precisa arriscar** | Time mais fraco ganha mais quando aumenta a variação, e não quando joga seguro (Skinner, 2011, arxiv.org/abs/1111.0693) | Estamos a 14 vezes das views do caminho dos Shorts. 1 em cada 4 shorts vira aposta diferente de tudo. Julgar pela chance de passar de 3x o costume, não pela média |
| **Teste da distração** | A Vila Sésamo mostrava o programa ao lado de outra tela, anotava quando a criança desviava o olho e refazia o trecho | Antes de publicar um longo, 3 pessoas veem com outra tela do lado. Anotar o segundo em que cada uma olha para fora. Refazer os 2 piores trechos |
| **Vida depois do empurrão** (feito em 26/12: 53 de 65 morrem no dia de pico, ver `LIVROS_POLITICA_MARCAS.md`) | 5 milhões de vídeos do YouTube: a fatia das views no dia de pico separa o que morre (80% ou mais) do que se espalha (Crane e Sornette, PNAS 2008) | Sai de `dados/yt_dias_2026-12-27.json`. Dá para ver quais shorts continuaram vivos e repetir esses |
| **Porcentagem assistida corrigida pelo tamanho** | 5,3 milhões de vídeos: comparar só com vídeos da mesma duração (Wu, Rizoiu e Xie, 2018) | Para os longos, quando tiverem 50 views ou mais |
| **Palavra negativa no título** | 22.743 testes sorteados da Upworthy: cada palavra negativa, +2,3% de clique; cada positiva, -1,0% (Robertson e colegas, 2023) | Efeito pequeno, mas de graça. Combina com o nosso "não" e "nunca" (1,28). Usar nos títulos dos longos |
| **Quantas vezes a aposta vira** | Suspense é a chance de a pessoa mudar de ideia no próximo passo (Ely, Frankel e Kamenica, 2015) | "Samurai contra cavaleiro" com 3 viradas de quem está ganhando |
| **Bola parada** | O Midtjylland, com dados, fez 25 gols de bola parada em 2014-15, 14 a mais que o segundo | A nossa bola parada é a abertura: ensaiar 2 por short, como nas versões A e B |
| **Uma alavanca por vez** | O Duolingo simulou cada alavanca e focou na que mais mexia no total | Feito em `META_MONETIZACAO.md`: a alavanca é o longo |

## Base de comparação para a meta
32,9 milhões de canais com menos de 1.000 inscritos, por 360 dias (vidIQ, setembro de 2026): dos que somaram 52 vídeos ou mais, 30,8% chegaram a 1.000. De 12 a 51, 8,7%. Sem vídeo novo, 0,2%. É relação, não prova de causa.

## Modelo que adivinha título
Em 17.681 testes da Upworthy, modelo de linguagem só com pergunta não passou de 65% ao escolher o melhor de dois títulos. É o mesmo teto do nosso modelo de views. Nota de IA ajuda a escolher, não substitui o teste.
