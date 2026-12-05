# QA-Claude, 2026-12-05_M
VEREDITO: APROVA (após a reconferência abaixo; 1ª rodada foi CORRIGE)
Sem REGRA DURA: nenhuma arte, logo ou personagem do jogo (silhueta, skyline e controle genéricos; "GTA VI", "Lucia", "Vice City" só como texto factual). Data 19/11/2026 do Gemini = falso positivo.

## Corrigir (1 rodada)
- 15,5-18,5 s: legenda "PRIMEIRA PROTAGONISTA MULHER" encolhe, cobre mãos/controle e tem riscos dentro das letras (também leves em 3,8 e 12,5 s). Quebrar em 2 blocos no tamanho padrão; desenhar todo o contorno antes do preenchimento.
- 13,1-15,5 s (fatos.md): "US$ 800 mi" e "quase 5x" têm só 1 fonte (Fox citando Reuters). Registrar 2ª fonte (ex.: comunicado da Take-Two de 2013).
- roteiro.json: falta o campo "angulo" (item 11). Preencher.

## Menores (consertar se couber)
- 0-1,5 e 20,5-22,1 s: sombra do rapaz longe dos pés (parece flutuar). Centralizar a sombra sob os pés.
- 0-2 s: mãos cobrem a conversa; "oi?" ilegível. Baixar as mãos e ampliar o balão.
- 18,6-20,5 s: controle some quando ela ergue as mãos. Deixar no colo ou no sofá.

## Checklist
Fatos batem entre fala, tela e descrição; fala atribui a estimativa à Rockstar. Fundo: uma sala só, coerente, com chão e profundidade; TV acompanha Lucia e cidade.
Gancho: kit/gancho.py PASSA (aviso: 64 palavras); voz em ~0,25 s; fim com pergunta e loop. Áudio -14,7 LUFS, pico -1,0. Sem fotos. Nada parado > 3 s na amostra a 2 qps.

## Correções aplicadas (produtor)
Conferidas por quem corrigiu (não é QA independente), em quadros do render novo.
1. Legenda: kit/compose.py agora quebra o bloco largo demais em vez de encolher e desenha todo o contorno antes do preenchimento; falas inalteradas. Controle e mãos subidos, acima da legenda.
2. fatos.md: GameSpot e Engadget acrescentados como fontes dos US$ 800 mi (URLs enviadas pelo coordenador; não as abri).
3. roteiro.json: campo "angulo" preenchido (WORK e fila).
4. Sombra do rapaz sentado sob os pés; mãos baixadas e balão "oi?" ampliado; controle apoiado no braço do sofá quando ela ergue as mãos.
qa_check pt: APROVADO na parte automática. avaliacao_gemini.md e compara.md são de corte anterior.

## Reconferência (QA-Claude, rodada de correção)
VEREDITO: APROVA
Quadros do render novo (2 qps): legenda de 15,5-18,5 s em blocos, sem riscos; "angulo" preenchido; sombra sob os pés; "oi?" legível; controle fica no braço do sofá em 18,6-20,5 s.
US$ 800 mi: abri GameSpot e Engadget; ambos confirmam o valor em 24 h.
Resto menor, não trava: 2º balão da conversa coberto pelas mãos (0-2 s).
