# Relações não óbvias: regras fixadas antes de rodar (02/01/2027)

Pedido do Lucas: procurar relações além de ideia, tema e horário, nas bases grandes já estudadas. Programa: `codigo/pc/relacoes_ocultas.py`.

## O que já tinha sido testado (não se repete)
- Texto, palavras, tom, assunto, tipo de frase, emoji, hashtags, som, hora, dia, intervalo, duração contra o costume.
- Memória do canal: nível, variação, autocorrelação, desigualdade, seguidores, envio e salvo dos últimos vídeos, embalo, continuação, repetir o que deu certo.
- Pares, combinações e milhões de fórmulas sobre 398 características. Teto de 65,5% para estouro.
- Nos nossos e nas aberturas: ver `ESTOURO.md`, `PADROES.md`, `TRES_MODELOS.md`, `QUEM_FICA.md`, `IDEIAS_DE_FORA.md`, `LIVROS_POLITICA_MARCAS.md`.

## O que é novo aqui
24 relações sobre a **ordem** dos vídeos e o **jeito** do canal ao longo do tempo, tiradas de teoria dos jogos, psicologia, ecologia, pontos de virada, rajadas, resposta a choques e epidemiologia. A lista está no programa (`REL`). Junto vão 3 placebos (número par, lua cheia, cara ou coroa) que não podem dar nada.

## Regras
- **Base:** TikTok Creator and Video Engagement 1M (CC BY-NC 4.0, só estudo; nada da base vai para o repositório). É a única grande com todos os vídeos de cada canal em ordem. A do Kuaishou só entra com vídeos de 1.000 views ou mais, então somem justamente os fracos da sequência. A do Snapchat não tem canal.
- **Resposta:** o vídeo passar de 3 vezes a mediana dos 20 anteriores.
- **Medida:** "vezes" = o que aconteceu contra o esperado, com a relação, dividido pelo mesmo sem ela. O esperado vem de um modelo com tudo o que as MLs do estouro já mediam antes de postar. Erro por canal.
- **Achar:** partes 0 e 1 dos canais. Passa quem tem q < 0,05 (Benjamini-Hochberg) e efeito de pelo menos 10%.
- **Conferir:** partes 2 e 3. Resiste quem repete a direção, com efeito de 10% ou mais e p < 0,05 dividido pelo número de finalistas.
- **Controle do futuro:** nas relações com o vídeo anterior, a mesma conta é feita com o vídeo seguinte, que ainda não existia. Se ele "prevê" quase o mesmo (70% do efeito), é fase do canal e a relação cai.
- **Parte 4:** trancada, não é lida.
- **Ressalva:** as partes 2 e 3 já foram usadas em estudos anteriores, mas nunca para estas relações.

## Teste do programa antes da base real
Em dados inventados (2.500 canais): com um efeito plantado em "perdeu e mudou a duração", ele achou 1,87 e conferiu 1,90; as outras relações de duração também acenderam, porque andam juntas com o efeito plantado. Sem efeito plantado, nada passou.

## Resultado na base real (02/01/2027, rodado no PC do Lucas)
**Nenhuma das 24 relações passou na busca.** 485.666 vídeos (38.065 passaram de 3x): 236.245 para achar e 249.421 para conferir. Parte 4 não lida.

- Contra o que as MLs do estouro já previam, nenhuma teve ao mesmo tempo q < 0,05 e efeito de 10% ou mais nas partes de busca.
- Os três placebos ficaram em 1,00 a 1,01 na busca e 0,97 a 1,02 na conferência.
- Texto bem maior ou bem menor que o anterior mexe contra o histórico simples (1,26 e 0,78 na conferência), mas quase some contra as MLs (1,07 e 0,99): elas já sabiam disso.
- Perdeu e trocou o tipo de som deu 0,85 na busca e 1,32 na conferência: direções opostas, não vale.
- Poucos casos em "mesmo som do anterior" (intervalo de 0,20 a 1,11) e "perdeu e trocou o tipo de som": nesses dois a conta não descarta um efeito grande. Na maioria das outras, o intervalo da conferência fica abaixo de uns 15% para cada lado.

**Uso:** nada muda na produção e nada vira teste a partir daqui. O arquivo completo ficou no PC, em `pipo_ml\relacoes_ocultas.md` e `.json`.
