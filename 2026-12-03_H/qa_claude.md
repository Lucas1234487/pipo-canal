# QA-Claude - H 03/12 (Midas, 2 capítulos, loop) - 49,3 s
VEREDITO: APROVA
2ª passada (upload.mp4 novo, quadros em qa_h2): os 4 achados da 1ª passada estão resolvidos; sobra só gosto.
R1 46,4-48,5 s: sem choro nem salto para sorriso; rei assustado, com suor, olhos marejando ao abrir os braços.
R2: mãos separadas ao lado dos joelhos, fora da legenda; braço aberto em 48,4 s cabe no quadro.
R3 7,7-9,5 s e 46,4-48,5 s: o prato sumiu; lê como joelhos, com sombra. Velho levanta sem sobra. (Gosto: joelhos parecem almofadas.)
R4: pão e clank (32,6 s) antes; cartela CAPÍTULO 2: A FOME em ~33,6-34,5 s, sem cobrir rosto; depois a água.
Gosto, não trava: legenda 'na boca' ainda na tela quando a cartela entra; a mordida não mostra dente quebrando.
Loop: quadro 1480 = quadro 0 (só muda a legenda). Áudio sem clique (salto 0,0002), ~80 ms de queda na emenda; medido, não ouvido.
gancho.py PASSA (2 avisos); revisão automática sem reprovações. Horário 20h13: ordem do dono, ok.
Registro da 1ª passada (resultado na época: CORRIGE), itens pedidos:
Correções (1 rodada, nesta ordem):
1. 47,2-48,0 s: o rei berra chorando (olhos fechados, jorros) e em 48,0 aparece sorrindo. Tirar expr(...,"chorando") (gen_cenas.py l.339); manter "nervoso"/olhos marejados abertos até o corte e não pular para "feliz" (l.342: usar a mesma emoção, abrindo para sorriso leve).
2. 46,4-48,0 s: as duas mãos douradas se fundem num borrão no peito, sob a legenda. Em rei_joelhos k=0 (l.334), afastar as mãos (cerca de ±110) e baixar para fora da legenda, dedos legíveis. Em 48,4 s encurtar o braço aberto (385 -> ~300): estica demais e as mãos saem do quadro.
3. 7,7-10,3 s (velho) e 46,4-48,5 s (rei): o "ajoelhado" parece gente em cima de um prato; em 9,9 s o disco fica com o velho já de pé. Trocar os ovais por dobra de túnica/joelhos no chão com sombra, e sumir com ela ao levantar.
4. Forma (midas_capitulos.md, item 2): Cap. 1 termina na mordida no pão; passar a cartela 2 de ~30 s para ~34,4 s (antes de "Bebeu água"), sub "A FOME", com clank na mordida.
1ª passada, ok: título cabe, braços ligados, rostos livres, checklist 4-7 e 9-11, fatos F1/F2 com 2 fontes (Gutenberg e Ovídio não relidos pelo produtor), sem fotos.
Gemini (lida na 1ª passada): 'filha vira ouro aos 0:43' não existe no vídeo; ignorar.
