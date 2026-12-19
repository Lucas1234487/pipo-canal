# Licenças da mídia pronta dos longos (item 4 do A FAZER)

> **19/12 (Lucas: "Tudo liberado os bancos de imagem").** Nova categoria `BANCO` no `kit/licencas.py`: Pexels, Pixabay, Unsplash, Coverr e Mixkit, com `banco`, `data` (AAAA-MM-DD do download), `fonte_url` na página do item no próprio banco e `licenca_url` ou `licenca_texto` guardados. Continuam proibidos: Giphy, Tenor, imagem do Google sem licença na página de origem e ESA (CC BY-SA 3.0 IGO). Exemplo: `python3 kit/licencas.py adicionar <pasta> --id p1 --arquivo raio.mp4 --url https://www.pexels.com/video/... --autor X --licenca Pexels --banco pexels --data 2026-12-19 --licenca-url https://www.pexels.com/license/`. Atenção do Pexels: nada de pessoa identificável em contexto negativo nem sugestão de endosso.

Pesquisa de 07/12/2026. Regra do Lucas: só entra mídia de **domínio público (PD), CC0 ou CC BY (com crédito na descrição)**. Regras LM1 a LM4 em `docs/sistema/roteiro/nucleo_longo.md`. Os pacotes 3D/SFX/música CC0 já usados continuam em `assets/LICENCAS.md`.

## Princípio: a licença vale para o ITEM, não para o site
Todo acervo abaixo mistura itens próprios com itens de terceiros. Conferir a licença na página do item e anotar a URL dela. Sem licença clara na página, não entra.

