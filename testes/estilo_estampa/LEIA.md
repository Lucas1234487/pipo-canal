# Estilo "estampa viva" (teste, 24/12/2026)

`teste_raio.mp4`: 16 s, 1080x1920, 30 q/s, em loop ("...porque" emenda em "o ar em volta de um raio"). Teste: não está na fila nem agendado. Short avulso: sem pedido de curtir.

## Refazer
`python3 render.py config_raio.json teste_raio.mp4 2` (2 processos: cerca de 2,5 a 4 min, perto de 0,4 s de CPU por quadro; a voz fica guardada em /tmp).

## Reusar em outro tema
Copie `config_raio.json` e troque:
- `atos`: tempos, palavra gigante e paleta de cada cena. Os nomes dos atos ficam (carrega, ferve, aperta, silencio, explode, volta): câmera, corpo, aura, Pipo e trilha seguem os tempos deles;
- `paletas`, `voz.falas` (tempo e texto), `destaques`, `assinatura`;
- `figura`: faça um JSON como `figuras/hercules.json` (contorno, braço, ombro, cotovelo, olhos) e rode `python3 recorte.py figuras/nova.json obra.jpg`.
- Ainda presos a esta figura, em `estampa.py`: regiões que o vento move (`deforma`), pano da cintura (`pano`) e enquadramentos (`cam`).

Arquivos: `estampa.py` (imagem), `som.py` (trilha, efeitos, voz, legenda), `render.py` (junta tudo), `recorte.py` (figura).

## Regras do estilo
- Um só clarão em preto e branco, de 2 quadros iguais; no estouro, os raios são redesenhados 3 vezes por segundo. Contagem nossa, aproximada: até 3 clarões por segundo. Não é laudo: antes de publicar, passar num teste de fotossensibilidade (PEAT ou Harding).
- 2 a 3 cores fortes por cena, silêncio antes do estouro, Pipo pequena no fundo.

