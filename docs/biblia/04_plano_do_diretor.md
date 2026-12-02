# 04. O que o Diretor tira da pesquisa (02/12/2026)

## 1. Nossos números contra a régua
Fonte nossa: Studio 28 dias (dados/yt_studio_28d_2026-12-02.csv, diagnóstico do ciclo 03) e Instagram (EXPERIMENTOS.md). Régua: capítulo 01.

| Métrica | PipoPop hoje | Régua | Distância |
|---|---|---|---|
| Ficou para ver (VVSA) | mediana 52,6%, máximo 67,4% | acima de 70%; abaixo de 60% quase nada performa | todos os vídeos abaixo da régua |
| % visto C e M | mediana 57% (o de 22 s teve 76,8%) | 80 a 90% ou mais em vídeo curto | grande |
| % visto H (60 s) | 37 a 47% | 60 a 75% em 60 s | grande |
| Compartilhamentos | 7 em 28 dias (1 a cada ~4 mil views) | envio por alcance é o sinal nº 1 de alcance novo no Reels | quase zero |
| Views por vídeo | todos param em ~1,1 mil no 1º dia | quem passa do teste semente ganha ondas | nenhum passou |

Leitura: o canal não perde por horário nem por hashtag. Perde nos dois pontos que decidem o teste semente: o primeiro segundo (VVSA) e o fim (retenção e loop). Os testes em andamento atacam exatamente isso (E3 abertura, E4 curto em loop). O terceiro ponto, compartilhamento, ainda não tem teste e é onde o formato e o tema mais pesam.

## 2. O que adaptar do que já funciona (por pilar)
Detalhes, ganchos e roteiros de cena no capítulo 03, parte 4a.
- C (conhecimento): "e se com regra" (o oxigênio some 5 s; as moléculas ficam 1% maiores) e "fato estranho em loop". Casa com o E4: 18 a 26 s, uma escalada por marco de tempo, último quadro igual ao primeiro. Sempre com a ciência conferida e a fonte na ficha.
- H (história): terror leve com regras ("se o elevador parar no 13, não aperte nada"), mitologia antiga contada como fofoca (Cronos e a pedra) e paráfrase de obra em domínio público (Frankenstein, Poe, Machado). Nada de religião viva, tragédia real ou resumo de obra protegida.
- M (momento): o "3h da manhã" e outros momentos que a pessoa manda para alguém dizendo "sou eu". Esse é o pilar que mais pode gerar envio.
- Em todos: segunda pessoa ("você"), número ou regra no primeiro segundo, escalada a cada 3 a 5 s, fecho escrito antes do gancho.

## 3. Onde ser único (as apostas do Diretor)
Das 8 ideias do capítulo 03 (parte 4b), estas 4 combinam com o que só o PipoPop tem (desenho por código, Pipo muda, 3 vídeos por dia):
1. "O Prédio": um universo fixo de terror leve, cada andar com uma regra estranha, a história anda entre vídeos e os comentários escolhem a próxima regra. Junta série (personagem e lugar que o público conhece) com conversa nos comentários. Precisa de ficha de série no git (docs/diretor/series/).
2. Loop com resposta escondida: a pergunta do começo só faz sentido completo quando o vídeo recomeça. É o E4 com roteiro, não só com corte.
3. O erro de propósito como assinatura: um detalhe trocado entre o primeiro e o último quadro que o público caça. Já temos o experimento "errinho proposital" aberto em 24/11 (checar em 08/12); se der comentário, vira marca.
4. Pipo muda como contraponto: a voz explica, a Pipo reage e às vezes contradiz. Duas camadas no mesmo vídeo, coisa que canal de narrador genérico não tem.

## 4. Defesa contra "conteúdo inautêntico"
É o maior risco de longo prazo: 3 vídeos por dia com o mesmo esqueleto podem tirar o canal da monetização inteira. Regra proposta para a produção:
- Cada ficha de vídeo declara em 1 frase o ângulo único do episódio ("o que este vídeo tem que nenhum outro nosso teve").
- O QA recusa ângulo repetido dos últimos 14 vídeos e o mesmo esqueleto de cena em 2 vídeos seguidos do mesmo pilar.
- Séries são bem-vindas, mas cada episódio tem história própria.

## 5. Ordem dos testes (respeitando os que estão rodando)
Já está no forno, não duplicar: E1 e E2 (julgam 06/12), E3 (09/12), E4 e E5 (11/12), E8 de pauta forte do banco no H e no C (03/12 a 12/12, docs/sistema/09_BANCO_DE_PAUTAS.md, que já cobre terror de regras, mitologia, "e se" e filme x verdade), E6 de série "O mundo dos 5 segundos" e E7 de remake em loop (a partir de 12/12).
O que esta pesquisa acrescenta, para depois desses julgamentos:
- Se a série do E6 trouxer inscritos, o próximo universo fixo é "O Prédio" (seção 3), com os comentários escolhendo a regra.
- Teste de envio: o M "sou eu" (momento que a pessoa manda para alguém), medido por envios no Instagram e compartilhamentos no YouTube. É o sinal que nenhum teste atual mede.
- Instagram: 2 ganchos do mesmo roteiro em Trial Reels, quando o Chrome pessoal estiver de pé (post público: entra no lote para o Lucas aprovar).
- H em dois tamanhos (isca de 20 s e versão completa), se o H seguir abaixo de 50% de % visto depois do E4.
- Cuidado com o E7: o YouTube desencoraja apagar e repostar o mesmo vídeo (01, achado 12) e não paga conteúdo repetitivo (achado 28). O remake precisa ser um vídeo novo de verdade (roteiro, corte e voz refeitos) e o original fica no ar.

## 6. Métricas que faltam na base
- engaged views (YouTube), porque o loop infla a view bruta e só a engajada vale para monetizar;
- envios por alcance (Instagram), o sinal mais forte de alcance novo.
Proposta para a próxima mudança do kit/dados.py, pela frente de dados dos ciclos.
