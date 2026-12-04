# QA-Claude 2026-12-04_C
VEREDITO: APROVA (após reconferência; a rodada 1 era CORRIGE, itens 1-5 abaixo, todos resolvidos)
1. [9,05-10,87 s] Gaveta lê como caixa solta colada na frente das portas (sem vão nem laterais). Correção: vão escuro no armário atrás, laterais ligando a frente ao vão e sombra no armário.
2. [9,05-14,3 s] Pipo parada: roteiro diz que puxa a fita e joga os ingredientes; eles se movem sozinhos. Correção: braço/inclinação da Pipo puxando a fita (~tw "fizeram") e um arremesso por ingrediente.
3. [10,9-12,2 s] "Raiz de montanha" lê como montanha com pernas e cobre o olho/rosto da Pipo. Correção: raízes afinando e ramificadas, com terra/pedra, sem "joelhos"; trajetória à direita da Pipo, sobre a panela.
4. [6,14-6,28 s] "CLANG!" fica só ~4 quadros (cena do lobo entra em 6,28). Correção: início da cena 4 de 6,28 para ~6,55 s, mantendo o CLANG em 6,14 (não cobre "pula").
5. [6,14-6,28 s] Raios do clang caem nas costas do gato (parecem espinhos) e não na colher. Correção: ancorar o estouro na colher, longe do gato; Pipo inclinada na ponta dos pés (hoje está parada, de pé).
Gemini conferido: gaveta s9 = procede (item 1). Montagem chapada s11 = falso (há sombra/camadas; o defeito é o desenho, item 3). Fundo gradiente s16 = falso (16,16 s é flash + luz quente na mesma cozinha). Pipo sem papel = falso no começo (reage ao gato); ver item 2. Rugido em 6,3 s = opcional.
Checklist 1-9: flutua só o do item 1; fundo conversa (cozinha; lobo; janela); sem bloco escrito; chão/sombra ok; gancho e semente no 0 s ok; virada ok; sem obra protegida; fotos: nenhuma.
A2/gancho.py: PASSA (voz 0,25 s, rosto surpreso, "NÃO É NINJA"). Ângulo novo ok (12-03_C é "E se" do oxigênio). Fatos: 2 fontes por fato em fatos.md, marcado como mito (links não reabertos).
Gato: 4 patas, 1 cauda, sem erro anatômico visível. Estouro 16,16 s entra depois de "gato" (fim 16,09) e não tapa legenda; "Gastaram" 16,43 s.
Loop: quadro 0 e último (20,77 s) batem (diferença só a legenda). Pergunta na tela até ~20,55 s. Nota menor: Pipo volta de pipoca a espiga no corte de 19,46 s (aceitável pelo loop).
Técnica: -14,4 LUFS, pico -1,3 dB, sem quadro preto, legendas legíveis. kit/qa_check.py não verificável aqui (faltam qa_scene/layout na pasta): rodar após o re-render.
RECONFERÊNCIA (upload.mp4 de 03:59; quadros 6,17/6,40/9,40/10,40/11,30/12,20/13,00/14,00 s):
1 ok (gaveta aberta com fundo e laterais). 2 ok (Pipo segura a fita e estende o braço; braço ligado ao corpo). 3 ok (raízes ramificadas, sem cobrir o rosto).
4 ok (cena do lobo em 6,56 s; CLANG legível ~0,4 s, "PULA" livre). 5 ok (estouro na colher, longe do gato; Pipo inclinada).
Rosnado em 8,91 s: pela marcação não cobre "anões" (9,15 s); não ouvido. -14,1 LUFS, pico -1,2 dB, sem quadro preto, 20,8 s.
Nota menor, não trava: em 12,2 s a raiz que afunda aparece desenhada à frente da parede da panela.
VEREDITO: APROVA
