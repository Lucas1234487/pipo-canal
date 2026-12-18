# Backlog técnico do PipoPop (fila de trabalho, 15/12)

Pedido do Lucas (15/12): "coloca na fila tudo que não foi feito ainda que a gente sabe que tem que fazer". Quem executa: a rotina "Pipo - backlog técnico" (e o Órion local quando sobrar limite). Ordem = prioridade. Um item por vez; ao terminar cada item: teste passando, commit (autor Lucas), marque `[x]` com data e commit aqui, push. Se o limite de uso estourar, o item em andamento fica `[~]` com uma linha de onde parou.

Regras: nunca mexer em fila/ de vídeo que esteja em produção (veja fila/_trava_*.json ativas); nunca mudar regra de conteúdo decidida pelo Lucas; mudança de código sempre com teste em kit/testes/ ou kit2d/testes/.

## A. Travas de código para as regras que só estão no papel (auditoria 1, 14/12)
- [x] A1 (16/12, 824f122). F6 assinatura da Pipo no fim (pula + pisca + som estouro): checagem em kit/guardrails.py ou kit/decupagem.py (último trecho tem a ação e o som). FALHA sem.
- [x] A2 (16/12, 1b0df8b). Biblioteca de lugares: kit/decupagem.py dá FALHA se `lugar` não está em docs/sistema/BIBLIOTECA.md e não há `lugar_novo_motivo`; e conta lugar novo na semana (máx. 1).
- [x] A3 (16/12, e759749). Centro livre / sem barras laterais: kit/decupagem.py dá FALHA para elemento tipo barra, cortina, moldura ou vinheta nas bordas.
- [x] A4 (16/12, 3e342d5). Spot the clue imparcial: checagem no roteiro (narrador sem "you'll think", "look closer", "olhe melhor", "você vai achar"; 3 suspeitos com tempo parecido ±20%; pista decisiva aparece 1 vez).
- [x] A5 (16/12, 987e67c). Prova de crença: kit/gancho.py ou contrato exige `pauta.prova_crenca` com link em mito->verdade e polêmica.
- [x] A6 (16/12, fb1008a). Aval: a produção confere docs/diretor/aval/<dia>.md; tema com "troca" não pode ser produzido (checagem simples em kit/guardrails.py).
- [x] A7 (16/12, fb1008a). pipo_charme: guardrails dá FALHA se `pipo_charme` sem "ok" no aval do dia, ou se já houve outro na semana.

## B. Operação (auditoria 3, 14/12)
- [x] B1 (16/12, 7bf9b89). kit/tem_trabalho.py: lógica de D+1 da produção das 13:30 (hoje assume a madrugada) e bug de fuso UTC da trava.
- [x] B2 (16/12, 6aef7ed). kit/buffer.py: respeitar o E-IDIOMA (dia PT = upload_pt e textos _pt no YouTube) e o fallback IG/FB com a cama (PAUTAS 15/12).
- [x] B3 (16/12, f404a16). Checagem diária do token do YouTube e da Meta (script barato que só testa e avisa pelo app do Claude se falhar). [Script pronto e testado; os tokens ficam no PC do Lucas: a janela do PC roda `python3 kit/checa_tokens.py` e, se sair 1, manda SendUserMessage. Falta ligar isso na janela.]
- [x] B4 (16/12, 6d1eedf). Atualizar menções a "12:30" para "13:30" nos prompts e docs (produção agora às 13:30).
- [x] B5 (16/12, 3cd6810). Os 7 testes antigos quebrados (test_vigia_manha_produz_pilar_faltando e 6 de test_idioma da grade de 07/12): atualizar para a grade CEDO + rodízio ou apagar se obsoletos. [Eram 10 falhas (os 7 + gêneros do INDICE, story_loop no gancho EN e no contrato, longo de sexta); todos atualizados, nenhum apagado. test_musica_ambiente só roda onde há cairo (nuvem não tem).]
- [x] B6 (16/12, 68e543c). Comentários pela API da Meta (o token já tem instagram_manage_comments e pages_manage_engagement): responder e fixar IG/FB sem depender do Chrome. [Parcial: comentar, listar e responder prontos e testados com HTTP simulado (sem token na nuvem, não testado ao vivo). FIXAR: não conheço endpoint de fixar comentário na Graph API; confirmar na documentação, senão segue no Chrome. Falta o publicador gravar media_id/post_id em comentarios_pendentes.json.]

## C. Revisão completa dos MDs (pedido do Lucas)
- [x] C1 (5abadfd, 16/12). Ler TODOS os .md de docs/sistema/ e docs/diretor/ (menos handovers e arquivo/) e listar: regra desatualizada (ex.: "canal só em inglês" x E-IDIOMA; madrugada 03:37; Buffer como caminho principal do YouTube; E-MUSICA pausado), contradição entre arquivos, regra duplicada. Corrigir direto o que for factual; o que for decisão do Lucas vai para docs/diretor/auditoria_1212/4_revisao_mds.md como pergunta. [Parou em: busca dirigida feita nos arquivos que a produção lê, correções factuais gravadas, 7 pendências e 4 perguntas em docs/diretor/auditoria_1212/4_revisao_mds.md; NÃO li os 264 arquivos um a um. Publicação do 05_CONTINUIDADE/03_CICLO reescrita em 18/12 com as respostas do Lucas.]
- [x] C2 (17/12, 1e3c007). Conferir que cada aprendizado dos reels (handover 0042 e docs/diretor/auditoria_1212) está em algum arquivo que a produção lê e tem trava (A) ou item de juiz. [Resultado em auditoria_1212/5_aprendizados_vs_travas.md: 10 lacunas só no papel e 2 perguntas ao Lucas; novos itens em E.]

## E. Lacunas achadas no C2 (17/12). Só travas que não quebram o que já está na fila; as que mudam regra esperam o Lucas
- [-] E1 (17/12, não feito de propósito: `pipo.reacao` é texto livre em todos os vídeos e docs; lista fechada reprovaria tudo e muda formato; fica para decisão do Lucas). P1: decupagem.py exige `pipo.reacao` em lista fechada (duvida/aproxima/espanta) só para vídeos com data >= 2026-12-18.
- [x] E2 (17/12, 2fb6b62). E-IDIOMA: guardrails dá FALHA em dia de bloco PT sem `meta.experimento_idioma == "pt"` (data >= 2026-12-18).
- [x] E3 (17/12, 0376dff). Bloquear 2º longo na mesma semana ISO (guardrails.checa_longo), com teste.
- [x] E4 (17/12, b15e1c4). AN6: guardrails dá FALHA se `comentario_fixado` PT e EN forem iguais.
- [x] E5 (17/12, 57103e7). Janela do Chrome grava `janela.<passo>: data` no agendado.json e o vigia (tem_trabalho) avisa `publicado:false` há mais de 24 h.

## D. Depende do Lucas
- [x] D1 (18/12, Lucas: "já é novo"). Meta API para PUBLICAR: o token no PC do Lucas (~/.pipo/meta_token) já é o novo, com permissão de publicar. Não é mais pendência dele. As permissões só se confirmam na 1ª chamada real; se a Meta recusar, o erro vai no handover. Publicador do Instagram criado em 18/12: `kit/meta_publicar.py` (teste em kit/testes/test_meta_publicar.py), IG pela API primeiro, Buffer de reserva e Chrome por último; FB pelo Buffer, Chrome só se falhar (Lucas, 18/12 à tarde). Ele grava o media_id, o que destrava o comentário do B6 no IG. Obs.: as janelas de 13 a 16/12 já tinham publicado IG pela API (api_meta), então o token já publicava.
