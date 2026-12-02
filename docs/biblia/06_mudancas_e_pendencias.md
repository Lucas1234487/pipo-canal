# 06. Mudanças e pendências (02/12/2026)

## Já mudou no repo (branch claude/project-thread-0yr4t5)
1. kit/gemini.py: com busca, tenta primeiro a família 2.x (a única com busca no grátis) e sai com código 3 "BUSCA SEM COTA" se todas derem 429, em vez de quebrar em silêncio. Testes em kit/testes/test_gemini.py. Docs: 05_GEMINI.md, specs G1 e G2 com o caminho de fallback (WebSearch/WebFetch do Claude).
2. Regra do ângulo único: G2 pede o campo "angulo" no roteiro.json e o QA-Claude ganhou o item 11. É a defesa contra "conteúdo inautêntico" (molde repetido), que pode tirar o canal todo da monetização. Não mexe em nenhum teste em andamento.
3. Esta pasta docs/biblia/ com índice, leis e fontes.

## Espera os testes em andamento (não aplicar antes)
| Proposta | Depois de | Motivo |
|---|---|---|
| Universo fixo "O Prédio" com regra escolhida nos comentários | julgamento da série do E6 | só faz sentido se série trouxer inscritos |
| Teste de envio com o M "sou eu" | E4 (11/12) | o M está no E4 |
| H em dois tamanhos (isca de 20 s e versão completa) | E4 (11/12), H é o controle | |
| Trial Reels para testar 2 ganchos no Instagram | E1, E2 e E5 | mexe no Instagram, que esses testes medem; e precisa do Chrome pessoal |
| Gravar engaged views e envios por alcance em kit/dados.py | próxima mudança da frente de dados | evita mexer no script de julgamento no meio dos testes |
| Rever o peso de horário e hashtag no processo | E1 (06/12) | as fontes oficiais dizem que horário não tem relação direta com alcance; o E1 vai mostrar se no nosso caso tem |

## Alertas para as outras frentes
- E7 (remake em loop): não apagar o original e não subir o mesmo vídeo de novo. O remake precisa ser vídeo novo de verdade, senão cai em "repostar para ganhar tração" e em conteúdo repetitivo (01, achados 12 e 28).
- EXPERIMENTOS.md tem dois experimentos chamados E6 (pauta forte e série). Renomear um deles evita erro no kit/julgar.py.
- Paráfrase de filme e livro: preferir obra em domínio público ou "inspirado em" com estrutura própria; resumo detalhado de obra protegida já gerou processo contra canais de recap (03, formato 8).

## Pendente do Lucas (também em docs/diretor/PENDENTE_LUCAS.md)
- Aceitar os termos novos do YouTube Partner Program no Studio até 31/01/2027 (mudanças a partir de 01/02/2027).
- Opcional, custa dinheiro: ligar o faturamento no projeto da chave do Gemini, com teto de gasto. Libera busca nos 3.x (5.000 por mês sem custo, segundo o fórum do Google; conferir na página oficial) e os modelos Pro. Sem isso, o canal segue no fluxo grátis.
- Trial Reels e "responder comentário com um Short" são posts públicos: entram no lote diário para o sim dele.