## Fontes recomendadas
| Tipo | Fonte | O que costuma valer | Cuidados |
|---|---|---|---|
| Imagem/vídeo/áudio | Wikimedia Commons | PD, CC0, CC BY, CC BY-SA (esta fica FORA) | Filtrar por licença em cada arquivo; a página mostra a licença e o autor. Pode ter pessoa identificável ou marca (ver armadilhas). |
| Imagem/vídeo | NASA (images.nasa.gov, nasa.gov) | em geral sem copyright nos EUA | Logo/insígnia NASA não é PD; imagens de terceiros vêm marcadas com o dono; pessoa identificável em uso comercial exige cuidado. Fonte: [NASA Media Usage Guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/) (consultada em 07/12/2026). Não sugerir endosso da NASA. |
| Imagem/vídeo | NOAA, USGS, outras agências federais dos EUA | obras do governo federal: PD | Fotos de terceiros dentro do acervo; conferir o crédito de cada item. |
| Imagem/mapa/áudio | Library of Congress (loc.gov) | cada item tem "Rights and Restrictions" | "Sem restrição conhecida" não é garantia; usar só itens marcados PD ou sem restrição e anotar o texto. |
| Vídeo antigo | Internet Archive (Prelinger Archives e outros) | Prelinger: filmes sem restrição de copyright (PD / CC0 no item) | Cada item do Archive tem a própria licença; outros uploads podem ser protegidos. Trilha sonora ou trecho de terceiros dentro do filme pode ser protegido. |
| Imagem | Smithsonian Open Access | CC0 nos itens marcados "CC0" | Só os itens com a marca CC0; o restante do acervo não é aberto. |
| Imagem/vídeo | Pixabay, Pexels | licença própria (não é CC): uso comercial permitido, crédito opcional | Não revender sem alteração; pessoas, marcas e obras de arte aparecem protegidas por outros direitos; Pixabay avisa isso na própria [licença](https://pixabay.com/service/license/) (consultada em 07/12/2026). Itens antigos do Pixabay (antes de 09/01/2019) são CC0. Guardar print/URL da página, porque a licença própria pode mudar. |
| Efeitos sonoros | Freesound (filtrar CC0) | CC0, CC BY ou CC BY-NC conforme o som | Filtrar por **CC0**; CC BY só com crédito; **CC BY-NC é proibido** (canal é monetizado). Conta necessária para baixar. |
| Música | YouTube Audio Library | feita para uso em vídeos do YouTube | Ler a licença de cada faixa (algumas pedem crédito, que vai na descrição). Só vale dentro do YouTube; nas versões para Instagram/Facebook, tratar como sem licença e usar CC0 do `assets/musica/`. |
| Música | Kevin MacLeod (Incompetech), Scott Buckley e similares | CC BY com crédito exato | Seguem pedindo o formato de crédito do site; faixas CC BY podem receber claim do Content ID mesmo com crédito (ver armadilhas). |
| Música/SFX | OpenGameArt filtrado em CC0 | CC0 | Já usado no repo (`assets/musica/`, `assets/sfx/`). |

## Armadilhas
1. **CC BY-NC e CC BY-ND:** NC proíbe uso comercial (canal monetizado conta como comercial). ND proíbe modificar (cortar, legendar, recolorir). Ambos FORA.
2. **CC BY-SA:** exige licenciar a obra derivada com a mesma licença. Decisão do Lucas: FORA.
3. **"Free" não é CC:** "royalty free", "free download", "grátis para uso pessoal", banco de sites de wallpapers e "achei no Google" não são licença. Sem página de licença clara, fora.
4. **Content ID em música "livre":** o YouTube gera claims automáticos quando o arquivo bate com uma referência; claim não é strike, mas a receita do vídeo pode ir para o titular. Isso acontece até com CC BY e com bibliotecas de royalty-free que alguém registrou. Fontes: [Learn about Content ID claims](https://support.google.com/youtube/answer/6013276) e [Content eligible for Content ID](https://support.google.com/youtube/answer/2605065) (consultadas em 07/12/2026); o próprio Scott Buckley avisa que pode haver claim indevida e oferece formulário de liberação ([scottbuckley.com.au](https://www.scottbuckley.com.au/library/copyright-claims-release)). Mitigação: preferir música CC0 do repo; guardar a URL da faixa e a licença para contestar; checar o vídeo no modo privado antes de publicar (portão do `guardrails`).
5. **Pessoas:** imagem PD/CC0 de pessoa viva identificável pode violar direito de imagem/publicidade no uso comercial (a NASA avisa isso). Herdeiros de falecidos às vezes mantêm o direito. LM3: sem pessoa viva identificável; figuras históricas só em fotos antigas claramente PD e sem sugerir endosso.
6. **Marcas e logos:** logo, produto em destaque, arquitetura/obra de arte protegida, personagem de desenho. Cortar ou evitar. O logo da NASA não é PD.
7. **Obras de terceiros dentro do item:** trilha de filme antigo, quadro na parede, música tocando ao fundo, texto de legenda. A licença do item pode não cobrir isso.
8. **Licença muda ou some:** guardar URL da licença e data de conferência (campo `licenca_url` e `onde_usa`); sem print no `licencas.json`, pelo menos a URL permanente.
9. **Acervo x item:** NASA, NOAA, LoC, Smithsonian, Commons e Archive têm itens de terceiros com outra licença (LM3).
10. **Origem não é autoria:** quem carrega no Commons pode não ser o detentor (foto "own work" falsa). Preferir itens de instituições e com fonte rastreável.
11. **Remix e IA:** imagem gerada por IA ou editada de PD continua exigindo a licença da base se for CC BY.

## Como creditar (CC BY)
Padrão TASL: **T**ítulo, **A**utor, **S**ource (fonte/URL), **L**icença com link. Exemplo: `"Volcano" by Jane Doe, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), via Wikimedia Commons.` O crédito vai na descrição do YouTube (bloco "Credits:") e, se a rede permitir, na descrição das versões PT. PD e CC0 não exigem crédito; colocar mesmo assim quando o acervo pedir cortesia (NASA, Smithsonian, LoC), sem sugerir endosso. Indicar se houve modificação (CC BY 4.0 pede).

## Registro por vídeo (kit/licencas.py)
`<pasta do vídeo>/licencas.json`, lista de itens `{id, arquivo, fonte_url, autor, licenca, licenca_url, onde_usa, credito}`, com `licenca` = `PD`, `CC0` ou `CC-BY-x.x`.
```
python kit/licencas.py adicionar <pasta> --id m1 --arquivo cap2_vulcao.mp4 --url <página do item> --autor "Jane Doe" --licenca "CC BY 4.0" --licenca-url <link da licença> --onde-usa "cap 2" --credito "<TASL>"
python kit/licencas.py validar <pasta>     # sai 1 se licença proibida, CC BY sem crédito/autor/licenca_url, id repetido, URL inválida
python kit/licencas.py creditos <pasta>    # bloco "Credits:" para colar na descrição
```
`adicionar` recusa e não grava item com licença proibida. Teste: `python -I kit/testes/test_licencas.py`.

## Checklist antes de publicar um longo
- [ ] Cada mídia pronta tem item em `licencas.json` e `validar` sai 0.
- [ ] Licença conferida NA PÁGINA DO ITEM, hoje; URL da licença anotada.
- [ ] Nenhum NC, ND, SA, "free" sem licença, nem print de site comercial.
- [ ] Sem pessoa viva identificável, logo, marca em destaque, obra protegida no quadro.
- [ ] Sem trilha ou trecho de terceiros dentro de vídeo de acervo (Prelinger, NASA).
- [ ] Música: faixa CC0 do repo ou YouTube Audio Library; se CC BY, crédito exato no bloco.
- [ ] Bloco `creditos` colado na descrição (EN) e na versão PT.
- [ ] Vídeo testado em privado, sem claim do Content ID; se houver claim, guardar a prova da licença para contestar.
- [ ] A mídia ilustra, não é fonte (LM4).
