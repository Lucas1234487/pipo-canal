# Brief PRODUTOR (Sonnet) - 2026-12-03_C - repo /home/claude/pipo-canal, pasta fila/2026-12-03_C (branch fila).
Entrada: roteiro.json (aprovado; cada linha tem "shot") e fatos.md. NÃO altere o texto da fala.
Leia SÓ: docs/sistema/08_HISTORIAS_E_VISUAL.md §2, docs/sistema/specs/G2_roteiro.md (ABERTURA A2 e CURTO EM LOOP), o que precisar de kit2d/CENAS.md, o molde e, como MODELO, gen_cenas.py + meta.json de fila/2026-11-30_C. Copie e troque objetos, textos e tempos; NÃO reescreva do zero. Teto 150 mil tokens.
Lugar: quarto_noite (Molde de kit2d/moldes/C.py). Marcos NÃO; um homem novo.
ESTILO: rode TUDO (render, testes, valida) com export PIPO_ESTILO=classico (o experimento E4 exige o visual antigo hoje).
Objetos desenhados (nunca bloco com palavra); nada flutua sem motivo; rosto/texto fora da faixa da legenda (0,60-0,72); nada parado > 2,5 s; C/M em LOOP: último quadro igual ao quadro 0, sem cartão final, sem fade, sem silêncio no fim; duração 18 a 28 s.
Fluxo: kit/tts.py -> cenas.json -> `python3 kit/gancho.py fila/2026-12-03_C --pilar C` sem FALHA -> render (frames em /tmp/claude-0/heavy, NUNCA dentro da pasta) -> compose (voz dominante, ~ -14 LUFS) -> kit/qa_check.py pasta pt -> upload.mp4 720x1280 < 3,8 MB -> qa_sheet_pt.jpg -> meta.json completo (mesmos campos do modelo; "pilar":"C", "abertura":"A2", titulo <= 50 com palavra-chave no começo, descricao com a pergunta de interação na 2ª linha, titulo_en/descricao_en, 3-5 hashtags com #PipoPop, comentario_fixado, horario_sugerido "2026-12-03 18:47", "melhoria_aplicada" do roteiro, "vs_anterior", "estilo_animacao").
No fim: ffprobe + de dentro de fila/: python3 ../kit/guardrails.py 2026-12-03_C (falta de avaliacao_gemini.md/qa_claude.md é esperada). Não faça git add/commit/push.
Devolva SÓ: caminho + até 10 linhas.
