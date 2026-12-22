# Marca PipoPop · marca d'água, perfil e capa (22/12/2026)

No repo ficam o código, os PNG e os WebM; os .mov (ProRes) e as prévias ficam só na pasta do projeto (pipopop/marca). O código usa a biblioteca das estampas: defina PIPO_LIB_ESTAMPAS se ela estiver em outro lugar.

## FINAL (22/12, 13:34): escolha do Lucas, tudo em `final/`
- Perfil: o Estouro (espiguinha atrás, Pipo pipoca preta na frente) sobre o fundo do perfil PIPO POP (nome em contorno), em amarelo-manteiga. `final/perfil_<conta>.png` em 5 tamanhos (`kit2.py`, opção `final`).
- Marca d'água: a Eco da rodada 3 com o tom amarelado #F2C230 no lugar do vermelho (laço e raios do estouro). `final/marca_animada_eco.webm` e `.mov`, estática do Studio `final/marca_dagua_eco_studio_600.png`.
- Capas: amarelo claro como padrão em todas (`final/*_capa_*.jpg`); a do YouTube em amarelo forte fica como alternativa.
- Prévia: `previa_final.jpg` e `previa_animada_eco.mp4`. Nada subido ainda: espera o sim do Lucas.

## Rodada 3 (22/12, fim da tarde): o que vale agora
- Pedidos do Lucas (13:11): texto "PIPO POP"; no eco, a Pipo antes de estourar é uma espiguinha de milho reconhecível, não o grão; o estouro sincronizado com o FIM do som; iterar com inspiração e revisão.
- Som: `assets/som/pipo_tum_pim.wav` termina em 990 ms (tum em 0, pim em 480 ms, gota invertida até 985 ms). Estouro no quadro 30 (1,000 s a 30 fps). No short, o tum-pim já toca no 0 s (R80), então a marca começa no 0 s.
- Espiguinha desenhada por código (`codigo/espiguinha.py`): grãos em fresta, palha, fios e o laço vermelho da Pipo.
- Animação (`codigo/eco3.py`): um eco da espiguinha sobe de baixo a cada batida (tum, pim, gota) e encaixa nela; no fim do som ela incha, treme e estoura em anéis de pontos; a pipoca entra a 110% e vai a 125% antes de assentar; a marca some de 1,85 s a 2,2 s. Arquivos: `marca_dagua/marca_animada_eco.webm` e `.mov`, prévia `previa_animada_eco.mp4`.
- Estática do Studio: `marca_dagua/marca_dagua_eco_studio_600.png` (espiguinha atrás, Pipo pipoca preta com contorno branco na frente; testada a 70 px).
- Capas e perfis: `kit_v3/` (fundo amarelo-manteiga #F6DE86, Pipo branca à esquerda e preta à direita com sombra chapada, PIPO POP com repetição em contorno, citação em grotesca itálica e tarja mono). YouTube também em amarelo forte. Perfis: ESTOURO (mesma composição da estática) e PIPO POP. Prévia: `previa_kit_v3_perfil_capa.jpg`.
- Duas revisões de design separadas (notas da 2ª: capas 7,5, perfis Estouro e PIPO POP 7,5, estática 7,5, animada 6, depois corrigida).
- Reprovados: `kit/` (capas pretas), `kit_v2/` (POP sem PIPO), `previa_animada_B_eco.mp4` (grão em vez de espiguinha).
- Referências: [ManyPixels, logos de streetwear](https://www.manypixels.co/blog/brand-design/streetwear-logos) (grotesca pesada, preto/branco/vermelho, mascote cartum, marca simples que funciona em tudo) e [Plaid, estudo de animação de logo](https://medium.com/plaid-design/breathing-life-into-threads-a-plaid-logo-animation-case-study-b4710158301d) (revelação em batidas claras, elasticidade sutil, sem exagero de mola).

## Rodada 2 (22/12, tarde): o que vale agora
- Marca d'água escolhida: B Eco, refeita (`codigo/eco_animada.py`). Atrás, a sombra é a Pipo antes de estourar (a espiga, recortada de `assets/marca/avatar_pipo.png` por `codigo/espiga_recorte.py`). No "tum" os ecos da espiga sobem de baixo, da camada de trás para a da frente; no "pim" (480 ms) ela estoura no meio e a Pipo pipoca entra na frente; aos 2 s a marca some (fim em 2,4 s). Arquivos: `marca_dagua/marca_animada_B_eco.webm` e `.mov` (com alfa), `marca_dagua/marca_dagua_B_eco_v2_600.png` (estática para o Studio, 88 KB), prévia `previa_animada_B_eco.mp4` (short de 20/12, que já traz o tum-pim no 0 s).
- Capas e perfis novos em `kit_v2/` (`codigo/kit2.py`): fundo amarelo, Pipo toda branca à esquerda, toda preta à direita, POP no meio com repetição em contorno. YouTube também na versão creme. 3 perfis: DUO, POP (Pipo no lugar do O) e ECO, em 5 tamanhos cada. Prévia: `previa_kit_v2_perfil_capa.jpg`. As capas pretas de `kit/` foram reprovadas.

Pedido do Lucas (22/12, 12:24): marca d'água "mini cinematográfica" no estilo das estampas, com a logo da Pipo toda preta ou toda branca das camisetas; a mesma logo e o mesmo estilo jovem urbano nas fotos de perfil e capa de todas as contas. Nada foi subido em nenhuma rede ou loja: espera o ok dele.

Abra primeiro: `previa_marca_dagua_no_video.jpg`, `previa_animada_C_visor.mp4` e `previa_kit_perfil_capa.jpg`.

## Linguagem (a mesma das coleções AURA e THEIA)
- Logo: a Pipo (pipoca) em silhueta de uma cor só, branca no preto ou preta no creme, com borda da cor do fundo.
- Cores: preto #111112, creme #F2EFE8, 1 destaque vermelho #D7262B (o "REC").
- Luz de cinema em retícula de pontos reais; grotesca larga pesada (Archivo Expanded Black) com repetição em contorno; citação em gótica (UnifrakturCook); rodapé em mono (IBM Plex Mono). Fontes OFL, em `../loja/estampas_aura_v2/fontes`.

## Marca d'água (`marca_dagua/`)
YouTube Studio > Personalização > Branding > Marca d'água do vídeo: quadrada, mínimo 150x150, menos de 1 MB (central de ajuda do YouTube, conferido em 22/12). Os PNG têm 600x600, fundo transparente, 130 a 180 KB.
- `A_holofote`: disco preto com luz em retícula, Pipo branca, aro fino e ponto vermelho. A que mais se lê pequena.
- `B_eco`: só a Pipo branca com a silhueta repetida em contorno atrás (a última em vermelho), sem fundo. A mais "estampa", mas some em fundo claro.
- `C_visor`: quadro de câmera com REC, mira vermelha, luz em retícula, Pipo e PIPOPOP. A mais cinematográfica. Recomendada.
- Animada (para queimar no canto dos vídeos, se ele quiser): `marca_animada_<opção>.webm` (VP9 com alfa, leve) e `.mov` (ProRes 4444 com alfa, para editor). 4 s: a luz acende, a mira fecha, a Pipo entra com um pulinho e o REC fica piscando. A marca d'água do YouTube em si é estática: o Studio não aceita animação.

## Kit de perfil e capa (`kit/`)
| Arquivo | Onde | Medida usada |
|---|---|---|
| youtube_perfil_800.png | YouTube | quadrada; aparece com 98 px |
| instagram_perfil_1080.png | Instagram | quadrada, círculo |
| facebook_perfil_720.png | Facebook | mínimo 360x360, círculo |
| lojas_perfil_1000.png | Uma Penca, Colab55, YouDraw, Redbubble, TeePublic | quadrada (TeePublic pede > 324 px) |
| threadless_logo_500.png | Threadless (logo) | 500x500 |
| perfil_versao_branca_1080.png | alternativa creme com Pipo preta | |
| youtube_capa_2560x1440.jpg | YouTube | 2560x1440, área segura 1546x423 no centro, < 6 MB |
| facebook_capa_1640x624.jpg | Facebook | 2,63:1; no celular corta os lados (centro ~1100 px) |
| redbubble_capa_2400x600.jpg | Redbubble | 2400x600 (4:1) |
| teepublic_capa_2000x600.jpg | TeePublic | maior que 1000x300 |
| threadless_capa_2000x400.jpg | Threadless (cabeçalho) | 2000x400 |
| threadless_social_1200x603.jpg | Threadless (imagem social) | 1200x603 |
| colab55_capa_2560x640.jpg | Colab55 | 2560x640, como a capa já usada lá |
| umapenca_youdraw_capa_2560x640.jpg | Uma Penca e YouDraw | não achei medida oficial: 4:1 genérico, conferir o corte na tela de envio |

Instagram não tem capa.

Fontes das medidas: [YouTube, branding do canal](https://support.google.com/youtube/answer/10456525?hl=en), [Metricool, tamanhos do Facebook](https://metricool.com/facebook-image-sizes/), [Threadless Artist Shops](https://artistshopshelp.threadless.com/article/20-how-do-i-customize-my-artist-shop-s-design), [TeePublic](https://api.teepublic.com/blog/6-ways-to-make-your-store-great), [Icons8 sobre Redbubble](https://icons8.com/blog/articles/redbubble-image-size/).

## Código (`codigo/`)
`base.py` (usa `../loja/estampas_aura_v2/codigo/lib_v2.py`), `marca_dagua.py`, `animada.py [C_visor A_holofote]`, `kit.py [nomes]`, `previa_wm.py`, `folha_kit.py`. Frase das capas: "o mundo é mais estranho do que te contaram." Rodapé: "CIÊNCIA · MITO · HISTÓRIA · VÍDEO NOVO TODO DIA" (trocar em `kit.py`).
