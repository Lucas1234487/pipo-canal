# QA-Claude 2026-12-01_M (golpe da voz clonada) - quadros 720x1280 a cada 2 s + 7 e 9 s

VEREDITO: CORRIGE (4 ajustes pequenos, 1 rodada; nenhuma regra dura)

## Checklist visual (08 §2 / QA_claude.md)
1 Flutua? Pipo espiga (0-6 s, 12 s) tem pés no piso mas sem sombra de contato; pipoca pós-estouro (7 s) quase sem sombra. Mãe e objetos apoiados no balcão. OK com ressalva (achado 3).
2 Fundo conversa com a fala: UMA cozinha à noite do início ao fim; celular/story/agenda/grupo/ímã batem com cada trecho. OK.
3 Personagem sem papel: só mãe, estranho (onda), Pipo. OK.
4 Objeto-bloco com palavra: nenhum; bule, fruteira, panela, relógio, utensílios desenhados. OK.
5 Profundidade: balcão em primeiro plano, mãe, fundo com azulejo/janela/geladeira; mas armários chapados e piso é só uma faixa xadrez fina embaixo. Aceitável.
6 H: n/a (é M). Gancho: celular "FILHA" + rosto do estranho + "NÃO É ELA" funciona mudo no quadro 0. Plot/emoção semeados em 0-2 s. OK.
7 Direito autoral: nada protegido; McAfee citada como fonte (fala/descrição ok); música cc0-mystery CC0 registrada em assets/musica/proveniencia.tsv. OK.
8 Posição impossível/escala: nada no teto, janela na parede, relógio na parede, escala mãe/geladeira/balcão/celular coerente (celular grande por ênfase). Ver achado 1 e 4.
9 Dado "3 SEGUNDOS": 6-8 s, letra enorme amarela no terço de cima, rótulo "pra clonar uma voz" e "fonte: McAfee Labs" (pequena mas legível). OK.

## Som
-14,0 LUFS integrado, pico -1,6 dBFS, LRA 1,5; AAC, 720x1280 H.264, 27,87 s. Legenda palavra a palavra com destaque, na faixa certa, nada cortado. Sem stems para medir voz x SFX x trilha; RMS por segundo estável (-12 a -19), sem estouro. Gemini também não achou problema de mixagem. OK.

## Fatos vs fatos.md
Cada fala tem 2 fontes lidas. "Clonaram com só três segundos" (McAfee, 85% de semelhança) sem dizer "perfeita": ok. "Um vídeo curto no story já pode bastar" como possibilidade: ok. Pressa, número salvo, palavra da família: ok (Serasa/ESET/FolhaPE). "10 segundos" é enquadramento, não fato (declarado). 830% e Visa corretamente fora.

## Gemini (média 8,6; visual 7)
Apontou espiga "flutuando" (procede em parte: sem sombra, achado 3), "sem papel" (Pipo é a testemunha fixa, ignorar), "flat/sem profundidade" (estilo, não trava), nuance dos 85% (descrição já cita McAfee 2023; ver achado 4). Sem erro de português.

## Achados corrigíveis
1. Continuidade de objeto (6-8 s): a tela do celular da mãe mostra o cabeçalho do chat "MÃE", mas quem recebe é a mãe e a mensagem vem da FILHA; trocar o cabeçalho para "FILHA" (ou "NÚMERO NOVO"), igual ao resto do vídeo.
2. Janela (todas as cenas, topo): o toldo/persiana amarelo com blocos em degrau parece defeito de render, não objeto reconhecível; redesenhar como cortina ou luzes da cidade, ou escurecer.
3. Sombra de contato da Pipo (0-6 s e 12 s, espiga e pipoca): elipse escura embaixo dos pés no piso; a pipoca no estouro (7 s) sem sombra parece pairar.
4. Sobreposições pequenas: balão "URGENTE!/NÃO LIGA" cobrindo olho e rosto da mãe (10-12 s, mover para o lado/cima); botão verde cobrindo "FILHA" na agenda (16-18 s); "NÃO É ELA" repetido no título e na legenda a 24 s (trocar o título por "ELA ESTÁ EM CASA"); rótulo do dado: acrescentar "(85% de semelhança)" na fonte pequena para blindar o cético.

## RECONFERÊNCIA (rodada de correção, 01/12)
1 Cabeçalho do chat 6-8 s: CORRIGIDO ("FILHA", cozinha_m.py); conferido no quadro de 12 s do upload.mp4 (cabeçalho verde "FILHA").
2 Toldo em degraus: CORRIGIDO (duas cortinas lisas com bainha curva em cenarios2.py); conferido em 1, 7, 12, 17 e 24 s do upload.mp4, sem degraus.
3 Sombra de contato da Pipo: CORRIGIDO (pipoca pós-estouro desenhada +88 com os mesmos pés da espiga e sombra larga; piso xadrez menos preto para a sombra aparecer). Checagem em script: valida() de C.py e M.py acusa "Pipo sem apoio" / "Pipo sem sombra de contato" salvo "flutua" declarado (testes em kit2d/testes/molde_C e molde_M, todos PASSOU). Validador do C rodado no 2026-12-01_C: sem erro de Pipo.
4 Sobreposições: CORRIGIDO (balões URGENTE/NÃO LIGA/manda o Pix movidos para a direita, fora do rosto; botão verde da agenda menor e fora de "FILHA"; título do 24 s agora "ELA ESTÁ EM CASA"; fonte "McAfee Labs, 2023 (85%)" legível sob o dado). Conferido por quadro nos itens acima e pelo qa_check (APROVADO, 0 reprovações).
Som: -14,3 LUFS, pico -1,1 dBFS. upload.mp4 720x1280, 2,95 MB, 27,93 s.
