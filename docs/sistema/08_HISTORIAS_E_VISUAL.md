# 08. Histórias inspiradas e qualidade visual (pedido do Lucas, 30/11/2026 02h25)

Vale para roteiristas, produtores, QA-Gemini e QA-Claude. Onde divergir de specs mais antigas, vale este.

## 1. Pilar H agora é "História inspirada" (substitui "história com regra inventada")
- M (assunto do momento) e C (curiosidade) continuam iguais.
- H = recontar no mundo da Pipo uma história JÁ CONSOLIDADA que funciona, com UMA regra escondida: a regra existe e move a história, mas o narrador nunca a anuncia ("nesse mundo, quem..."); o público descobre sozinho.
- Fontes (variar, nunca a mesma 2 dias seguidos): mitologia grega e outras; creepypasta e analog horror; lendas urbanas; teorias da conspiração (como ficção, nunca afirmadas como fato); filmes e livros (estrutura e arquétipo, não a obra); super-heróis e monstros na cidade; histórias épicas; histórias de vida e superação; fatos reais marcantes; shorts que já viralizaram (a estrutura). Folclore só de vez em quando.
- Estrutura obrigatória do H (Lucas, 30/11 02h29): (1) prende no PRIMEIRO segundo com a situação já em conflito ("Todo ano, essa cidade jogava uma criança pra fora dos muros"); (2) constrói a narrativa rápido; (3) PLOT TWIST no meio ou perto do fim, uma virada de chave que muda o sentido do que vimos (o cachorro que todos chamavam de inútil estava salvando a criança; a criança que ia ser sacrificada engana a fera e vence); (4) final que inspira, arrepia ou faz rir, e dá vontade de mandar para alguém. Relacionável: o público tem que se ver ali.
- Releitura (paráfrase de verdade) de histórias que já viralizaram em shorts e de lendas antigas é bem-vinda: mesma emoção e mesma virada, contadas com outro mundo, outros personagens e outras palavras. Lendas antigas em domínio público (ex.: o cão Gelert, do País de Gales) podem ser recontadas abertamente.
- Exemplos de molde: "um herói aparece na cidade, mas só salva quem não pediu ajuda"; "o monstro do prédio só sobe as escadas quando alguém mente no grupo"; "Prometeu, só que o fogo é o Wi-Fi do condomínio".
- Direito autoral (Lucas, 02/12; detalhes em 09_BANCO_DE_PAUTAS.md §5): citar pelo NOME marca, filme, livro, personagem ou conceito conhecido PODE. Nunca copiar texto, trecho, música ou logo, nem desenhar o personagem igual ao original. Mitologia, lendas e obras em domínio público podem ser recontadas.
- Escolha do tema: pelo banco (09_BANCO_DE_PAUTAS.md), com o filtro de atenção. Lenda que ninguém conhece reprova, mesmo sendo de domínio público.
- Teoria da conspiração e "fato real": a fala marca o que é lenda ("dizem que", "a lenda conta"); fato real com 2 fontes em fatos.md.
- Terror: arrepio e tensão, nunca gore, violência explícita, suicídio ou criança em perigo realista.
- Pesquisa da pauta: G1 pelo Gemini com busca + docs/pesquisa/referencias_shorts.md. Escolher a história pelo que já provou que prende (views/curtidas da referência).

