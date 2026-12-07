# QA-Claude C 08/12 (rena, aquarela) - upload.mp4 EN e upload_pt.mp4 PT (720x1280, 20,17 s)
VEREDITO: CORRIGE (1 rodada, nada estrutural; sem REGRA DURA)
1. Gancho/A2: kit/gancho.py = FALHA unica "quadro 0 com cenario chapado". Visualmente e falso positivo (curral nevado, Nils com rosto surpreso, lanterna, voz em 0,24 s, 1a fala 5 palavras, "WINTER EYES RIGHT NOW"). Correcao: gravar "cenario" real no c0 de cenas.json e rodar gancho.py ate zerar FALHA.
2. Decupagem T4 (8,68-9,87 s): rena na decupagem x=0,80, no quadro esta ~x=0,55 (centro); Pipo x=0,10, no quadro ~0,25. Campo "posicao" divergente. Ajustar decupagem ou o plano.
3. T1 (1,5 s) e T9 (19,5 s): legenda "ONE COLOR"/"TURNS OUT" cobre pescoco/focinho da rena e a mao do Nils; olhos azuis seguem visiveis (alerta do qa_report). Subir a faixa ou deslocar a rena no 1o e no ultimo plano.
4. Escala/camada ok: Nils 1,0 igual em T1/T2/T3/T7/T9, rena 0,7 menor que o adulto, Pipo pequena e sempre em cima do chao com sombra; nada flutua; rena (cam. 4) na frente do Nils (cam. 3) em T7 correto.
5. Fatos: 3 fontes em fatos.md (NatGeo, Live Science, Stokkan 2013), mecanismo (pupila aberta, pressao, tapetum) bate; "mirror" e simplificacao honesta; "1000x" corretamente fora. Sem fato falso.
6. Continuidade: olho azul no quadro 0 e no fim (rever ok), dourado so em T2, Nils verde so no verao (previsto), Pipo espiga ate o estouro em "deep" (9,12 s) e pipoca depois. Sem numeros/nomes conflitantes.
7. PT: roteiro_pt coerente com o EN, mesmo ritmo e mesmos cortes (quadro 9,3 s "fica azul-escuro" sobre a rena azul); pergunta final PT na tela; titulo/descricao/comentario PT corretos; sem verbo de pedido (so pergunta de rever, permitido); Pipo nao fala, nao esta sobre corpo de ninguem.
8. Regras duras: sem verbo de pedido (EN e PT), sem direito autoral (nada de Rudolph/Papai Noel nominal), sem fotos (img/proveniencia n/a), sem tema sensivel; made for kids: meta.json nao traz o campo, definir "nao feito para criancas" no envio.
9. Tecnica: legenda legivel e dentro da tela, ritmo sem parada > 3 s (T5/T6 olho gigante e o mais estatico, mas tem setas/pressao animadas), estouro da Pipo ok, fim em pergunta + volta ao quadro 0. Gemini 6,4 so por idioma; visual 8,5.
10. Conteudo: gancho prende (contradicao + olho azul visivel), virada dourado->azul clara, "rever" com detalhe real; mandaria ao amigo de bichos. Sentimento baixo (C), aceitavel.
11. Angulo: rena/olho que muda de cor nao aparece no historico recente; esqueleto (curral + corte do olho) novo frente ao C de 06/12.
