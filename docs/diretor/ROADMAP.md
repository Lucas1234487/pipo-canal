# Roadmap do PipoPop

Ideias aprovadas para depois. Nada daqui começa sem o Lucas pedir.

## 1. Modelo que sugere a receita do vídeo (Lucas, 24/12/2026 22h34; "deixa isso no road map", 22h43)
**Pedido:** treinar uma máquina que, dado um tema, use embeddings para prever duração, horário, estilo do vídeo etc., com base em vídeos que viralizaram (com ou sem IA), livros, textos e filmes.

**Desenho proposto**
- Alvo: quanto o vídeo rende acima da mediana do próprio canal, e não "viral sim ou não". Sem isso, o modelo só aprende o tamanho do canal.
- Entrada: embedding do tema, gancho e título + duração, horário, estilo, tipo de abertura. Saída: nota por combinação e as 3 melhores receitas, com grau de confiança.
- Modelo: embeddings multilíngues prontos + árvore com boosting. Roda sem placa de vídeo.
- Base: YTShorts-92K (arXiv 2611.13002: 92.654 Shorts, 345 criadores, 12 categorias). Alternativa: WebShorts (arXiv 2605.18653: 14 mil Shorts, views diárias por 7 dias). A conferir: licença, onde baixar e quanto há em português.
- Nossos dados (`dados/`, cerca de 95 vídeos): ajuste fino e validação, pouco para treinar.
- Livros e filmes: fonte de tema e de estrutura de história, não de previsão de views.

**Cuidados**
- Incluir fracassos na base, não só virais.
- Separar treino e teste por canal e por data; correlação não é causa.
- Popularidade é instável e o engajamento é mais previsível (Wu, Rizoiu e Xie, arXiv 1709.02541).
- Regras da API do YouTube limitam guardar estatísticas e criar métricas próprias: ler antes de coletar por ela.

**Feito em 25/12/2026 (ele pediu às 14h04):** resultado em `modelo_receita/LEIA.md`. Modelo genérico quase não ganha em canal novo; com histórico do canal, cerca de +10%. Retomar com 150 a 200 vídeos nossos medidos.

**Segunda rodada, 25/12/2026:** mirar em quem fica nos 5 primeiros segundos, não em views. Ver `modelo_receita/QUEM_FICA.md`. Falta juntar a leitura do PC, fechar os padrões, criar o fluxo e testar.

**Primeiro passo (concluído):** baixar a base, treinar o modelo simples e comparar com o chute pela média em canais nunca vistos. Se não ganhar, parar. Se ganhar, dar nota aos ganchos antes de produzir.