## 2. Regras visuais (parametrizadas: o QA reprova se faltar)
1. Ninguém flutua: personagem e objeto ficam APOIADOS em chão, mesa, cadeira ou parede, com sombra de contato embaixo. Exceção só se a história pede (voo, queda, fantasma), escrita no cenas.json ("flutua": "motivo").
2. Fundo conversa com a fala: cada cena do cenas.json declara "lugar" e "liga_com" (a frase ou o elemento da fala que esse fundo mostra). Se a fala diz "sorvete na praia" o fundo é a praia com o sorvete; se diz "açaí", aparece o açaí num lugar que faça sentido (lanchonete, tigela na mesa), nunca fundo liso colorido com personagem solto.
3. Personagem só entra se está na história naquele momento (nada de vovó Turbo aparecendo sem papel na fala).
4. Objeto é desenhado, nunca um retângulo com a palavra escrita ("PANETONE" num bloco é proibido): caixa de panetone tem forma, cor, laço e desenho; se faltar o objeto na biblioteca, cria-se no kit2d (forma + 2 tons + brilho), registrado em kit2d/CENAS.md.
5. Profundidade "2D com cara de 3D" sem render 3D: chão com perspectiva, 3 camadas (fundo, personagem, objeto de primeiro plano que pode tapar parte do personagem, como a mesa na frente da vovó), sombreamento em 2 tons + luz de borda, sombra de contato, leve desfoque no fundo.
6. Câmera na altura dos olhos do personagem; enquadramento de plano médio ou close; cenário do adulto (cozinha, escritório, rua, prédio).
7. Final: a tela final tem que fazer sentido com a última fala (o dilema aparece com os dois lados DESENHADOS no lugar certo).

## 3. Referências (sempre consultar antes de roteirizar H e antes do QA visual)
docs/pesquisa/referencias_shorts.md: links de shorts de sucesso por tipo, com o que observar. O Gemini assiste por link (kit/gemini.py video com a URL do YouTube) e grava a ficha; se falhar, Chrome sem som.

## 4. Publicar mesmo abaixo do QA (Lucas, 30/11)
- Nota baixa do Gemini ou REPROVA de gosto do QA-Claude NÃO travam: publica marcado "abaixo_do_qa" no meta.json, para comparar depois com os números.
- CORRIGE do QA-Claude TEM que ser corrigido antes de postar (1 rodada; reconferência registrada).
- Travam sempre (regras duras): tema proibido, fato falso, nome/personagem com direito autoral, defeito técnico (tamanho, resolução, áudio estourado, legenda faltando) e veto do Lucas. O QA-Claude escreve "REGRA DURA:" quando reprova por um desses.

## 5. Melhora contínua visível
Todo handover de produção traz a linha "MUDOU HOJE:" com 1 melhoria concreta aplicada (motor, roteiro, QA ou guarda) e a métrica que vai dizer se funcionou. Sem essa linha, o dia está incompleto.

