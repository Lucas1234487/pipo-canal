# Espinha E60 (H): lacunas encadeadas

45 a 65 s. Evidência mais fraca do debate: os tempos são parâmetros testáveis.

1. **Cold open, 0-2 s:** no meio da ação, o resultado chocante antes da explicação; abre a lacuna L1 (G1-G4).
2. **Por causa disso, 2-15 s:** o mundo e a regra em ação, nunca só texto; cada beat nasce do anterior (D1).
3. **Escalada, 15-45 s:** a nova lacuna (L2, L3...) abre ANTES de a anterior fechar; uma mudança a cada ~10-15 s; paralelo que o público americano reconhece (mom, boss, deadline, HOA, DMV).
4. **Virada, perto de 45 s:** a maior, com alguém próximo; a Pipo estoura.
5. **Final + Pipo, 45 s ao fim:** paga L1 e as abertas (moral em 1 frase, opcional); nos últimos ~1,5 s, a Pipo no mundo do episódio faz o pedido: GESTO dela + pergunta do narrador ou da tela, nunca fala dela (F1-F5).

**Loop (L1, L2):** o H também fecha em loop: o final abre L' e emenda na fala do cold open; o último quadro volta ao quadro 0.

Teste: leia só a 1ª frase de cada trecho. Se não se ligam por "but" ou "because of that" ("mas"/"por causa disso"), a espinha quebrou.

## Story Loop (11/12, aprovado pelo Lucas; base: docs/biblia/07_ciencia_retencao.md)
Cada lacuna (L1, L2...) é um loop de 4 batidas. Grave no roteiro.json `"story_loop": [{"em_jogo", "grande_pergunta", "finta", "novo_gancho", "ate_s"}, ...]`, **pelo menos 2 loops em cascata** no H (o 1º fecha perto de 20-25 s e o novo gancho já abre o 2º).
1. **Em jogo:** personagem pra torcer + algo em risco + urgência (pessoal para o americano comum, não precisa ser vida ou morte).
2. **Grande pergunta:** contexto suficiente para a pergunta nascer sozinha na cabeça de quem assiste. Precisa ter **dois lados plausíveis (perto de 50/50)**: se o público já sabe a resposta, não prende.
3. **Finta:** o público espera A, a história vai para B. Não exige esconder o resultado (spoiler não estraga, Leavitt 2011): a finta pode estar no COMO.
4. **Novo gancho:** o próximo loop abre no instante em que o anterior fecha. O último novo gancho é o L' que emenda no cold open.
**Chamada de volta:** um objeto ou frase plantado nos primeiros 5 s ("hold that card") volta no pagamento; é o `detalhe_rever` do contrato.

## Lote 2 dos reels (11/12): picos, frase a frase e motores de gancho
- **Pico até 10 s** (Kallaway, fonte primária: vídeo dele de 11/12): o vídeo abre a 70 de 100 (no meio da ação) e sobe a 90 entre 5 e 10 s com UM de: contraste, opinião contrária ou número chocante. Depois alterna alívio e novo pico (mini-picos empilhados); nada de "clímax só no fim".
- **Frase a frase** (@sudaisclaude, @seo.bros): cada fala responde a pergunta da anterior e abre uma nova. Uma fala que só fecha (sem abrir nada) é ponto de saída: reescreva ou corte.
- **Motores de gancho testáveis** (cada vídeo registra o usado em `"motor_gancho"` no roteiro.json, para o G6 comparar):
  resultado antes do processo · descarta A e B, deixa C no ar · mito e desmentido logo depois · "existe um jeito ainda melhor" · "nada disso funciona sem uma coisa" (revelada no fim) (@carlosphyll) ·
  nova revelação + contraste com a crença + urgência com número + prova da fonte (Illusion of Novelty, @quinn.tests.ai, a partir do Kallaway) ·
  enigma "de quantos você precisa?" com o palpite óbvio errado (@mathomaly, cartão logic-puzzle).
- **Ordem de escrita** (@giogarcia, 2,8 mil curtidas, "meus roteiros mais virais foram escritos de trás pra frente"): título -> pagamento e loop final -> virada/finta -> gancho POR ÚLTIMO. O gancho fica fácil quando se sabe o que ele promete.
