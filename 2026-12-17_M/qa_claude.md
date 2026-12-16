# QA-Claude 2026-12-17_M, rodada 2 (EN e PT; só técnico)
Quadros em /tmp/qb (T2 4 s; T5 13 s; T6 17 e 18,5 s; T7 20 s; EN e PT; mosaicos m.jpg e m_pt.jpg). kit/gancho.py: ABERTURA A2 PASSA (0 falhas; só avisos).
VEREDITO: APROVA (EN e PT)
Item 1 (T6, legenda x pílula MAGIC?): verificado. Aviso do kit "y 0,21 bate em y 0,17" é só geométrico: nos quadros reais (17 e 18,5 s, EN e PT) a legenda fica numa faixa livre abaixo da pílula, sem tocar nela. Não cobre texto de tela, rosto (mãe y ~0,50; Maya ~0,85), Pipo (y ~0,77) nem o elfo (y 0,28-0,38, x 0,68; legenda termina antes).
Item 2 (T2, 2 elfos): verificado. Em 4 s só o elfo na farinha; estante sem elfo; volta no T3 (5,38 s).
T5 (13 s) e T7 (20 s): legendas y 0,45 sobre lareira/estante, fora de rostos, Pipo e botões; nada abaixo de y 0,80. T2 y 0,28: acima da cabeça da mãe, sem cobrir a pílula.
Itens anteriores (Pipo mudo, pergunta no fim, fatos, pés no chão, sem "made for kids", áudio sem estouro): sem mudança, seguem OK.
Pendente do publicador (não é defeito do vídeo): pronuncia_pt.json ainda "sem áudio"; conferir o PT de ouvido antes de agendar.
Sugestões (não travam): pílula "3:00 A.M." cobre parte do relógio no T2; legenda T1 e T6 coladas na pílula (gap pequeno); escala pequena no quadro 0; 53% e 31x15 com 1 fonte primária; folha_modelos.jpg não gerada.