## 6. Respostas do Lucas (30/11, 02h40), valem como decisão
1. H dura 45 a 75 s. 2. H pode virar série de até 3 partes quando a história pedir; cada parte termina num gancho e prende sozinha. 3. Terror = arrepio leve (tensão e susto, sem sangue nem violência). 4. A Pipo no H é testemunha que reage e estoura na virada; a história é dos personagens.
5. Visual: a Pipo evolui aos poucos (volume, sombra, luz), mas com um salto de melhora JÁ nesta semana. 6. Manter 3 vídeos/dia e medir; só reduzir com prova nos prints. 7. Testar voz emotiva do Gemini no H, alternando com a atual por 1 semana; os números decidem. 8. Trilha de cinema no H (tensão, virada, final), só música livre de direitos.
9. Se o limite semanal apertar: perguntar ao Lucas; sem resposta, segue produzindo. 10. Avisos no celular só quando for pertinente. 11. Chrome pessoal ligado das 7:40 às 16:00: comentários e tarefas de Chrome nessa janela (a vigia roda às 10:17). 12. Publicação: chave grátis da API do YouTube e da Meta (o Diretor guia o Lucas no Chrome quando ele puder) + Buffer/Chrome quando o Metricool acabar; o Starter pago só com prova de melhora.
13. O Diretor define a meta que diz "está dando certo", escreve em 06_CRESCIMENTO e mostra ao Lucas na semanal. 14. Mesmo vídeo nas 3 redes; adaptar por rede só com dados. 15. Mudança grande de identidade: avisa com números e espera 24 h; sem resposta, segue. 16. ep019 (H parte 3 da série dos olhos) sai, marcado abaixo_do_qa (CORRIGE pendente é corrigido antes).
17. O Diretor é DONO do negócio e QUER crescer e monetizar: ele propõe as melhorias de fluxo, de crescimento e de venda (patrocínio, publicidade, produtos), sem esperar o Lucas pedir, e aplica o que estiver no poder dele. Todo handover traz "PROPOSTA DO DIRETOR:".
18. Teoria da conspiração: começa como se fosse normal e só no fim revela que é uma teoria, com um fecho criativo de "manda pra quem acredita" (variar sempre, nunca a mesma frase; autenticidade e criatividade; repetir fórmula só se os números validarem). Nunca saúde, vacina ou política.
19. Superação e fato real: qualquer história real com 2 fontes (contada em desenho, sem a cara real, sem expor pessoa comum de forma que a prejudique). 20. Carteira diária: 1 ousado e 2 seguros. 21. H pode ter humor seco no meio; virada e final sérios ou emocionantes.
22. Legenda palavra por palavra (karaokê) em A/B com a atual por 1 semana. 23. O Diretor testa horários e decide pelos dados. 24. M e C seguem 20 a 45 s; o Diretor ajusta pelos dados. 25. Faixa de áudio em inglês JÁ (localizada, não traduzida; YouTube multilíngue quando liberado; senão título/descrição EN e o áudio guardado).
26. Prioridade de monetização: YouTube (1000 inscritos + 10 mi views de Shorts em 90 dias); IG e FB recebem o mesmo vídeo. 27. TikTok e Kwai: ainda não.
28. Publicidade: o Diretor monta mídia kit e lista de marcas e contata as marcas pelo Gmail do canal (luc2015oli, no Chrome pessoal). Envio de e-mail em nome do Lucas: o Diretor deixa os e-mails como RASCUNHO no Gmail e manda ao Lucas uma linha ("3 rascunhos para marcas prontos"); o Lucas autorizou o Diretor a enviar (30/11), mas a regra de segurança do Claude exige o OK dele em cada lote, na própria sessão: o Diretor lista os rascunhos (marca, assunto, 1 linha) numa mensagem e envia o lote assim que o Lucas responder "pode" naquela sessão; sem resposta, ficam como rascunho. Só com números que valham a conversa.
29. Verba: zero por enquanto. Muda quando entrar o primeiro dólar OU quando o Diretor provar com números que o limite do crescimento é investimento (aí propõe, com valor e retorno esperado).
30. QAs discordam: vale o mais rigoroso no que der para corrigir em 1 rodada; o resto vira dado na escada. 31. Reserva: 3 vídeos prontos, um por pilar. 32. Painel: base em JSON (dados/painel.json, gerado por script) + página simples com views, retenção, escada e custo, atualizada todo dia sem gastar modelo. 33. Créditos de uso do Claude: NUNCA comprar.
34. Comentários: a Pipo curte todos os de pessoa real e responde os que dão conversa, seca e divertida, puxando conversa (pergunta de volta). 35. Vídeo fraco fica no ar (não apagar). 36. Comunidade: enquete na aba Comunidade do YouTube e caixinha nos stories 2x por semana para o público escolher a próxima história (vira pauta).
37. (30/11 10h18) Nada vira padrão fixo: o que o Lucas elogia é inspiração e ponto de partida para melhorar. Proporção e realismo de mundo exigem correção (faixa de pedestre, carro na rua, escala). Semear o plot e a emoção principal nos primeiros segundos, porque menos da metade chega ao fim. Tema "olho do lado" encerrado.
38. (05/12) Catálogo de 19 estilos visuais em docs/sistema/10_ESTILOS_VISUAIS.md: cada vídeo escolhe o que mais combina ("estilo" no meta.json, o guardrails exige); 1 estilo novo implementado por dia no motor.
