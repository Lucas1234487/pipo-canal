# Batalhas (série em docs/diretor/series/batalhas.md)

Personagens articulados feitos por código, com traço de gravura. Nenhuma obra de terceiros na imagem dos vídeos #1 e #2. O motor de `../estilo_estampa` é importado, não alterado.

- `corpo.py`: músculos em cápsulas 3D, braços e pernas com dois ossos, traço que engrossa na sombra. `cena.py`: planos de câmera, impactos, fumaça, legenda.
- `python3 render.py gelo_vulcao.json saida.mp4` (1 processo, de 10 a 15 min). Com saída `.jpg` e uma lista de segundos, desenha só esses quadros. `python3 confere.py video.mp4 pasta` mede volume e clarões e monta a folha.
- Planos de câmera em `PLANOS`, na classe de cada cena.

Abertura nova (24/12): "mapa" no config diz qual trecho da cena toca em cada momento do vídeo. O quadro 0 já é impacto, depois vem a tela de escolha (`escolha`, na classe) e a explicação; o fim emenda na abertura. `golpes_cena` são os golpes no tempo da cena; `golpes`, os mesmos no tempo do vídeo, para o som.

## gelo_vulcao.mp4 (Batalhas #2, 26 s, loop)
Cadeia: a lava sobe e soca o gelo > o gelo esfria a lava, que vira casca > o calor derrete o gelo > a água se junta em cima da lava > a água cai, vira vapor e explode > a lava se despedaça em cinza.
Fontes (lidas em 24/12/2026):
- gelo aumentou a explosividade e gerou cinza fina em 2010, e os voos pararam na Europa: Smithsonian, https://volcano.si.edu/volcano.cfm?vn=372020 ; vapor da água do degelo deixa a erupção mais explosiva: EARTH, https://www.earthmagazine.org/article/fire-and-ice-produced-eyjafjallas-explosion/ ; gelo que vira vapor na hora e magma em pedacinhos: Science News, https://www.sciencenews.org/article/fire-ice
- água teve influência na primeira fase explosiva: https://pmc.ncbi.nlm.nih.gov/articles/PMC3418519/
- água aquecida pela lava vira vapor e explode, até 1.170 °C: USGS, https://volcanoes.usgs.gov/vsc/glossary/phreatic_eruption.html ; 800 a 1.250 °C conforme a lava: USGS, https://usgs.gov/observatories/calvo/news/how-hot-hot-when-it-comes-volcanoes
- casca: o gelo esfria a superfície da lava depressa, Eos, https://eos.org/articles/eyjafjallajokul-gave-lava-and-ice-researchers-an-eyeful ; a água faz o mesmo, com casca de vidro, NPS, https://www.nps.gov/articles/000/pillow-basalts.htm
Limites: o gelo não é a única causa (gases e química do magma também contam) e gelo muito grosso pode abafar a erupção. Por isso a fala diz "tem vulcão que". A mão que junta e vira a água é ilustração.

## corpo_virus.mp4 (Batalhas #1, 26 s, loop)
Cadeia: o vírus entra na célula e a faz fabricar cópias > a primeira defesa engole o que consegue > ela não reconhece esse vírus, e ele passa > em dias o corpo acha o anticorpo que encaixa > com os espinhos travados, ele não entra na célula e é engolido > fica a memória.
Fontes (lidas em 24/12/2026):
- entra na célula, faz dela fábrica de vírus, macrófago engole, anticorpo neutraliza, memória: Arizona State University, https://askabiologist.asu.edu/sites/default/files/side-pdf/viral-attack.pdf
- anticorpo impede de grudar e entrar e facilita ser engolido, e costuma ser medido depois de uns 7 dias: Medical Microbiology (NCBI), https://www.ncbi.nlm.nih.gov/books/NBK8423/
- primeiros dias sem alvo específico, dias para a resposta específica, memória: Open University, https://www.open.edu/openlearn/science-maths-technology/biology/how-does-the-human-body-fight-viral-infection
- primeira resposta em vários dias, segunda mais rápida: Children's Hospital of Philadelphia, https://www.chop.edu/vaccine-education-center/human-immune-system/how-immune-system-works
- proteína da superfície da gripe usada para entrar na célula: NIAID, https://www.niaid.nih.gov/diseases-conditions/influenza-basic-research
Limites: vírus genérico. "Se ele voltar igual" porque gripe e resfriado mudam. O contador de dias é ilustrativo; varia de pessoa para pessoa. Células T e outras defesas ficaram de fora.

## sol.json e estelar.py (em andamento)
Gravidade x pressão no espaço, com o Sol real. Ainda sem vídeo final; as figuras vão mudar.
- Sol: SDO/AIA 304 e 171, 3/10/2024, https://sdo.gsfc.nasa.gov/assets/img/browse/2024/10/03/ (72 imagens de 2048 px por canal, uma sim, uma não), reduzidas a 1024 px e guardadas em `$SOL_DADOS/0304.npy` e `0171.npy` (padrão `/tmp/sol`, fora do git). Regras: https://sdo.gsfc.nasa.gov/data/rules.php (sem copyright salvo aviso; crédito "Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams"; incentiva uso não comercial e educativo e não fala de uso comercial).
- Terra (`$SOL_DADOS/terra.jpg`): Blue Marble 2007, NASA Goddard/Reto Stöckli, GSFC_20171208_Archive_e002131. A página de regras gerais da NASA não foi lida.
- Estabilidade do Sol e vida na Terra: Planetary Society, https://www.planetary.org/articles/which-stars-could-host-alien-life ; equilíbrio: CSIRO, https://www.atnf.csiro.au/?p=17276 ; o resto está no LEIA de `../estilo_estampa`.

## Licenças
Imagem, trilha e golpes: nossos, por código. Efeitos: CC0 de `assets/sfx` (ver `assets/LICENCAS.md`). Letras: Archivo e IBM Plex Mono (OFL). Voz: Antonio (edge), por `kit/tts.py`. Pipo, marca e tum-pim: do canal.
