# Juiz do roteiro: 2026-12-21_H "A bola de vidro da vovó" (Spot the clue ep. 2, parte 1; rubrica de 8 itens + teste às cegas do cartão)

Aplicado pelo próprio roteirista (sem agente separado), sobre o roteiro.json MESTRE EM PT. Tempo estimado a ~2,75 palavras/s (Antonio +4%), lead 0,15 e as pausas: ~46 s (12 falas, 117 palavras).

## A) Teste às cegas (cartão spot-the-clue, IMPARCIALIDADE)
Feito ANTES de olhar o contrato.culpado e a solucao.md, lendo só o que o espectador recebe na 1ª vez, em velocidade normal no celular: as 12 falas e a descrição dos planos como se veem (o cupom no saco é um papelzinho; a hora impressa só se lê pausando).

Transcrição do que se vê/ouve (versão do juiz):
- Vovó de joelhos diante de cacos dourados; ventilador apontado para a árvore; "O vento não quebrou a bola de vidro da sua vó."
- 20h: a bola inteira num galho de baixo; ao fundo, um presente debaixo da árvore e um pano laranja numa cadeira.
- 21h: cacos. A vovó cobre o peru. "Os três netos têm álibi."
- A Bruna: comprar gelo, fila até quase nove. B Davi: cozinha, louça, a hora toda. C Kátia: quarto, embrulhando presentes, a hora toda. (Mesmo tamanho, mesma câmera, mesmo gesto da Pipo.)
- 21h05, pan: presente "DA KÁTIA" encostado nos cacos; pano laranja na cadeira ao lado da árvore; saco de gelo na ponta da mesa com um papelzinho no nó.
- "Uma das três histórias não fecha." "Bruna, Davi ou Kátia?"

Palpite do juiz na 1ª leitura: **C (Kátia) ou B (Davi)**, sem certeza. O presente dela está grudado nos cacos e é do papel do quarto dela; o pano dele está a um passo da árvore, e "lavando louça a hora toda" não explica o pano na sala. A Bruna parece limpa: o saco de gelo na sala às 21h05 combina com "voltei perto das nove". **Dá para 2 suspeitos (B e C), sem certeza entre eles. PASSA** (não acertou de cara).

Na 2ª leitura (rever/pausar): o pano e o presente já estavam lá às 20h (plano da fala 2), então não provam nada; o papelzinho do saco é um cupom com 20:14, e "fila até quase nove" quebra. Solução única, achável no vídeo, sem saber nada de fora. **PASSA** (justo).

Conferência da imparcialidade: narrador não aponta ninguém (nenhuma frase de condução; trava A4 do gancho.py = OK); 1 fala por suspeito, 12 palavras cada, mesma estrutura; tempo individual A 4,56 / B 4,56 / C 4,56 s (trechos T6/T7/T8 da decupagem) (±20% OK); pista decisiva '20:14' 0 vezes na fala e 1 vez no objeto; 2 pistas falsas (B e C) no MESMO pan, mesmo tamanho e tempo da verdadeira; a Pipo faz o mesmo gesto nos 3 álibis e no pan olha os cacos; estouro só na assinatura. Quem "parece culpado" é decidido por objeto, não por aparência: B (homem, pele escura) e C (mulher, pele média), ambos calmos; o ep. 1 tinha posto a suspeita numa mulher branca nervosa; a culpada aqui é uma mulher branca calma.

## B) Rubrica de 8 itens - 1ª passada
1. Arregala no 1º segundo? **SIM**: quadro 0 com a vovó de joelhos, mãos no rosto, diante dos cacos, 3 suspeitos com etiquetas A/B/C e uma pipoca detetive com um pintinho gigante; 1ª fala "O vento não quebrou a bola de vidro da sua vó." (11 palavras, "sua" + "não", sem número). O tema é desafio que a pessoa já faz (o público resolveu o caso do reel nos comentários, 17,6 mil curtidas em 1 dia).
2. Esse é você? **SIM**: pra_quem_manda = o amigo que se acha detetive e já disse "foi o fulano" sem ver a pista; título "Já sabe quem foi? Três álibis, uma mentira." fala com ele.
3. Tem virada? **SIM**: pico até 10 s (cacos às nove + a vovó cobre o peru, ~11 s; quadro 0 já estranho); a finta é dupla: o vento cai na 1ª fala, e os 2 objetos que parecem culpa (pano, presente) não são a pista. A Pipo tem a história do arco (fecho 3/3: foge do pintinho e é coberta pela asa). No spot-the-clue o estouro não vai na pista (cartão): vai na assinatura, como o aval pede.
4. Ninguém desliza? **SIM**: cada fala liga por "mas/então/só que" (inteira às oito -> mas às nove cacos -> então cobre o peru -> só que todos têm álibi -> A, B, C -> então a sala às 21h05 -> uma não fecha -> então quem?). O último quinto (asa + cartões + pergunta) é o fecho do arco e o desafio: faria falta.
5. Paga e fecha em loop, com assinatura? **SIM**: a parte 1 promete o desafio e entrega todas as provas na tela; a resposta vem na parte 2 (tarja "RESPOSTA AMANHÃ", F7). Loop "Só uma coisa é certa:" -> "O vento não quebrou a bola de vidro da sua vó."; último quadro = quadro 0; assinatura pula + pisca + estouro no último segundo.
6. Fato com fonte? **SIM**: a pista depende só de "cupom de compra tem hora impressa" (fatos.md F1, SEFAZ-RR + TecnoSpeed). O resto é ficção declarada.
7. O título cumpre? **SIM**: 43 caracteres, escrito antes da fala; o vídeo entrega três álibis e uma mentira achável.
8. Regra dura limpa? **SIM**: sem verbo de pedido na fala e na tela ("Quem está mentindo?" é pergunta); a Pipo não fala; sem crime violento, sem criança no caso, pista física (não aparência), uma solução só, sem condução; sem tema proibido; pintinho sem sofrimento (a asa é carinho, a Pipo não se machuca). "Se inscreve" só na descrição e no fixado.

## Revisão
Nenhum NÃO. Sem revisão.

**Resultado: APROVADO.** `python3 kit/gancho.py fila/2026-12-21_H` = 0 (único aviso: sem cenas.json, do produtor); `python3 -I kit/decupagem.py` = 0 (0 falhas, 0 avisos); `python3 kit/story_loop.py` = 0.

Riscos para o produtor: (1) o cupom tem de ser LEGÍVEL pausando (fonte limpa, "20:14" com ~28-32 px em 1080x1920) e NÃO pode ganhar destaque; (2) o pan das 21h05 tem de passar pelos 3 objetos com o mesmo tempo e o mesmo zoom; (3) o pano e o presente têm de estar no plano das 20h e o saco de gelo NÃO; (4) a música não pode subir no pan.
