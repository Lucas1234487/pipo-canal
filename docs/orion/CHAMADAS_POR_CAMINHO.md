# Chamadas por caminho

Gerado em 01/01/2027 a partir do `main` c7255a8, por busca de texto. Inclui programas de `kit/` e `kit2d/`, testes, textos de rotina em `docs/diretor/prompts/`, as skills pipo-* e as rotinas ligadas na nuvem. Não inclui o que o computador que publica chama por conta própria nem o ofício no orion-vida. Linha que só cita o caminho num comentário também aparece: confira antes de mover.

| caminho | quem chama |
|---|---|
| `README.md` | programa `kit/contrato_roteiro.py:2`; texto de rotina `docs/diretor/prompts/producao_diaria.md:41` |
| `assets` | programa `kit/compose.py:172` |
| `assets/LICENCAS.md` | programa `kit/compose.py:4`; programa `kit2d/render2d.py:37` |
| `assets/exemplo_aprovado.jpg` | skill `pipo-capa/SKILL.md:8` |
| `assets/exemplo_config.json` | skill `pipo-capa/SKILL.md:78` |
| `assets/marca/marca_animada_eco.webm` | programa `kit/marca_eco.py:51`; programa `kit2d/corte_vertical.py:157`; programa `kit2d/corte_vertical.py:169` |
| `assets/musica` | programa `kit2d/estilos/__init__.py:14` |
| `assets/musica/a-mystery-travel/mystery_travel.mp3` | programa `kit2d/render2d.py:68` |
| `assets/musica/adventure-intro-title-cinematic-epic/Adventure` | programa `kit2d/render2d.py:69` |
| `assets/musica/cc0-mystery/mystery` | programa `kit2d/render2d.py:67` |
| `assets/musica/cinematic-percussion-loop/Cinematic` | programa `kit2d/render2d.py:66` |
| `assets/sfx` | programa `kit/checa_sons.py:2`; programa `kit/checa_sons.py:5`; programa `kit/compose.py:4`; programa `kit2d/estilos/__init__.py:15` |
| `assets/sfx/100-cc0-sfx-2/sfx100v2_door_01.ogg` | programa `kit2d/render2d.py:45` |
| `assets/sfx/100-cc0-sfx-2/sfx100v2_footstep_wood_01.ogg` | programa `kit2d/render2d.py:45` |
| `assets/sfx/100-cc0-sfx-2/sfx100v2_hit_02.ogg` | programa `kit2d/estilos/quadro_investigacao.py:18`; programa `kit2d/render2d.py:44` |
| `assets/sfx/100-cc0-sfx-2/sfx100v2_metal_hit_01.ogg` | programa `kit2d/render2d.py:43` |
| `assets/sfx/100-cc0-sfx-2/sfx100v2_switch_01.ogg` | programa `kit2d/estilos/quadro_investigacao.py:18`; programa `kit2d/render2d.py:44` |
| `assets/sfx/100-cc0-sfx-2/sfx100v2_wood_hit_01.ogg` | programa `kit2d/estilos/mapa_antigo.py:17`; programa `kit2d/render2d.py:43` |
| `assets/sfx/3-pop-sounds/3pops.ogg` | programa `kit2d/render2d.py:39` |
| `assets/sfx/3-pop-sounds/pop2.ogg` | programa `kit2d/render2d.py:39` |
| `assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_falling_01.ogg` | programa `kit2d/render2d.py:42` |
| `assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_glass_breaking_02.ogg` | programa `kit2d/render2d.py:42` |
| `assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_03.ogg` | programa `kit2d/render2d.py:41` |
| `assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg` | programa `kit2d/render2d.py:41` |
| `assets/sfx/80-cc0-creature-sfx/burp_02.ogg` | programa `kit2d/render2d.py:47` |
| `assets/sfx/80-cc0-creature-sfx/cute_02.ogg` | programa `kit2d/render2d.py:48` |
| `assets/sfx/80-cc0-creature-sfx/eat_02.ogg` | programa `kit2d/render2d.py:46` |
| `assets/sfx/80-cc0-creature-sfx/eat_04.ogg` | programa `kit2d/render2d.py:46` |
| `assets/sfx/80-cc0-creature-sfx/ooh.ogg` | programa `kit2d/render2d.py:47` |
| `assets/sfx/a-slide-pop-sound/slidepop_0.mp3` | programa `kit2d/render2d.py:40` |
| `assets/sfx/air-whoosh/whoosh_1passada.ogg` | programa `kit2d/render2d.py:40` |
| `assets/sfx/cc0-deep-monster-roar/monster_roar.wav` | programa `kit2d/estilos/mapa_antigo.py:18` |
| `assets/sfx/heartbeat-sounds/heartbeat_fast_0.wav` | programa `kit2d/render2d.py:48` |
| `assets/sfx/memes` | programa `kit/gera_fa.py:51`; programa `kit2d/render2d.py:50`; programa `kit2d/render2d.py:51` |
| `assets/sfx/memes/fa.ogg` | programa `kit/gera_fa.py:3` |
| `assets/sfx/pop-sounds/pop1.ogg` | programa `kit2d/render2d.py:38` |
| `assets/sfx/pop-sounds/pop4.ogg` | programa `kit2d/render2d.py:38` |
| `assets/sfx/pop-sounds/pop7.ogg` | programa `kit2d/render2d.py:38` |
| `assets/som/fim_corte_` | programa `kit2d/corte_vertical.py:149` |
| `assets/som/pipo_tum_pim.wav` | programa `kit/compose.py:236`; programa `kit/som_pipo.py:10`; programa `kit2d/corte_vertical.py:143`; programa `kit2d/corte_vertical.py:169` |
| `dados` | programa `kit/dados.py:4`; teste `kit/testes/test_guardrail_semanal.py:19` |
| `dados/banco_pautas.jsonl` | programa `kit/pauta.py:3` |
| `dados/cortes.jsonl` | programa `kit/cortes.py:165`; programa `kit/cortes.py:5`; programa `kit/guardrails.py:892`; rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/semanal.md:17` |
| `dados/ganchos_ab.jsonl` | texto de rotina `docs/diretor/prompts/janela_chrome.md:20` |
| `dados/guardrail_historico.jsonl` | programa `kit/guardrail.py:19` |
| `dados/ig_fb_2026-12-02.csv` | programa `kit/julgar.py:13` |
| `dados/ig_fb_AAAA-MM-DD.csv` | programa `kit/julgar.py:5`; programa `kit/julgar.py:8` |
| `dados/metricas` | texto de rotina `docs/diretor/prompts/janela_chrome.md:27` |
| `dados/metricas.jsonl` | programa `kit/mede_lote.py:42` |
| `dados/mudancas.jsonl` | programa `kit/mudanca.py:5` |
| `dados/templates_titulo.jsonl` | programa `kit/story_loop.py:57`; programa `kit/story_loop.py:61`; programa `kit/story_loop.py:7` |
| `dados/trava_semanal.json` | programa `kit/guardrail.py:19`; programa `kit/guardrail.py:685`; programa `kit/guardrails.py:929` |
| `dados/videos.jsonl` | programa `kit/mede_lote.py:18` |
| `dados/yt_retencao_2026-12-02.csv` | programa `kit/gancho.py:3` |
| `dados/yt_studio_AAAA-MM-DD.csv` | programa `kit/julgar.py:6`; programa `kit/julgar.py:7` |
| `docs/BASE_CONHECIMENTO.md` | rotina na nuvem: Pipo - semanal (domingo 21h47) |
| `docs/biblia/05_gemini.md` | programa `kit/gemini.py:8` |
| `docs/diretor/APOSENTADORIA.md` | skill `pipo-diretor/SKILL.md:67`; skill `pipo-diretor/SKILL.md:73` |
| `docs/diretor/BACKLOG.md` | rotina na nuvem: Pipo - backlog técnico (sábado 22h30); texto de rotina `docs/diretor/prompts/backlog.md:13` |
| `docs/diretor/DECISOES_LUCAS.md` | programa `kit/estado.py:63`; programa `kit/estado.py:78`; rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/semanal.md:24` |
| `docs/diretor/ESCADA_DE_MELHORIA.md` | programa `kit/estado.py:77`; programa `kit/guardrails.py:1106` |
| `docs/diretor/ESTADO.md` | programa `kit/estado.py:3`; programa `kit/estado.py:90`; rotina na nuvem: Pipo - semanal (domingo 21h47); skill `pipo-diretor/SKILL.md:12`; skill `pipo-producao/SKILL.md:13`; texto de rotina `docs/diretor/prompts/producao_diaria.md:33`; texto de rotina `docs/diretor/prompts/semanal.md:17` |
| `docs/diretor/EXPERIMENTOS.md` | programa `kit/estado.py:79`; programa `kit/julgar.py:15`; rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:16`; texto de rotina `docs/diretor/prompts/semanal.md:17` |
| `docs/diretor/MUDANCAS.md` | programa `kit/mudanca.py:108`; programa `kit/mudanca.py:5` |
| `docs/diretor/PLACAR.md` | programa `kit/estado.py:79` |
| `docs/diretor/analises/AAAA-MM.md` | texto de rotina `docs/diretor/prompts/semanal.md:18` |
| `docs/diretor/arco_pipo.md` | rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/pautas_dia.md:19`; texto de rotina `docs/diretor/prompts/producao_diaria.md:24`; texto de rotina `docs/diretor/prompts/producao_diaria.md:33`; texto de rotina `docs/diretor/prompts/semanal.md:17` |
| `docs/diretor/aval` | programa `kit/guardrails.py:791`; programa `kit/guardrails.py:793`; rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/pautas_dia.md:20`; texto de rotina `docs/diretor/prompts/producao_diaria.md:33`; texto de rotina `docs/diretor/prompts/segunda_tentativa.md:15` |
| `docs/diretor/aval/2026-12-15.md` | texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:5` |
| `docs/diretor/aval/2026-12-24.md` | texto de rotina `docs/diretor/prompts/rodada_semana_2212.md:12` |
| `docs/diretor/aval/2026-12-25.md` | texto de rotina `docs/diretor/prompts/rodada_semana_2212.md:13` |
| `docs/diretor/aval/AAAA-MM-DD.md` | programa `kit/guardrails.py:721` |
| `docs/diretor/aval/README.md` | programa `kit/guardrails.py:776`; texto de rotina `docs/diretor/prompts/pautas_dia.md:20` |
| `docs/diretor/aval/semana_` | texto de rotina `docs/diretor/prompts/pautas_dia.md:18` |
| `docs/diretor/aval/semana_AAAA-MM-DD.md` | texto de rotina `docs/diretor/prompts/semanal.md:22` |
| `docs/diretor/boletins/AAAA-MM-DD.md` | texto de rotina `docs/diretor/prompts/semanal.md:23` |
| `docs/diretor/cadernos` | programa `kit/estado.py:80`; rotina na nuvem: Pipo - semanal (domingo 21h47) |
| `docs/diretor/cadernos/Diretor.md` | programa `kit/estado.py:77` |
| `docs/diretor/cadernos/QA_claude.md` | programa `kit/guardrails.py:1088` |
| `docs/diretor/ecossistema/REGRAS.md` | rotina na nuvem: Pipo - backlog técnico (sábado 22h30); rotina na nuvem: Pipo - semanal (domingo 21h47); rotina na nuvem: Pipo - vigia (todo dia 10h17); texto de rotina `docs/diretor/prompts/backlog.md:9`; texto de rotina `docs/diretor/prompts/pautas_dia.md:13`; texto de rotina `docs/diretor/prompts/producao_diaria.md:15`; texto de rotina `docs/diretor/prompts/producao_diaria.md:33`; texto de rotina `docs/diretor/prompts/segunda_tentativa.md:15`; texto de rotina `docs/diretor/prompts/semanal.md:13`; texto de rotina `docs/diretor/prompts/semanal.md:17`; texto de rotina `docs/diretor/prompts/vigia.md:11` |
| `docs/diretor/ecossistema/divulgacao_loja.md` | rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/semanal.md:19` |
| `docs/diretor/ecossistema/estampas_estilo.md` | rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/producao_diaria.md:25` |
| `docs/diretor/ecossistema/regras_historico_1912.md` | programa `kit/contrato_roteiro.py:17` |
| `docs/diretor/ecossistema/revisao_2212/relatorio.md` | teste `kit/testes/test_travas_2212.py:1` |
| `docs/diretor/generos_eua/top22_shorts.md` | programa `kit/contrato_roteiro.py:30` |
| `docs/diretor/handovers` | programa `kit/estado.py:67`; rotina na nuvem: Pipo - semanal (domingo 21h47); skill `pipo-diretor/SKILL.md:67`; texto de rotina `docs/diretor/prompts/producao_diaria.md:50` |
| `docs/diretor/handovers/2026-12-15_extra.md` | texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:20` |
| `docs/diretor/handovers/2026-12-21_longo_avulso.md` | texto de rotina `docs/diretor/prompts/longo_avulso_2312.md:12` |
| `docs/diretor/modelo_receita/CICLO_2026-12-28.md` | rotina na nuvem: Lembrete único 02/01 (teste do padrão) |
| `docs/diretor/modelo_receita/PADRAO.md` | programa `kit/padrao.py:1`; rotina na nuvem: Lembrete único 02/01 (teste do padrão) |
| `docs/diretor/modelo_receita/PADROES.md` | programa `kit/guardrails.py:970` |
| `docs/diretor/modelo_receita/previsao_2026-12-25.json` | rotina na nuvem: Lembrete único 02/01 (teste do padrão) |
| `docs/diretor/pedidos_lucas/2026-12-19_ecossistema.md` | teste `kit/testes/test_virada_1912.py:1` |
| `docs/diretor/prompts` | texto de rotina `docs/diretor/prompts/semanal.md:21` |
| `docs/diretor/prompts/ROTINAS_ATUALIZADAS.md` | texto de rotina `docs/diretor/prompts/agente_rotinas.md:19` |
| `docs/diretor/prompts/backlog.md` | rotina na nuvem: Pipo - backlog técnico (sábado 22h30) |
| `docs/diretor/prompts/pautas_dia.md` | texto de rotina `docs/diretor/prompts/agente_rotinas.md:13` |
| `docs/diretor/prompts/producao_diaria.md` | texto de rotina `docs/diretor/prompts/agente_rotinas.md:10`; texto de rotina `docs/diretor/prompts/longo_avulso_2312.md:9`; texto de rotina `docs/diretor/prompts/segunda_tentativa.md:15` |
| `docs/diretor/prompts/segunda_tentativa.md` | texto de rotina `docs/diretor/prompts/agente_rotinas.md:11` |
| `docs/diretor/prompts/semanal.md` | rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/agente_rotinas.md:14` |
| `docs/diretor/prompts/vigia.md` | rotina na nuvem: Pipo - vigia (todo dia 10h17); texto de rotina `docs/diretor/prompts/agente_rotinas.md:12` |
| `docs/diretor/redes/comentarios_pendentes.json` | programa `kit/meta_comentarios.py:10`; programa `kit/meta_publicar.py:21`; rotina na nuvem: Pipo - semanal (domingo 21h47); skill `pipo-diretor/SKILL.md:37`; skill `pipo-publicacao/SKILL.md:16`; texto de rotina `docs/diretor/prompts/semanal.md:25` |
| `docs/diretor/semanal` | programa `kit/guardrail.py:725`; teste `kit/testes/test_guardrail_semanal.py:19` |
| `docs/diretor/semanal/2026-W51.md` | programa `kit/mudanca.py:149`; programa `kit/mudanca.py:8`; teste `kit/testes/test_guardrail_semanal.py:59` |
| `docs/diretor/semanal/2027-W01.md` | programa `kit/mudanca.py:11` |
| `docs/diretor/semanal/AAAA-Www.md` | programa `kit/guardrail.py:19` |
| `docs/diretor/semanal/x.md` | teste `kit/testes/test_guardrail_semanal.py:95` |
| `docs/diretor/series/repost_gancho.md` | rotina na nuvem: Lembrete único 05/01 (repost com gancho novo) |
| `docs/pesquisa/14_som_vozes_neurais.md` | programa `kit/idioma.py:37` |
| `docs/pesquisa/2026-11-24_memes_em_alta.md` | programa `kit2d/memes.py:1335` |
| `docs/pesquisa/AAAA-MM-DD_semanal.md` | texto de rotina `docs/diretor/prompts/semanal.md:20` |
| `docs/pesquisa/referencias_virais.md` | rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/semanal.md:20` |
| `docs/sistema/02_GUARDRAILS.md` | skill `pipo-diretor/SKILL.md:12`; skill `pipo-diretor/SKILL.md:46` |
| `docs/sistema/03_CICLO.md` | skill `pipo-diretor/SKILL.md:22`; skill `pipo-producao/SKILL.md:8` |
| `docs/sistema/05_CONTINUIDADE.md` | skill `pipo-diretor/SKILL.md:34` |
| `docs/sistema/05_GEMINI.md` | programa `kit/gemini.py:1`; programa `kit/gemini.py:27` |
| `docs/sistema/08` | programa `kit2d/moldes/C.py:296` |
| `docs/sistema/09_BANCO_DE_PAUTAS.md` | programa `kit/pauta.py:1`; programa `kit/pauta.py:56` |
| `docs/sistema/10_ESTILOS_VISUAIS.md` | programa `kit/guardrails.py:1122`; programa `kit2d/estilos/__init__.py:1` |
| `docs/sistema/BIBLIOTECA.md` | programa `kit/biblioteca.py:3`; programa `kit/decupagem.py:324`; teste `kit/testes/test_decupagem.py:160` |
| `docs/sistema/PAUTAS.md` | programa `kit/estado.py:59`; programa `kit/estado.py:78`; texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:16` |
| `docs/sistema/animacao_receita.md` | texto de rotina `docs/diretor/prompts/producao_diaria.md:48` |
| `docs/sistema/estilos_polimento.md` | programa `kit2d/render2d.py:688` |
| `docs/sistema/longos/README.md` | programa `kit/guardrails.py:369`; rotina na nuvem: Pipo - semanal (domingo 21h47); texto de rotina `docs/diretor/prompts/pautas_dia.md:13`; texto de rotina `docs/diretor/prompts/producao_diaria.md:15`; texto de rotina `docs/diretor/prompts/producao_diaria.md:33`; texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:13`; texto de rotina `docs/diretor/prompts/semanal.md:13` |
| `docs/sistema/longos/compilado.md` | programa `kit/compilado.py:2` |
| `docs/sistema/longos/cortes.md` | programa `kit/cortes.py:2`; programa `kit/decupagem.py:709`; texto de rotina `docs/diretor/prompts/producao_diaria.md:47` |
| `docs/sistema/longos/licencas.md` | programa `kit/licencas.py:20` |
| `docs/sistema/longos/motor_16x9.md` | programa `kit/decupagem.py:28`; programa `kit2d/formato.py:2`; teste `kit/testes/test_formato.py:1` |
| `docs/sistema/roteiro` | programa `kit/contrato_roteiro.py:2`; programa `kit/estado.py:79`; programa `kit/gancho.py:16`; programa `kit/gancho.py:231`; texto de rotina `docs/diretor/prompts/producao_diaria.md:46` |
| `docs/sistema/roteiro/README.md` | programa `kit/contrato_roteiro.py:346` |
| `docs/sistema/roteiro/cartoes/INDICE.md` | programa `kit/contrato_roteiro.py:354`; programa `kit/contrato_roteiro.py:5`; programa `kit/estado.py:52`; teste `kit/testes/test_contrato_roteiro.py:46` |
| `docs/sistema/roteiro/cartoes_br` | programa `kit/contrato_roteiro.py:31` |
| `docs/sistema/roteiro/cartoes_longo/INDICE.md` | programa `kit/contrato_roteiro.py:13`; programa `kit/contrato_roteiro.py:234` |
| `docs/sistema/roteiro/decupagem.md` | programa `kit/decupagem.py:4`; programa `kit/gancho.py:21`; programa `kit/gancho.py:269`; programa `kit/legenda.py:7`; teste `kit/testes/test_decupagem.py:1` |
| `docs/sistema/roteiro/espinha_60s.md` | programa `kit/story_loop.py:1` |
| `docs/sistema/roteiro/nucleo.md` | texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:12`; texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:16` |
| `docs/sistema/roteiro/nucleo_longo.md` | programa `kit/contrato_roteiro.py:12` |
| `docs/sistema/roteiro/textos_por_rede.md` | texto de rotina `docs/diretor/prompts/producao_diaria.md:49` |
| `docs/sistema/specs` | skill `pipo-diretor/SKILL.md:46` |
| `docs/sistema/specs/G2_roteiro.md` | programa `kit/gancho.py:1` |
| `docs/sistema/specs/G5_publicacao.md` | programa `kit/faixa_en.py:19`; rotina na nuvem: Pipo - vigia (todo dia 10h17); skill `pipo-publicacao/SKILL.md:8`; texto de rotina `docs/diretor/prompts/producao_diaria.md:49`; texto de rotina `docs/diretor/prompts/vigia.md:20` |
| `docs/sistema/specs/prompt_compara.txt` | programa `kit/gemini_compara.py:6` |
| `fila` | programa `kit/calendario.py:7`; programa `kit/compilado.py:13`; programa `kit/meta_publicar.py:170`; programa `kit/padrao.py:2`; teste `kit/testes/test_guardrail_semanal.py:19`; texto de rotina `docs/diretor/prompts/pautas_dia.md:18`; texto de rotina `docs/diretor/prompts/pautas_dia.md:19`; texto de rotina `docs/diretor/prompts/producao_diaria.md:39`; texto de rotina `docs/diretor/prompts/producao_diaria.md:46`; texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:12`; texto de rotina `docs/diretor/prompts/segunda_tentativa.md:14` |
| `fila/2026-12-06_C/gen_cenas.py` | programa `kit/decupagem.py:40`; programa `kit/decupagem.py:7` |
| `fila/2026-12-08_C` | teste `kit/testes/test_portao_longo.py:45` |
| `fila/2026-12-09_H` | teste `kit/testes/test_portao_longo.py:44` |
| `fila/2026-12-09_LC` | teste `kit/testes/test_portao_longo.py:43` |
| `fila/2026-12-09_M` | teste `kit/testes/test_portao_longo.py:44` |
| `fila/2026-12-11_LH` | teste `kit/testes/test_portao_longo.py:43`; teste `kit/testes/test_portao_longo.py:45`; teste `kit/testes/test_travas_2212.py:52` |
| `fila/2026-12-13_C` | programa `kit2d/estilos/clue_neve.py:6` |
| `fila/2026-12-14_LK` | teste `kit/testes/test_portao_longo.py:43` |
| `fila/2026-12-20_C` | teste `kit/testes/test_travas_2212.py:228` |
| `fila/2026-12-21_C` | teste `kit/testes/test_virada_1912.py:234`; teste `kit/testes/test_virada_1912.py:235` |
| `fila/2026-12-23_` | teste `kit/testes/test_travas_2212.py:50`; teste `kit/testes/test_virada_1912.py:60` |
| `fila/2026-12-23_K1` | teste `kit/testes/test_travas_2212.py:220` |
| `fila/2026-12-23_K2` | teste `kit/testes/test_travas_2212.py:226` |
| `fila/2026-12-23_LD` | teste `kit/testes/test_travas_2212.py:182`; teste `kit/testes/test_virada_1912.py:84`; teste `kit/testes/test_virada_1912.py:85`; teste `kit/testes/test_virada_1912.py:86`; texto de rotina `docs/diretor/prompts/longo_avulso_2312.md:7` |
| `fila/2026-12-23_X` | teste `kit/testes/test_travas_2212.py:222` |
| `fila/2026-12-24_` | texto de rotina `docs/diretor/prompts/rodada_semana_2212.md:12` |
| `fila/2026-12-25_LA` | texto de rotina `docs/diretor/prompts/rodada_semana_2212.md:13` |
| `fila/2026-12-26_L3` | texto de rotina `docs/diretor/prompts/rodada_semana_2212.md:14` |
| `fila/2026-12-26_L3/papel.py` | programa `kit2d/cena_final_longo/mundo3d.py:1` |
| `fila/2026-12-26_L3/trilha.py` | programa `kit2d/cena_final_longo/trilha_seis_notas.py:1` |
| `fila/2026-12-27_LF` | texto de rotina `docs/diretor/prompts/rodada_semana_2212.md:11` |
| `fila/AAAA-MM-DD_K` | programa `kit/cortes.py:274`; programa `kit/cortes.py:8`; programa `kit2d/corte_vertical.py:2`; programa `kit2d/meta_corte.py:1` |
| `fila/AAAA-MM-DD_LD` | texto de rotina `docs/diretor/prompts/producao_diaria.md:19` |
| `fila/AAAA-MM-DD_X` | programa `kit/meta_publicar.py:7` |
| `fila/_trava_` | texto de rotina `docs/diretor/prompts/backlog.md:12`; texto de rotina `docs/diretor/prompts/segunda_tentativa.md:14` |
| `fila/_trava_extra.json` | texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:18` |
| `fila/_trava_producao.json` | skill `pipo-diretor/SKILL.md:35`; texto de rotina `docs/diretor/prompts/producao_diaria.md:33` |
| `fila/pendente_gemini/` | skill `pipo-diretor/SKILL.md:26` |
| `fila/social` | skill `pipo-publicacao/SKILL.md:18` |
| `kit/Fredoka-700.ttf` | programa `kit2d/estilo.py:20` |
| `kit/antislop` | programa `kit/texto_humano.py:1` |
| `kit/audio_estilo.py` | programa `kit2d/render2d.py:1100` |
| `kit/biblioteca.py` | programa `kit/decupagem.py:301` |
| `kit/buffer.py` | skill `pipo-diretor/SKILL.md:25`; skill `pipo-publicacao/SKILL.md:12`; skill `pipo-publicacao/SKILL.md:16`; skill `pipo-publicacao/SKILL.md:3`; texto de rotina `docs/diretor/prompts/producao_diaria.md:49` |
| `kit/camadas.py` | texto de rotina `docs/diretor/prompts/producao_diaria.md:48` |
| `kit/checa_tokens.py` | teste `kit/testes/test_checa_tokens.py:1` |
| `kit/compilado.py` | programa `kit/dados.py:201`; teste `kit/testes/test_compilado_cortes.py:1` |
| `kit/compose.py` | programa `kit/batida.py:11`; programa `kit/faixa_en.py:238`; programa `kit/faixa_pt.py:8`; programa `kit/guardrails.py:512`; programa `kit/guardrails.py:524`; programa `kit/legenda.py:6`; programa `kit/som_pipo.py:8`; skill `pipo-producao/SKILL.md:27` |
| `kit/contrato_roteiro.py` | programa `kit/gancho.py:18`; teste `kit/testes/test_contrato_roteiro.py:1`; teste `kit/testes/test_longo.py:1`; texto de rotina `docs/diretor/prompts/producao_diaria.md:42` |
| `kit/cortes.py` | programa `kit/decupagem.py:698`; programa `kit/guardrail.py:66`; programa `kit/guardrails.py:380`; programa `kit/guardrails.py:891`; programa `kit/guardrails.py:909`; teste `kit/testes/test_compilado_cortes.py:1`; teste `kit/testes/test_guardrail_semanal.py:243`; texto de rotina `docs/diretor/prompts/pautas_dia.md:13`; texto de rotina `docs/diretor/prompts/pautas_dia.md:18`; texto de rotina `docs/diretor/prompts/producao_diaria.md:20`; texto de rotina `docs/diretor/prompts/producao_diaria.md:45`; texto de rotina `docs/diretor/prompts/producao_diaria.md:47` ...+3 |
| `kit/dados.py` | rotina na nuvem: Pipo - semanal (domingo 21h47); rotina na nuvem: Pipo - vigia (todo dia 10h17); skill `pipo-diretor/SKILL.md:25`; skill `pipo-diretor/SKILL.md:38`; skill `pipo-diretor/SKILL.md:42`; skill `pipo-producao/SKILL.md:30`; skill `pipo-publicacao/SKILL.md:18`; texto de rotina `docs/diretor/prompts/producao_diaria.md:44`; texto de rotina `docs/diretor/prompts/semanal.md:18`; texto de rotina `docs/diretor/prompts/vigia.md:18`; texto de rotina `docs/diretor/prompts/vigia.md:22` |
| `kit/decupagem.py` | programa `kit/gancho.py:21`; programa `kit/legenda.py:7`; teste `kit/testes/test_decupagem.py:1`; teste `kit/testes/test_legenda.py:2`; teste `kit/testes/test_longo.py:1`; texto de rotina `docs/diretor/prompts/producao_diaria.md:42`; texto de rotina `docs/diretor/prompts/producao_diaria.md:46`; texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:13` |
| `kit/estado.py` | programa `kit/pauta.py:87`; rotina na nuvem: Pipo - semanal (domingo 21h47); skill `pipo-diretor/SKILL.md:12`; skill `pipo-producao/SKILL.md:13`; texto de rotina `docs/diretor/prompts/producao_diaria.md:33`; texto de rotina `docs/diretor/prompts/producao_diaria.md:50`; texto de rotina `docs/diretor/prompts/semanal.md:17`; texto de rotina `docs/diretor/prompts/semanal.md:27` |
| `kit/faixa_` | texto de rotina `docs/diretor/prompts/producao_diaria.md:13` |
| `kit/faixa_en.py` | programa `kit/faixa_pt.py:1`; programa `kit/guardrails.py:1159`; programa `kit/guardrails.py:482`; programa `kit/guardrails.py:491`; programa `kit/idioma.py:6`; programa `kit/som_pipo.py:8`; texto de rotina `docs/diretor/prompts/producao_diaria.md:22`; texto de rotina `docs/diretor/prompts/producao_diaria.md:43` |
| `kit/faixa_pt.py` | programa `kit/compose.py:12`; programa `kit/faixa_en.py:3`; programa `kit/guardrails.py:341`; programa `kit/tts.py:8` |
| `kit/gancho.py` | programa `kit/contrato_roteiro.py:10`; programa `kit/decupagem.py:16`; programa `kit/estado.py:53`; programa `kit/mede_lote.py:10`; programa `kit/pauta.py:7`; programa `kit2d/moldes/C.py:303`; programa `kit2d/moldes/C.py:305`; teste `kit/testes/test_contrato_roteiro.py:1`; teste `kit/testes/test_decupagem.py:1`; texto de rotina `docs/diretor/prompts/producao_diaria.md:46`; texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:13` |
| `kit/gemini.py` | rotina na nuvem: Pipo - semanal (domingo 21h47); skill `pipo-diretor/SKILL.md:46`; skill `pipo-producao/SKILL.md:17`; teste `kit/testes/test_gemini.py:1`; texto de rotina `docs/diretor/prompts/pautas_dia.md:19`; texto de rotina `docs/diretor/prompts/producao_diaria.md:40`; texto de rotina `docs/diretor/prompts/semanal.md:20` |
| `kit/guardrail.py` | programa `kit/guardrails.py:929`; programa `kit/mudanca.py:3`; teste `kit/testes/test_guardrail_semanal.py:1` |
| `kit/guardrails.py` | programa `kit/cortes.py:19`; programa `kit/guardrail.py:5`; programa `kit/guardrail.py:683`; programa `kit/guardrail.py:854`; rotina na nuvem: Pipo - vigia (todo dia 10h17); skill `pipo-diretor/SKILL.md:25`; skill `pipo-producao/SKILL.md:10`; skill `pipo-producao/SKILL.md:30`; skill `pipo-publicacao/SKILL.md:11`; teste `kit/testes/test_aval.py:1`; texto de rotina `docs/diretor/prompts/producao_diaria.md:19`; texto de rotina `docs/diretor/prompts/producao_diaria.md:44` ...+4 |
| `kit/idioma.py` | programa `kit/buffer.py:14`; programa `kit/compose.py:7`; programa `kit/contrato_roteiro.py:14`; programa `kit/contrato_roteiro.py:248`; programa `kit/contrato_roteiro.py:70`; programa `kit/faixa_pt.py:12`; programa `kit/gancho.py:147`; programa `kit/gancho.py:15`; programa `kit/gancho.py:255`; programa `kit/gancho.py:257`; programa `kit/gancho.py:33`; programa `kit/gancho.py:35` ...+6 |
| `kit/legenda.carrega_auto` | programa `kit2d/moldes/C.py:169` |
| `kit/legenda.py` | programa `kit/compose.py:15`; programa `kit/compose.py:49`; programa `kit/decupagem.py:184`; programa `kit2d/moldes/C.py:29`; programa `kit2d/moldes/M.py:159`; programa `kit2d/moldes/M.py:4`; programa `kit2d/render2d.py:1041`; teste `kit/testes/test_legenda.py:1`; teste `kit2d/testes/molde_H/teste_molde.py:12` |
| `kit/licencas.py` | programa `kit/guardrails.py:1206`; programa `kit/guardrails.py:690`; programa `kit/guardrails.py:694`; programa `kit/guardrails.py:844`; teste `kit/testes/test_licencas.py:1`; texto de rotina `docs/diretor/prompts/producao_diaria.md:43`; texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:13` |
| `kit/marca_eco.py` | programa `kit/guardrails.py:528`; programa `kit/guardrails.py:536`; texto de rotina `docs/diretor/prompts/producao_diaria.md:46`; texto de rotina `docs/diretor/prompts/producao_diaria.md:47` |
| `kit/meta_comentarios.py` | teste `kit/testes/test_meta_comentarios.py:1` |
| `kit/meta_publicar.py` | teste `kit/testes/test_meta_publicar.py:1`; texto de rotina `docs/diretor/prompts/janela_chrome.md:14` |
| `kit/mudanca.py` | programa `kit/guardrail.py:10`; programa `kit/guardrail.py:698`; teste `kit/testes/test_guardrail_semanal.py:1` |
| `kit/pauta.py` | programa `kit/gancho.py:13`; teste `kit/testes/test_pauta.py:1` |
| `kit/pronuncia.py` | programa `kit/mede_lote.py:5`; programa `kit/setup.sh:13`; programa `kit/tts.py:20`; texto de rotina `docs/diretor/prompts/producao_diaria.md:25` |
| `kit/qa_check.py` | programa `kit/legenda.py:26`; programa `kit/legenda.py:7`; programa `kit2d/render2d.py:1231`; skill `pipo-producao/SKILL.md:27`; teste `kit/testes/test_legenda.py:2` |
| `kit/setup.sh` | programa `kit/tts.py:24`; skill `pipo-producao/SKILL.md:27` |
| `kit/sfx` | programa `kit/compose.py:172`; programa `kit/compose.py:5` |
| `kit/sfx_procedural.py` | programa `kit/audio_estilo.py:3`; programa `kit/audio_estilo.py:42`; programa `kit/batida.py:12`; programa `kit/compose.py:181`; programa `kit2d/estilos/__init__.py:14` |
| `kit/story_loop.py` | programa `kit/gancho.py:236` |
| `kit/tem_trabalho.py` | rotina na nuvem: Pipo - vigia (todo dia 10h17); skill `pipo-diretor/SKILL.md:34`; texto de rotina `docs/diretor/prompts/janela_chrome.md:28`; texto de rotina `docs/diretor/prompts/vigia.md:16` |
| `kit/testes` | teste `kit/testes/test_compilado_cortes.py:2`; teste `kit/testes/test_contrato_roteiro.py:2`; teste `kit/testes/test_decupagem.py:2`; teste `kit/testes/test_formato.py:3`; teste `kit/testes/test_guardas.py:2`; teste `kit/testes/test_idioma.py:3`; teste `kit/testes/test_legenda.py:3`; teste `kit/testes/test_licencas.py:2`; teste `kit/testes/test_longo.py:3`; teste `kit/testes/test_portao_longo.py:2` |
| `kit/testes/test_longo.py` | texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:13` |
| `kit/texto_humano.py` | programa `kit/gancho.py:240` |
| `kit/tts.py` | programa `kit/setup.sh:15`; programa `kit2d/cena_final_longo/voz.py:1`; programa `kit2d/render2d.py:8`; skill `pipo-producao/SKILL.md:24`; skill `pipo-producao/SKILL.md:27`; teste `kit/testes/test_tts_kokoro.py:1`; texto de rotina `docs/diretor/prompts/producao_diaria.md:13` |
| `kit2d/CENAS.md` | programa `kit2d/escrivaninha.py:6`; programa `kit2d/humano2.py:4`; programa `kit2d/objetos_quarto.py:3`; programa `kit2d/render2d.py:375`; programa `kit2d/render2d.py:8`; skill `pipo-producao/SKILL.md:27` |
| `kit2d/biblioteca.py` | programa `kit2d/cena_final.py:4`; programa `kit2d/cena_final_longo/pipo.py:1` |
| `kit2d/bicho.py` | programa `kit2d/biblioteca.py:1085`; programa `kit2d/poses.py:11`; programa `kit2d/poses.py:210` |
| `kit2d/cachorro.py` | programa `kit2d/bicho.py:26`; programa `kit2d/poses.py:10`; programa `kit2d/poses.py:210` |
| `kit2d/cena_final.py` | programa `kit2d/biblioteca.py:412`; programa `kit2d/cena_final_v2.py:4` |
| `kit2d/cena_final_v2.py` | programa `kit2d/meta_corte.py:13`; texto de rotina `docs/diretor/prompts/producao_diaria.md:47` |
| `kit2d/cenarios2.py` | programa `kit2d/biblioteca.py:1148` |
| `kit2d/corte_vertical.py` | programa `kit2d/meta_corte.py:13` |
| `kit2d/cozinha_c.py` | programa `kit2d/biblioteca.py:1284` |
| `kit2d/cozinha_m.py` | programa `kit2d/biblioteca.py:1135` |
| `kit2d/elenco.py` | programa `kit2d/celacanto_h.py:13` |
| `kit2d/emu.py` | programa `kit2d/bicho.py:28` |
| `kit2d/escrivaninha.py` | programa `kit2d/biblioteca.py:1117` |
| `kit2d/estilos` | programa `kit/biblioteca.py:33`; programa `kit2d/estilos/__init__.py:39`; programa `kit2d/estilos/__init__.py:5`; programa `kit2d/render2d.py:525` |
| `kit2d/estilos/__init__.py` | programa `kit2d/estilos/papel_recortado.py:1` |
| `kit2d/estilos/acessorios.py` | programa `kit2d/estilos/__init__.py:16`; programa `kit2d/fogos_m.py:12`; programa `kit2d/render2d.py:827` |
| `kit2d/estilos/escolher.py` | programa `kit/guardrails.py:1129`; programa `kit/guardrails.py:1136`; programa `kit/guardrails.py:1142` |
| `kit2d/estilos/estilos.json` | programa `kit2d/estilos/escolher.py:34` |
| `kit2d/estilos/lofi_natal.py` | teste `kit2d/testes/fogos_m/teste_fogos_m.py:22` |
| `kit2d/estilos/notas_lucas.json` | programa `kit2d/estilos/escolher.py:5` |
| `kit2d/estilos/previa.py` | teste `kit/testes/test_musica_ambiente.py:3` |
| `kit2d/festa_firma.py` | programa `kit2d/biblioteca.py:1258` |
| `kit2d/formato.py` | teste `kit/testes/test_formato.py:12`; texto de rotina `docs/diretor/prompts/producao_diaria.md:43`; texto de rotina `docs/diretor/prompts/rodada_validacao_1212.md:13` |
| `kit2d/fundos.py` | programa `kit2d/biblioteca.py:1153`; programa `kit2d/render2d.py:726` |
| `kit2d/humano2.py` | programa `kit2d/biblioteca.py:641` |
| `kit2d/icones.py` | programa `kit2d/biblioteca.py:1093` |
| `kit2d/mapa.py` | programa `kit2d/biblioteca.py:1069` |
| `kit2d/memes.py` | programa `kit2d/biblioteca.py:1077` |
| `kit2d/misto_cen.py` | programa `kit/biblioteca.py:38`; programa `kit2d/cenarios2.py:2710` |
| `kit2d/moldes` | programa `kit/biblioteca.py:29`; programa `kit/legenda.py:6` |
| `kit2d/moldes/C.py` | programa `kit/decupagem.py:33`; programa `kit/decupagem.py:34`; teste `kit2d/testes/molde_C/teste_molde.py:1` |
| `kit2d/moldes/H.py` | teste `kit2d/testes/molde_H/teste_molde.py:1` |
| `kit2d/moldes/M.py` | teste `kit2d/testes/molde_M/teste_molde.py:1`; teste `kit2d/testes/molde_M/teste_sala_sofa.py:1` |
| `kit2d/navio.py` | programa `kit2d/moldes/H.py:25` |
| `kit2d/objetos_quarto.py` | programa `kit2d/biblioteca.py:1109` |
| `kit2d/oxigenio.py` | programa `kit2d/biblioteca.py:1276` |
| `kit2d/pernilongo.py` | programa `kit2d/biblioteca.py:1101` |
| `kit2d/pista_h.py` | programa `kit2d/pista_c.py:1` |
| `kit2d/poses.py` | programa `kit2d/emu.py:7`; programa `kit2d/raptor_peru.py:8`; programa `kit2d/rena.py:9` |
| `kit2d/predio_h.py` | programa `kit2d/biblioteca.py:1247` |
| `kit2d/quarto_bebe.py` | programa `kit2d/predio_h.py:491` |
| `kit2d/raptor_peru.py` | programa `kit2d/bicho.py:29` |
| `kit2d/rena.py` | programa `kit2d/bicho.py:27` |
| `kit2d/render2d.py` | programa `kit/compose.py:14`; programa `kit/faixa_pt.py:7`; programa `kit/legenda.py:6`; programa `kit/qa_check.py:2`; programa `kit/qa_check.py:44`; programa `kit/qa_check.py:47`; skill `pipo-producao/SKILL.md:27`; teste `kit2d/testes/biscoitos_m/teste_biscoitos_m.py:11`; teste `kit2d/testes/ceia_c/teste_ceia_c.py:11`; teste `kit2d/testes/celacanto_h/teste_celacanto_h.py:16`; teste `kit2d/testes/central_h/teste_central_h.py:11`; teste `kit2d/testes/correio_h/teste_correio_h.py:12` ...+10 |
| `kit2d/sala_sofa.py` | programa `kit2d/biblioteca.py:1267`; programa `kit2d/moldes/M.py:38`; teste `kit2d/testes/molde_M/teste_sala_sofa.py:1` |
| `kit2d/sala_vo.py` | programa `kit2d/biblioteca.py:1126` |
| `kit2d/testes/biscoitos_m/teste_biscoitos_m.py` | programa `kit2d/biscoitos_m.py:4` |
| `kit2d/testes/ceia_c/teste_ceia_c.py` | programa `kit2d/ceia_c.py:5` |
| `kit2d/testes/celacanto_h/teste_celacanto_h.py` | programa `kit2d/celacanto_h.py:15` |
| `kit2d/testes/central_h/teste_central_h.py` | programa `kit2d/central_h.py:7` |
| `kit2d/testes/correio_h/teste_correio_h.py` | programa `kit2d/correio_h.py:6` |
| `kit2d/testes/correio_m/teste_correio_m.py` | programa `kit2d/correio_m.py:5` |
| `kit2d/testes/estilo_` | programa `kit2d/estilos/previa.py:126`; programa `kit2d/estilos/teste_comum.py:1` |
| `kit2d/testes/estilo_papel_recortado` | programa `kit2d/estilos/previa.py:3` |
| `kit2d/testes/fogos_m/teste_fogos_m.py` | programa `kit2d/fogos_m.py:14` |
| `kit2d/testes/lofi_presente/teste_lofi_presente.py` | programa `kit2d/estilos/lofi_presente.py:5` |
| `kit2d/testes/macaco` | programa `kit2d/bicho.py:1316` |
| `kit2d/testes/molde_H/teste_molde.py` | programa `kit2d/moldes/H.py:9` |
| `kit2d/testes/molde_M/teste_molde.py` | programa `kit2d/moldes/M.py:13` |
| `kit2d/testes/natal_cartaz/teste_natal_cartaz.py` | programa `kit2d/natal_cartaz.py:4` |
| `kit2d/testes/pista_c/teste_pista_c.py` | programa `kit2d/pista_c.py:8` |
| `kit2d/testes/pista_h/teste_pista_h.py` | programa `kit2d/pista_h.py:7` |
| `kit2d/testes/sombra_contato/quadro_sombra.png` | teste `kit2d/testes/sombra_contato/teste_sombra.py:8` |
| `kit2d/testes/tregua_h/teste_tregua_h.py` | programa `kit2d/tregua_h.py:8` |
| `kit2d/testes/verao_c/teste_verao_c.py` | programa `kit2d/verao_c.py:7` |
| `orion-video/ESTILOS_LOTE.md` | programa `kit2d/estilos/__init__.py:1` |
| `testes/estilo_estampa/fontes/Archivo.ttf` | programa `kit2d/corte_vertical.py:11` |
