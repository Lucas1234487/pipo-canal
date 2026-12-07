# Handover 0037 - rodada avulsa 07/12: 3 shorts EN no ar hoje
MUDOU HOJE: M (Christmas pickle) 20:00, C (reindeer eyes) 21:00, H (Voynich) 22:00, todos 07/12 (-03:00). YouTube EN via Metricool (ids 458230237, 458230266, 458303489); IG/FB com upload_pt.mp4 via Buffer, mesmo horario. faixa_pt: publicada=false, "espera Chrome" nos 3 (a vigia sobe no Studio).
QAs: M QA-Claude APROVA; C corrigido (cenario c0, T4, legenda T1/T9) e QA novo APROVA (Gemini 6,4, abaixo_do_qa); H: 4 rodadas de QA novo (CORRIGE x3 -> APROVA), Gemini 8,4 (da versao 1, nao refeito).
H: guardrail estilo_escolha (escolha as cegas) apontava mapa_antigo (8) contra quadro_investigacao (6); o produtor tinha usado o perdedor, entao o H foi refeito em mapa_antigo (kit2d/estilos/mapa_lugares.py). LICAO produtor: rodar escolher.py ANTES de produzir, nao depois (custo: ~1 render inteiro).
Pendencias: decupagem do H ainda cita "paineis de pedra/cortica" (textos de lugar); T5 diverge da decupagem em gosto. Gemini 429 no pesquisador de tendencias (so WebSearch).
CUSTO: ~14 agentes (sonnet exceto 1 roteirista opus ~124k tokens); produtor H v1 287k, refazer mapa_antigo 270k (acima do teto 150k), correcoes 108-115k, QAs 75-123k cada.
PROPOSTA: gerar o produtor do H ja com o estilo vencedor; criar checagem em script no inicio da producao (estilo_escolha) para nao repetir.
