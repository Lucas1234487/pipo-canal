# QA-Claude - 2026-12-03_M
VEREDITO: APROVA
2ª passada (novo upload.mp4, quadros novos): 1,3 / 2,0 / 18,1 s com cotovelo para baixo, sem o toco sobre a vó; 16,7 / 17,7 s mão com a passa visível.
Fonte na tela (14 s) legível: 'TudoGostoso e Diário do Pará'. Descrição com 'Conta-se que' / 'The story goes'. qa_check automático APROVADO; duração 18,37 s.
Varredura a 2 qps: não vi problema novo; loop OK. Resta, sem travar: antebraços do adulto e da vó se cruzam em X e a passa fica rente ao braço dela (16,7/17,7 s).
Seguem sem travar: Pipo age pouco; fala sobre Roma sem ressalva; áudio não ouvido por mim.
--- Registro da 1ª passada (versão anterior do vídeo; resultado: CORRIGE) ---
1. [1,3-2,7 s e 17,9-18,2 s] Cotovelo do adulto vira para cima/direita: o antebraço vira um toco solto sobre a vó (parece 3º braço), no gancho.
   Correção (gen_cenas.py, abertura): mao_d=[loc(AX,550,940), loc(AX,550,940)]. No S5: caminho[2]=loc(AX,545,940).
2. [~16,6-16,8 e ~17,6-17,8 s] A mão com a passa some atrás do antebraço da vó. Correção: caminho[0]=loc(AX,560,962) (era x=595); conferir o quadro.
3. [12-16 s, mesmo render] Fonte na tela: trocar por "Fontes: TudoGostoso e Diário do Pará" (a secagem no verão vem do TudoGostoso, não do Diário/Forbes).
Depois de renderizar, olhar 1,3 / 2,0 / 16,7 / 17,7 / 18,1 s e rodar kit/qa_check.py.
Mãos: garfo, colher e passa estão de fato seguros; o defeito é do braço, não da pegada.
Loop: 18,33 s volta à composição do quadro 0 (cara, garfo, vó, texto, Pipo espiga) - OK.
Fatos: Roma (secar no verão, comer no inverno) e fartura conferidos nas páginas; não é falso. A fala afirma o que o TudoGostoso diz com "teria": leve exagero,
   e só 1 fonte para a parte do verão. Sem refazer voz hoje; na descrição, usar "Conta-se que, na Roma antiga..." (PT e EN). F3/Forbes não reaberta.
Checklist: 1 sem flutuação indevida; 2 fundos conversam; 3 sem intruso; 4 sem bloco escrito; 5 chão/balcão/sombra OK; 6 n/a (M); 7 sem obra protegida;
   8 braço (item 1); 9 passa/vó semeadas no quadro 0; 10 gancho.py PASSA; 11 ângulo novo (comparação de esqueleto só pelo histórico); fotos: nenhuma.
Menor, não trava: Pipo quase não age (meta diz "cata, guarda, prova"; não vi passa na mão dela nos quadros). Não ouvi o áudio.
Gemini: legenda "pôs passa" está correta; "Roma romantizada" procede em parte (ver Fatos). Nenhuma REGRA DURA.
