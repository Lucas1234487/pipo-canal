# Bilhete do produtor (M 22/12): desvios da decupagem
- Tempos reancorados no timing PT real (20,53 s; a estimativa era 22,84): cortes em 4,18 / 7,40 / 9,72 / 11,95 / 13,52 / 16,44 / 19,40 s. Roteiro não mudou.
- Câmeras: o centro da CAM1 desceu (y 0,45) para a cabeça do moço sair da faixa da legenda (y 0,27); T7 termina em zoom 1,3 (decupagem: 1,45).
- T1: vizinho "agachando com isqueiro" = pose apontando para baixo (sem isqueiro, sem agachar); faísca no pavio. Pintinho "cochilando de olhos fechados" = olhos abertos, parado (bicho não tem olho fechado).
- T2: bateria dispara faíscas/fumaça e os leques (5 explosões + 2 balões POW) enchem o céu; os rojões sobem como riscos no céu, não saem dos tubos da bateria. Pipo pula na panela, tampa levanta e bate (clang).
- T3/T4: "um olho espia na fresta" = cabeça da Pipo aparece sob a tampa entreaberta (tampa gira 14°); pintinho vem para junto da mesinha, sem bico exato na tampa.
- T4/T5: carimbo MULTA desce e carimba o papel (marca fica); papel sem "polícia". Estouro da Pipo no "multa": tampa gira no ar, flash, treme.
- T6: caixa azul abre (tampa levantada) e chuva prateada sem balão; moço tira o abafador (vai ao pescoço). Cachorro "rabo abanando" não feito.
- T7/T8: Pipo NÃO tapa os ouvidos com as duas mãos nem dá de ombros (o motor não tem): só rolhas, aponta o céu, pula, pisca e estoura no último segundo.
- Peças novas: kit2d/fogos_m.py + teste kit2d/testes/fogos_m/teste_fogos_m.py; acessório rolhas_espuma (acessorios.py); relógio 24 h (lugar com "relogio_24h" mostra 23:58; os outros quintais seguem "11:58 PM"); registro em render2d.py. Sons novos (earshot) em assets/sfx/earshot, registrados em LICENCAS.md.
- Áudio: compose saía a -15,2 LUFS com pico -1,4; refiz o ganho + limiter no final_pt (-15,0 LUFS, pico -2,4 no upload). Não chegou a -14 sem estourar o pico.
- "São Paulo" na faixa EN: kit/pronuncia.py só tem tabela PT e a faixa_en.py não o chama; não há ajuste aplicado. Não consegui ouvir/transcrever (faster-whisper quebrou com o av do ambiente). 
- Aviso do render: legenda/pílula ok no qa_check (0 alertas). Vinheta escura do lofi existe nas bordas (é do estilo).
não conferi: pronúncia de "São Paulo" do Andrew; Pipo com rolhas nas T6-T8 só vista pequena; moço sentado "no degrau" é banquinho do motor.
risco: mito de 3 falas no início mostra leques de fogos cobrindo o relógio da janela; Gemini pode estranhar o pintinho gigante ao lado da Pipo.
