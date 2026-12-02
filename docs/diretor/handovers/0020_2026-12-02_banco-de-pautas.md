# Handover 0020 — banco de pautas fortes (02/12, tarde)

FEITO: pedido do Lucas de 02/12 (temas que chamam atenção: creepypasta e terror, lendas, mitologia, filmes e livros, mundos com regras). Achado: o pedido já estava em 08_HISTORIAS §1 desde 30/11, mas o G1 diário só buscava cotidiano, a posse das 3h37 não via o 08 antes de escolher a pauta, o "seguro" virou lenda desconhecida, e o "e se" ficou sem pilar.
MUDOU:
- docs/sistema/09_BANCO_DE_PAUTAS.md (novo): duas trilhas (M = atualidade diária; H e C = banco), 14 famílias, filtro "chama atenção" (5 notas 0-2, passa com 7 sem zero em aposta/provado; sopa de pedra = 2, Gelert = 4), rotação, direitos (Lucas 02/12: citar nomes pode; copiar texto, trecho, música, logo ou desenho igual, não).
- dados/banco_pautas.jsonl: 52 pautas (31 H, 21 C) com premissa, gancho, virada, prova e o que checar (2 fontes no roteiro).
- kit/pauta.py (proximas, livres, usar, add, checa) + kit/testes/test_pauta.py; kit/gancho.py cobra o bloco "pauta" no H e no C; kit/estado.py põe a seção "Pauta" com H e C de hoje e amanhã no ESTADO.
- G1 (duas trilhas, dev-banco no domingo), G2 (seção PAUTA DO BANCO), 03_CICLO, 08 (direitos), PAUTAS.md, 00_LEIA_PRIMEIRO, EXPERIMENTOS (E8, julgar 13/12; ler no YouTube porque o E5 mexe no IG).
NÃO MUDOU: abertura A2 (E3 até 09/12), duração e loop do C/M (E4 até 11/12), duração do H, trilha de atualidade do M.
PRÓXIMAS (rotação): 03/12 H regras do porteiro da noite, C e se o oxigênio sumisse 5 s; 04/12 H Midas abraça a filha, C o raptor de Jurassic Park era um peru; 05/12 H Mary Celeste, C o gato e a corrente do Fenrir.
VALER: na main desde 02/12 (commit e5bc673), com o "faz todos os ciclos sem depender de mim" do Lucas (15:10). Vale a partir da produção das 3h37 de 03/12: o ESTADO mostra a seção Pauta e o kit/gancho.py cobra o bloco "pauta" no H e no C.
AO USAR: `kit/pauta.py usar <id> <data>` quando o vídeo entra na fila; commit do banco.
CICLO 07 (chegou na main depois): o experimento do tema virou E8, porque o ciclo 07 usou E6 (série) e E7 (remake). A série do E6 sai de 12/12 e precisa do bloco "pauta" (H-MUNDO); o campo "serie" libera a família repetida na parte 2 (kit/pauta.py, teste novo). O banco de ganchos do ciclo 07 cuida da 1ª fala; o banco de pautas, do tema: não se cruzam.
CUSTO: 1 agente de leitura web (web-fetch); resto direto.
