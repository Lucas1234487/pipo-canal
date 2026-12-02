# Ciclo 03 (02/12): a barreira de ~1,1 mil views no YouTube

Fonte: YouTube Studio, modo avançado, 28 dias (04/11 a 01/12), lido em 02/12 ~12h no Chrome pessoal. Tabela em dados/yt_studio_28d_2026-12-02.csv.

## Números
- 23 shorts 2D/3D com dados: views mediana 1.170 (906 a 1.810). O gráfico diário mostra o mesmo desenho em todos: pico de ~1.200 no dia da postagem e quase zero depois. Não existe 2ª onda.
- 97% das views vêm do feed de Shorts. 43 inscritos.
- Correlação com views (n=23): % visto 0,25; stayed to watch 0,08; duração -0,13; curtidas 0,58 (curtida acompanha view). Nenhuma métrica nossa separa quem fura.
- % visto: mediana 57% nos C/M (n=14), 37 a 47% nos H de 60 s. Duração x % visto: -0,69. O único C/M de 22 s ("60 dias") teve 76,8%.
- Stayed to watch: mediana 52,6% (máximo 67,4%).
- Curtidas: 1,6% das views. Compartilhamentos: 7 em 28 dias no canal todo (um a cada ~4 mil views).
- Media vista: 13 a 35 s.

## Leitura
1. O YouTube entrega o lote de teste e para em todos. Como nenhuma variação nossa muda o resultado, estamos abaixo da régua em todas as frentes ao mesmo tempo, não perto dela em uma.
2. A distância maior está no % visto e nos compartilhamentos. Stayed já está sendo atacado (E3, julgar 09/12).
3. % visto é a alavanca mais mecânica: depende da duração e de o fim emendar no começo. Por isso o E4.
4. Compartilhamento fica para o ciclo seguinte (não dá para mexer em tudo junto).

## Mudança (E4)
C e M com 18 a 26 s e em loop a partir da produção de 03/12. H fica igual (controle). Regras em specs/G2 "CURTO EM LOOP"; guardrails recusa C/M fora de 15-30 s; kit/gancho.py cobra até 62 palavras, fecho morto e o campo "loop".
Critério (julgar 11/12, Studio): mediana de % visto dos C/M >= 80 e ao menos 2 C/M acima de 1,5 mil views em 7 dias. Ver EXPERIMENTOS.md.

## Outros ajustes
- 53 comentários pendentes (primeiros comentários de reels antigos de IG/FB) descartados: a pergunta já sai na legenda (E2) e comentar em reel morto não traz alcance. A vigia não vai mais tentar postá-los.
- O canal ainda tem 2 vídeos longos antigos e pessoais (21 min e 10 min, 0 views). Esconder ou não é decisão do Lucas (apagar coisa pública).
