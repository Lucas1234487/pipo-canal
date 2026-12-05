# Lote dos 18 estilos (pedido do Lucas, 05/12/2026 19h18: "quero todos de uma vez")

Fonte da verdade: docs/sistema/10_ESTILOS_VISUAIS.md (descrição, combina com, técnica 2D) e kit2d/estilos/estilos.json.
6 agentes Sonnet, UM DE CADA VEZ (nunca em paralelo), 3 estilos cada. Orçamento: ~150 mil tokens por agente. Nada de render de vídeo inteiro: prévia de 4 s.

## Agente 1 faz também a INFRA (antes dos estilos dele)
1. `kit2d/estilos/__init__.py`: `carregar(id)` devolve o módulo; contrato de cada módulo:
   - `PALETA` (lista de cores), `FONTE` (nome/peso), `fundo(ctx, t, cena)` desenha o fundo do estilo ligado a cena["lugar"], `pos_camada(ctx, t, camada)` aplica textura/sombra/acabamento por camada (fundo, personagem, primeiro plano), `TRILHA` (caminho em assets/musica ou "procedural:<clima>"), `SFX` (dict evento -> caminho em assets/sfx ou "procedural:<nome>" de kit/sfx_procedural.py), `ACESSORIO_PIPO` (nome padrão, ex.: "chapeu_pirata").
2. Gancho no motor: cenas.json com `"estilo": "<id>"` (topo do arquivo) faz o kit2d/render2d.py chamar `fundo` e `pos_camada` do estilo; sem `"estilo"`, comportamento atual ("pipopop"). Não quebrar nenhum episódio antigo (rodar os testes existentes de kit2d/testes).
3. `kit2d/estilos/acessorios.py`: acessórios da Pipo desenhados em 2D por cima do MESMO modelo da Pipo (ela nunca muda de forma, cor ou traço): função `desenhar(ctx, nome, ancora_cabeca, escala)`. Cada agente acrescenta os acessórios dos estilos dele.
4. MÚSICA AMBIENTE DE LEVE em TODOS os vídeos (pedido do Lucas): em `kit/sfx_procedural.py` um `trilha(..., clima="ambiente_<nome>")` sem bateria (pad, drone suave, textura) e em `kit/compose.py` e `kit/faixa_en.py` a trilha SEMPRE presente, baixa (ganho padrão ambiente: sob a voz ~ -28 dB, sem voz ~ -22 dB; o ducking atual continua), escolhida por `TRILHA` do estilo. Música de assets só com licença em assets/LICENCAS.md/proveniencia.tsv (CC0 ou equivalente). Teste: prévia com voz de teste mostrando que a música não cobre a fala.
5. Veja os efeitos que já temos antes de criar: assets/sfx/ (20 pastas, proveniencia.tsv) e kit/sfx_procedural.py (pop, whoosh, ding, boing, riser, thump, click, squish, vinheta, zumbido, tapa, folha, riscar, tum, pagina_pop). Reaproveite; crie procedural novo só se faltar.

## Por estilo (todos os agentes)
- Pesquisa rápida (WebSearch, 2 a 3 buscas) de como o estilo é feito em animação 2D; anote 3 traços que o tornam reconhecível em `docs/pesquisa/estilos/<id>.md` (com fontes).
- `kit2d/estilos/<id>.py` cumprindo o contrato. O que é 3D nas referências vira 2D (camadas, parallax, sombra, desfoque, isométrico).
- Trilha ambiente e efeitos do estilo ligados no módulo (TRILHA, SFX). Ex.: mapa_antigo = mar e madeira rangendo + pad de aventura; vhs = chiado de fita + drone grave (arrepio leve, nunca gore); giz = giz riscando; papel = papel amassando/recortando.
- Acessório da Pipo do estilo em acessorios.py.
- Prévia: `kit2d/testes/estilo_<id>/previa.jpg` (1 quadro 720x1280 com fundo + Pipo com acessório + 1 objeto em primeiro plano, nada flutuando, sombra) e `previa.mp4` de 4 s com a trilha.
- Teste `kit2d/testes/estilo_<id>/teste.py` (gera a prévia sem erro, confere tamanho e que a Pipo está no quadro).
- `kit2d/estilos/estilos.json`: `"implementado": true`, `"trilha"`, `"sfx"`, `"acessorio_pipo"`.
- Commit por estilo na main com a mensagem "estilo <id>" e push (git -c push.negotiate=true push). Nunca segredo no git.

## Divisão
- A1: INFRA + papel_recortado, quadro_investigacao, mapa_antigo (base: kit2d/mapa.py, kit2d/navio.py)
- A2: vhs_analog_horror, giz_lousa, livro_popup
- A3: teatro_sombras, hq_quadrinho, aquarela
- A4: vaso_grego, isometrico_lofi, espaco_3d
- A5: maquete, neon_cinema, caderno_checklist
- A6: infografico_vintage, fliperama_8bit, massinha

## Fim (orquestrador)
Rodar todos os testes (kit/testes/test_guardas.py e kit2d/testes/estilo_*/teste.py), montar `kit2d/testes/estilos_mosaico.jpg` com as 19 prévias lado a lado, atualizar 10_ESTILOS (tudo implementado), handover curto em orion-video/HANDOVER_ESTILOS.md com custo (tokens por agente) e o que ficou fraco, push. Mensagem ao Lucas (até 6 linhas) com o caminho do mosaico no GitHub.
