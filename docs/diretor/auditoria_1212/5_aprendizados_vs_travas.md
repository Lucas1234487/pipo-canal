# C2: cada aprendizado dos reels (handover 0042) e da auditoria 12/12 tem onde a produção lê + trava ou juiz? (backlog C2, 17/12)

Método: para cada regra, procurei o texto em docs/sistema, docs/diretor/prompts e specs (o que a produção lê) e a checagem em kit/*.py ou item de docs/sistema/roteiro/juiz.md. Testes de kit/testes: 232 funções passam, 0 falham (test_musica_ambiente não roda sem cairo; ambiente).

## Com trava de código (FALHA) e texto lido pela produção
F6 assinatura (A1) · lugares da biblioteca (A2) · centro livre/sem barras (A3) · spot-the-clue imparcial (A4) · prova de crença (A5) · aval e "troca" (A6) · pipo_charme (A7) · P0 Pipo não fala (contrato_roteiro) · story loop (story_loop.py, FASE_FALHA) · vocabulário de IA no gancho (texto_humano.py, via gancho.py) · verbo de pedido (F4) · loop e promessa do longo · duração do longo 6 a 9 min · licenças de mídia · grade CEDO · slots e fuso da trava (B1) · pronúncia (pronuncia.py, G3 2b) · título/template (story_loop.py AVISO).

## Coberto só por item do juiz (sem trava de código; aceitável porque exige leitura)
AN1 1º segundo estranho (juiz 1) · AN2/AN3 mito->verdade e inusitado, pico até 10 s (juiz 3) · AN8 `pra_quem` (juiz 2; contrato_roteiro ainda cobra o campo antigo `pra_quem_manda`) · AN9 C é história com personagem (juiz 3) · F7 cartão do próximo episódio e F1/L1/L2 loop (juiz 5) · título escrito antes (juiz 7) · fato com 2 fontes (juiz 6) · Pipo apresentadora >= ~14% da altura, explicação nunca vira slide, zonas seguras, corte que segue o olhar (decupagem.md + QA_claude).

## Só no papel: sem trava e sem item de juiz (lacunas reais)
1. **AN2b** mito >= 40% da duração com 2-3 provas. Nenhum campo no roteiro.json; juiz 3 só cobra "pico até 10 s", o que até contradiz a virada tardia da AN2b (conflito de regra: Lucas decide qual cede).
2. **AN4** polêmica leve (pergunta que abre 2 lados): sem campo `lados`.
3. **AN5** React/direito autoral: licencas.py valida mídia, mas nada exige `recriado_2d` ou licença quando o vídeo é react.
4. **AN6** chamada final por rede: só há checagem de `comentario_fixado` não vazio, não de ser diferente entre PT e EN.
5. **P1** Pipo curiosa e cética: decupagem exige `pipo.reacao` mas aceita qualquer valor (falta lista fechada duvida/aproxima/espanta).
6. **Narrador fixo** em série/longo: nada compara a voz com `idioma.VOZ_PADRAO` (e G2_roteiro.md linha 8 ainda manda "variar a voz"; contradição para o Lucas, ver pergunta abaixo).
7. **E-IDIOMA**: `meta.experimento_idioma` não é exigido em dia de bloco PT.
8. **2º longo na mesma semana ISO**: só o slot limita, nenhum guardrail barra.
9. **Janela do Chrome**: passos não gravam `janela.<passo>` no agendado.json; o vigia não alerta `publicado:false` com mais de 24 h (L013 já cobre vídeo não publicado; falta o carimbo por passo).
10. **QA só técnico**: guardrails.py ainda trata nota do QA/Gemini < 7,5 como gatilho; QA_claude.md diz que nota não trava.

## Docs que a produção lê e não citavam a ferramenta (corrigido neste commit)
- texto_humano.py (trava de vocabulário de IA) não estava em G2_roteiro.md: adicionada a linha.
- mede_lote.py (medição dos lotes) não estava em G6_metricas.md: adicionada a linha.

## Perguntas só do Lucas (nenhum código mudou por causa delas)
- Narrador: 1 voz fixa do canal (nucleo/série) ou variada por tema (G2 linha 8)? Hoje os dois estão escritos.
- AN2b x juiz 3: com mito >= 40% a virada fica depois dos 8 s; o "pico até 10 s" continua valendo?

## Respostas do Lucas (18/12, "Aprovo tudo")
- Narrador: fixo em série e longo (`idioma.VOZ_PADRAO`), variado nos avulsos. G2_roteiro.md corrigido.
- AN2b x juiz 3: o juiz cobra "momento forte até 10 s" (imagem estranha ou 1ª prova); a virada do mito pode vir depois dos 40%. juiz.md corrigido.
