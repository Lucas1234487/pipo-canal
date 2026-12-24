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
