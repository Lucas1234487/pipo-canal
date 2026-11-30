VEREDITO: CORRIGE (sem REGRA DURA; fatos e legenda ok; defeitos de mixagem e de cenas que cabem em 1 rodada)

Gemini conferido: legenda 8 s TEM "promessa" ("É QUE PROMESSA DE ANO NOVO NINGUÉM CUMPRE", Gemini errou); pop 15,5 s é audível (mas cobre "metade"); trilha de fato inaudível (Gemini acertou); caneca/caderno sem sombra, prancheta e rua: confirmados em parte (abaixo).
1. 8,97-10,6 s, 14,1-14,9 s e 21,6-22,4 s: SFX cobrem a voz (HP300, janela da palavra, voz-resto): "promessa/ano/novo/ninguém/cumpre" -8 a -17 dB (riscar 0,9); "seis/meses" -7 a -11 dB (folha 0,55 + riser 13,7); "prometer/sim" -11 a -17 dB (riscar). Correção em events/gen_cenas.py: riscar 0.9->0.2 e só nos intervalos sem palavra; folha 14,2-14,8 ->0.15; riser 13,7 ->0.15.
2. Trilha inaudível: nas palavras a música fica abaixo de -45 dBFS (resto -46 a -68) e o mix está em -16,6 LUFS (alvo -14). Correção: ganho da música "aventura" +12 dB com ducking leve só sob a fala, e master para -14 LUFS.
3. 15,5-15,8 s (estouro): o pop é forte e audível, mas 3 SFX empilhados (bfh1_hit_07 2.0, pop2 5.0, p_4 3.0 em 15,5) deixam "metade" 5,5 dB ABAIXO do resto (voz -29,7 x sfx -24,2). Correção: mover os 3 para 15,40 e baixar para 1.0/2.0/1.5, deixando "metade" (15,60-16,06) livre.
4. 4,4-6,3 s: tênis/prato/livro "caem" já na borda de trás da mesa, sobre o torso da moça, sem sombra de contato e sem "flutua"; abaixo de cada um há uma plaquinha azul "ACADEMIA/DIETA/CURSO" (bloco com palavra, regra 4; a legenda já diz). Correção: apagar l1,l2,l3 (ou só a legenda), y 0.6->0.68 com sombra_contato, no mesmo plano do caderno.
5. 11-12,9 s: prancheta "ESTUDO" parada no ar ao lado da cadeira, junto à parede (sem apoio, sem "flutua"); gráfico é uma curva genérica. Correção: pn x 0.62 y 0.66 apoiada na mesa (ou na mão da Pipo) com sombra; no 12,89 mudar para as 2 barras 46/4.
6. 17-20,9 s: "correndo" é a moça parada de frente, punhos fechados, de pé na calçada em frente à porta (não corre; parece tocando o ar), Pipo pipoca no asfalto ao lado do carro (sem papel na rua, sem sombra firme); 19,55 s: gráfico em fundo chapado cobalto com 2 "bloco" (tipo bloco com "PROMETERAM"/"SÓ QUERIAM"), a mão da Pipo cobre "SÓ QUERIAM" (20,5 s) e a legenda "CEM" fica sobre o gráfico. Correção: cena 17,0 pose "correndo" (ou ela de perfil andando) e Pipo y na calçada; cena 19,55 Pipo x 0.86 escala 0.42 y acima do rótulo, rótulos n4/n46 y -0.04, trocar tipo "bloco" por barra desenhada sobre a mesa (volta à escrivaninha) para fechar o loop com o final.
7. 4-14 s e 24-29 s (planos fechados): uma faixa amarela/azul/vermelha da cortina pende na frente do topo da cadeira, parecendo uma banana na cabeça dela (ex.: 5 s, 8,3 s, 11,5 s, 26 s, 29 s). Correção: no cenário escrivaninha (kit2d/escrivaninha.py) recortar a cortina na altura da janela ou subir/afastar cx da janela para x<0.12.
8. 9-10,8 s e 21,7-22,8 s: o "braço que escreve" é um tubo azul reto vindo da borda de cima, sem ombro, cruzando a legenda; produtor já avisou. Correção: ancorar mao_escreve no ombro (x≈0.38 da moça), encurtar 35% e inclinar 25°, ou trocar por mão só segurando a caneta.
Ok: 00-4 s quadro 1 legível sem som, Pipo inteira e fora da legenda, "lugar"/"liga_com" em todas as cenas, estouro visível, final com "MINHA PROMESSA" desenhado, legenda=fala, português ok, título/descrição/comentário batem com a fala. Menores: caneca cortada na borda direita em 0-2,3 s; fatos.md tem só 1 fonte real (PubMed; a 2ª é scranton.edu genérico), troque por URL do resumo; "prometer funciona" é correlação (quem se compromete já estava mais pronto): suavizar título para "Prometer ajuda".

## Reconferência (produtor)
1. SFX: riscar 0,9->0,2; folhas (14,2-14,8 e janeiro) 0,55->0,15/0,12; riser 0,5->0,15; msg/tum/slide/whoosh reduzidos (0,3-0,5). Voz no HP300 do upload fica em -15 a -17 dB nas janelas de "ninguém/cumpre", "seis/meses", "prometer/sim" (antes -8 a -17 abaixo do resto).
2. Música: aventura nivelada por dynaudnorm em WORK/som (+2,5 dB); voz x música sob a fala = ~20 dB (stems). Upload -15,2 LUFS, pico -1,2 dBFS (AAC 128k; chegar a -14 estourava o pico; fica -15,2 para manter pico <= -1).
3. Estouro: 3 sons em 15,40 s com 1,0 / 2,0 / 1,5; "metade" fica livre (HP300 em 15,6-15,8 s = -15,7 e -13,6).
4. 4-6 s: plaquinhas apagadas; tênis/prato/livro entram na mesa (y 0,545) com sombra de contato.
5. Prancheta apoiada na mesa (x 0,64) com sombra; o gráfico 46x4 agora é o quadro de parede (6 MESES DEPOIS) em 19,55 s, de volta à escrivaninha (fecha o loop com o final); Pipo longe do rótulo.
6. Rua 17-18 s: câmera 1,3, ela corre (pose correndo + saltinhos) e a Pipo pipoca está na calçada, rosto fora da legenda.
7. Cortina removida do cenário escrivaninha (janela sem cortina).
8. Braço que escreve parte do ombro (manga + ombro arredondado), mais curto; ainda cruza a faixa da legenda porque o caderno fica abaixo dela.
qa_check APROVADO; upload 2,75 MB. Folha: qa_quadros/folha_corr.jpg. frames/ apagado.

## Reconferência (Diretor, 30/11)
Quadros 1 / 5 / 18 / 20 / 28 s do upload final: objetos apoiados na mesa com sombra, sem plaquinhas, cortina fora, final coerente (caderno MINHA PROMESSA + celular AMIGOS). Título trocado ("vai longe"), 2ª fonte no fatos.md. Fica para a escada: gráfico 46 x 4 pequeno no quadro de parede (falta o rótulo 46%) e o sofá entra ~0,3 s antes da fala do 4%.
VEREDITO FINAL: APROVA (após correção).
