# Como refazer (short da manga, 28/12)
voz.py -> som.py -> monta.py -> gera_meta.py. Temporários em /tmp/r28.
- tracos.py: personagens e peças. cozinha.py: cenário da madrugada. cenas.py: delegacia e cordel. filme.py: linha do tempo, legenda e frase.
- Olhar antes: `python3 filme.py folha saida.jpg 0 3.3 7 14 32`.
- Mudou só a frase? Apague /tmp/r28/p_A_0.mkv e p_B_0.mkv e rode monta.py: só os 7,4 s do começo renderizam de novo.
- Depois de gerar os dois upload.mp4, rode gera_meta.py (grava o sha256).
- Versão A = frase do padrão; versão B (pasta 2026-12-28_SB) = título curto. O resto é igual.
- vo() e neto() aceitam as duas poses (copo na boca, chinelo erguido): servem para outros vídeos com os mesmos personagens.
- Vozes: o Lucas não gostou das vozes da vó e do neto (tom alterado). Nos próximos, só o narrador fala; personagem reage sem voz.