## Fato (conferido em 24/12/2026)
Ar em volta do raio perto de 30 mil °C, umas 5 vezes a superfície do Sol; o trovão é a onda de choque desse ar se expandindo.
- NOAA SciJinks: https://scijinks.gov/lightning/ (30.000 °C, 5 vezes, expansão explosiva)
- NWS: https://weather.gov/safety/lightning-temperature (50.000 °F, 5 vezes) e página de treino https://www.weather.gov/source/zhu/ZHU_Training_Page/lightning_stuff/lightning2/thunder.html (30.000 °C, onda de choque)
- National Geographic: https://www.nationalgeographic.com/environment/article/lightning (50.000 °F, 5 vezes)
- Divergência: a página do NSSL/NOAA (https://www.nssl.noaa.gov/education/svrwx101/lightning/) fala em cerca de 18.000 °F. Por isso a fala diz "cerca de".

## Licenças
- Figura: "The Great Hercules", Hendrick Goltzius, 1589, Art Institute of Chicago 2023.1212, marcada como domínio público na API do museu. Recorte, pano da cintura e braço articulado são nossos.
- Efeitos: CC0 de `assets/sfx` (ver `assets/LICENCAS.md`). Trilha, estouro e estalos: feitos por código em `som.py`. Tum-pim, marca e Pipo: do canal.
- Letras: Archivo e IBM Plex Mono, as duas OFL.
- Voz: Antonio (edge), por `kit/tts.py`.

# Versões seguintes (24/12/2026)
`config_*.json` tem "cena" (a classe em `cenas.py`), "golpes" ([tempo, força]) e "som" (a trilha de `som2.py`). `estampa2.py` traz as peças do exagero: ecos da figura, anéis de contorno, letras que pulam na batida, câmera que gira e Pipo com pose livre. `python3 clarao.py video.mp4` conta os clarões (aproximado, não é laudo). Com 1 processo, cada vídeo leva perto de 6 min.

## raio_v2.mp4
`python3 render.py config_raio_v2.json raio_v2.mp4 1`. Mesmo texto, voz, figura, fato e licenças do teste_raio. Clarões: até 2,5 por segundo em 25% da tela.

## confronto.mp4 (cachalote x lula-gigante)
`python3 render.py config_confronto.json confronto.mp4 1`. Cena em `confronto.py`: a classe `Bicho` deforma qualquer gravura recortada, e a divisa rasgada no meio da tela é desenho nosso. Clarões: até 2 por segundo.
Fatos (lidos na página em 24/12/2026):
- cicatrizes redondas das ventosas: Smithsonian Ocean, https://ocean.si.edu/node/108265, e AMNH, https://amnh.org/explore/news-blogs/on-exhibit-posts/giant-squid-and-sperm-whale
- bicos no estômago do cachalote, principal predador dela: AMNH (mesma página) e Smithsonian Magazine, https://www.smithsonianmag.com/science-nature/the-giant-squid-dragon-of-the-deep-18784038/
- ninguém nunca viu o encontro: AMNH (mesma página) e https://www.amnh.org/explore/videos/exhibits/the-squid-and-the-whale-evidence-for-an-epic-encounter. As duas são do mesmo museu; uma busca por filmagem de 2025 e 2026 não achou registro.
- a cena da luta é ilustração.
Obras: cachalote, Wellcome Collection V0021599, Public Domain Mark (https://wellcomecollection.org/works/butfpab8); lula e bico, pranchas XX e XVIII de A. E. Verrill, 1879, Internet Archive cephalopodsofnor01verr, marcado NOT_IN_COPYRIGHT. Braços da lula, ventosas e marcas na pele são desenho nosso por código.

Aviso (24/12): o Lucas reprovou o confronto cachalote x lula, por falta de conteúdo e de luta. Não usar nem publicar.

## duas_forcas.mp4 (gravidade x pressão dentro do Sol, 24 s)
`python3 render.py config_duas_forcas.json duas_forcas.mp4 1` (cerca de 15 min com a máquina dividida). `boneco.py` corta a gravura em partes com eixo próprio (clava, braços, cabeça, tronco; ver `figuras/*_partes.json`), e a luta está nas tabelas `BRIGA_G`, `BRIGA_P` e `ATAQUES` de `duas_forcas.py`.
Cada golpe é um passo do ciclo: a gravidade esmaga (o espaço afunda e puxa tudo) > o centro esquenta > núcleos se fundem (três socos) > a pressão empurra (ondas de calor) > o Sol incha e esfria > a gravidade aperta de novo > pausa escura > empate. Clarões: até 3 por segundo em 25% da tela, no limite.
Fatos (lidos na página em 24/12/2026):
- gravidade para dentro, pressão do gás para fora, equilíbrio em cada ponto: OpenStax Astronomy 2e, https://openstax.org/books/astronomy-2e/pages/16-3-the-solar-interior-theory
- centro a 15 milhões °C, e a fusão cria a pressão que impede o colapso: NASA, https://science.nasa.gov/sun/facts
- se incha, esfria e a fusão cai; se contrai, esquenta e a fusão sobe: Ohio State, https://www.astronomy.ohio-state.edu/~pogge/Ast162/Unit2/energy.html
- cerca de 4,6 bilhões de anos: ESA, https://www.esa.int/Science_Exploration/Space_Science/The_Sun, e Planetary Society, https://www.planetary.org/worlds/the-sun. A NASA arredonda para 4,5.
- a luta com inchaço grande é ilustração: no Sol real o ajuste é pequeno e contínuo. A malha é imagem da gravidade, não desenho em escala.
Obras (domínio público na API do Art Institute of Chicago): "Hercules Killing Cacus", Hendrick Goltzius, 1588 (id 6135); "Hercules on the Pyre", Gabriel Salmon, c. 1528 (id 20488). Só o busto foi usado.

## fraco_ao_forte.mp4 (Mílon de Crotona, 24 s)
`python3 render.py config_fraco_ao_forte.json fraco_ao_forte.mp4 1` (cerca de 8 min). Os levantamentos estão na tabela `LEV` de `milon.py`; a lente das fibras é `fibras`. Clarões: até 2,5 por segundo em 25% da tela.
Fatos (lidos em 24/12/2026):
- a lenda: Quintiliano, Institutio Oratoria 1.9.5, https://cts.perseids.org/read/latinLit/phi1002/phi001/perseus-eng2/1.9.5-1.10.3 (carregava o bezerro todo dia e acabou carregando o touro). Também em https://en.wikipedia.org/wiki/Progressive_overload. A fala diz "diz a lenda" e "o touro é lenda".
- sobrecarga progressiva, aumento gradual da exigência para o corpo seguir se adaptando: NASM, https://www.nasm.org/resource-center/blog/training/progressive-overload-explained-programming-progress-for-every-client, e Cleveland Clinic, https://health.clevelandclinic.org/progressive-overload
- a carga aciona sinais que aumentam a proteína e engrossam a fibra: revisão https://pmc.ncbi.nlm.nih.gov/articles/PMC5983156; tensão mecânica como motor do crescimento: revisão https://pmc.ncbi.nlm.nih.gov/articles/PMC8769283. Das duas foi lida só a primeira parte (100 mil caracteres).
- limites: a primeira revisão diz que o caminho exato da carga até o crescimento ainda não está claro. Força também vem de adaptação do sistema nervoso, que ficou de fora. A lente é ilustração. Não é conselho de treino.
Obras:
- homem: "Hercules Carrying the Columns of Gades", Hans Sebald Beham, 1545, https://www.artic.edu/artworks/42663; novilho: "Young Bull", Albrecht Dürer, c. 1496, https://www.artic.edu/artworks/23506; touro: "The Bull", Paulus Potter, 1650, https://www.artic.edu/artworks/72. As três constam como domínio público na API do Art Institute of Chicago; a página de cada obra não abriu na conferência.
- bezerro: litografia de H. Walter, 1822, https://wellcomecollection.org/works/jgfwa4kg; boi: xilogravura a partir de C. Gessner, 1551/1554, https://wellcomecollection.org/works/vaf9jtda. Public Domain Mark, lido na página da Wellcome Collection.
- nuca e pescoço do homem foram completados por nós (a coluna os cobria na gravura).

## Ajuste no raio_v2.mp4
O corte de 9 a 9,5 s, que fechava entre as pernas da figura, virou close do rosto.
