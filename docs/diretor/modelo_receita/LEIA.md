# Modelo que sugere a receita do vídeo: primeiro teste (25/12/2026)

> Leituras seguintes: `QUEM_FICA.md` e `PADRAO.md` (abertura), `CURVA_2026-12-26.md` (retenção), `ESTOURO.md` (o que faz canal pequeno estourar e ganhar inscrito), `PADROES.md` (caderno de padrões), `QUALIDADE.md` (nota de qualidade), `IDEIAS_DE_FORA.md` e `LIVROS_POLITICA_MARCAS.md` (métricas de fora, medidas aqui).

**Resposta curta:** a receita sozinha quase não prevê views em canal novo. Não usar para decidir pauta, gancho nem horário. Com histórico do próprio canal melhora, e é esse o caminho.

## Base e alvo
- YTShorts-92K (Kaggle, CC0): 92.103 Shorts usados, 313 canais, jan/2025 a abr/2026. Europa e América do Norte; só 170 vídeos de canal do Brasil.
- Alvo: views contra a mediana dos 31 vídeos vizinhos do mesmo canal. Não mede tamanho de canal.
- Teste: treina até 31/12/2025 e prevê 2026. "Canal novo" = o canal nunca apareceu no treino.
- Entrada: duração, hora local aproximada (um fuso por país), dia, intervalo, contagens e sentido do título (embedding multilíngue), fala, movimento, imagem e capa. Gênero, raça e idade estimados na capa ficaram de fora.

## Resultado (escolher 1 de 3 ideias pelo modelo, contra sortear; intervalo de 95% por canal)
| Situação | Todos (251 canais) | Ciência e animação (36 canais) |
|---|---|---|
| Canal novo, valor | +5,0% (3,0 a 7,1) | +0,4% (-4,1 a 5,3) |
| Canal novo, ordem | +3,7% (1,6 a 6,0) | +4,5% (0,4 a 8,3) |
| Só roteiro, sem imagem, ordem | +3,2% (1,0 a 5,4) | +1,0% (-3,8 a 5,3) |
| Treinado só no nicho | não se aplica | -3,8% (-9,7 a 3,2) |
| Canal conhecido | +10,4% (7,7 a 12,7) | +9,4% (3,0 a 16,6) |

Nos nossos vídeos (medidos com 40 h ou mais) a previsão não acompanhou as views: Instagram 32 vídeos, correlação 0,12 (p 0,50); YouTube 11 vídeos, -0,31 (p 0,36). Amostra pequena, não prova nada para nenhum lado.

## O que apareceu dentro dos canais (relação, não causa)
- Todos: quarto de vídeos com menos movimento do canal, -4% a -5%; com imagem mais escura, -5,5%; vários vídeos na mesma hora, -8,6%; título de até 3 palavras, -9%; pergunta no título, -4,7%.
- Ciência e animação: emoji no título, -13% (3 a 24); título acima de 12 palavras, -14% (6 a 23); com fala, +4% (1 a 9).
- Hora e dia: diferenças de até 4% no total. Duração não tem um ponto certo no nosso nicho.
- Foram dezenas de comparações: algumas aparecem por acaso. Usar só como desempate.

## Limites
- O alvo dos últimos vídeos do treino usa vizinhos já de 2026, o que pode inflar um pouco o "canal conhecido".
- Um único país por canal para o fuso. A base não tem retenção nem taxa de quem pula, que nos nossos dados de dezembro separou muito mais (mediana de 1.425 views no terço menos pulado, 314 no mais pulado).

## Decisão pela regra do roadmap
Ganho pequeno e incerto no nosso nicho: parar o modelo genérico. Próximo passo: gravar a receita de cada vídeo nosso (estilo, tipo de abertura, movimento, tema, duração) junto com pulo em 3 s, retenção e compartilhamento, e treinar com o canal quando houver uns 150 a 200 vídeos medidos (hoje são 49 medições com 40 h ou mais).
