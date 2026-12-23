# QA-Claude independente (só técnico) — 2026-12-24_K1
VEREDITO: REPROVA (só pelo kit/camadas.py, saída 1; o resto do vídeo está técnico OK)

Camadas (REGRAS §11): gravei WORK/qa_camadas.json sem abrir camadas_produtor.json. O script reprova por VOCABULÁRIO, não por física: o mapa do produtor usa os trechos "abertura / trecho / cena_final" e nomes de elemento que o QA não podia saber sem abrir o arquivo ("legenda/painel/fundo/titulo/pipo" não existem lá). Visualmente: atravessa, flutuando, fora_de_escala e ordem_errada vazios (painel 840x640 sobre fundo desfocado, tela e legenda por cima, Pipo da cena final em cima do céu). Para passar: alinhar os nomes (produtor ou QA com os ids do mapa) e rodar de novo.

Achados objetivos (upload.mp4 720x1280, 39,9 s, 30 fps):
- Quadros cheios 0,1/1/3,5/8/13/18/23/28/33/36/37,5/38,5/39,7 s: sem corte, sem texto fora do quadro; legenda em y≈0,77 (borda inferior ≈0,80, no limite da zona segura, sem cobrir rosto/objeto; Pipo e botões livres).
- Legenda x fala: "Armstrong pisou lá" (31,5-32,5 s; nome certo, não o "Níl Ármistrong" do longo), "3,8 CM POR ANO" / "centímetros por ano", "2,5 SEGUNDOS", "+2 METROS desde 1969", "mais de dois" batem com o roteiro.json.
- Abertura própria: 1ª fala "A Lua está indo embora, e dá pra medir." (≤12 palavras, 2,47 s), título na tela em 1 s; quadro 0,1 s tem só o fundo desfocado + espiga Eco (título entra logo depois).
- Cena final 3 s (36,9-39,9 s), UMA chamada ("Siga o PipoPop"), Pipo charmosa acena, iris-out; fim em preto, início no refletor = sem loop.
- Som: tum/pim registrado em som_pipo.json (em 0,0); há picos de áudio logo em 0,3 s, não separei da voz no ouvido. Loudness −14,1 LUFS, LRA 1,8, pico −0,9 dB (quente, sem clipar). faixa_en.mp3 39,915 s vs vídeo 39,900 s (Δ15 ms, OK).
- guardrails.py: PODE AGENDAR; só AVISOS (grade_dia 1 corte, sem cenas.json, sem estilos_candidatos).
Sugestões (não travam): na cena final a tela "Siga o PipoPop" repete a legenda; 3 s de iris-out preto no último quadro.
