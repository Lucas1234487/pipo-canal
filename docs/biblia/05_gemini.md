# 05. Gemini: por que a busca falha e como usar a chave

Escrito em 02/12/2026. Complementa docs/sistema/05_GEMINI.md (acesso e tarefas), que continua valendo.

## O sintoma
- Desde 26/11 o `kit/gemini.py texto --busca` dá 429 em todos os modelos Flash 3.x (docs/arquivo/diretor/ciclos/2026-11-26/g1_err.txt).
- Handovers 0014, 0015 e 0017: sem busca, o gemini-2.5-flash funciona (plateia, pronúncia, comparação, rascunhos). Com busca, 429 o dia todo.
- Os Pro (4 Argon, Carbon, Neon, 3.1 Pro) estão em 429 desde 24/11 porque a chave está no nível grátis.

## A causa (o que as fontes dizem)
1. No nível grátis da API, a busca do Google (grounding) NÃO existe para os modelos Gemini 3 e mais novos. Resposta de quem atende o fórum do Google: o grounding "is not available on the Free Tier of the Gemini API for Gemini 3 and newer models" e "please set up billing for your project" ([fórum, out/2026](https://discuss.ai.google.dev/t/google-search-grounding/191945)). Outro relato mostra o painel do AI Studio com "Gemini 3: 0" de busca no grátis ([fórum](https://discuss.ai.google.dev/t/google-ai-studio-search-grounding-api-limits/175663)).
2. Só a família 2.x ainda tem busca grátis, e há relato de que pedidos com busca no 2.5-flash entram na mesma conta de "Gemini 3", esgotando ([fórum, abr/2026](https://discuss.ai.google.dev/t/grounding-with-google-search-requests-on-gemini-2-5-flash-are-counted-under-gemini-3-rate-limit-category/141121)). O Google disse que não reproduziu; sem conclusão.
3. Nosso script tentava os 3.x primeiro (que nunca vão funcionar com busca) e só depois o 2.5. Isso gastava tentativas e escondia a causa.
4. Com faturamento ligado: projetos pagos ganham 5.000 buscas grátis por mês nos modelos 3.x, depois US$ 14 por 1.000 ([fórum](https://discuss.ai.google.dev/t/google-search-grounding/191945)). Isso é decisão de dinheiro do Lucas. Conferir na página oficial de preços antes de ligar, porque o número veio do fórum.

Não deu para testar a chave nesta sessão (a gravação da chave no ambiente foi barrada pela checagem de segurança). O diagnóstico acima vem das fontes e dos erros já registrados no repo; a próxima sessão de produção confirma rodando `python3 kit/gemini.py texto --prompt "teste" --busca` e olhando o código de saída.

## O que mudou no código (02/12)
- `kit/gemini.py`: com `--busca`, tenta primeiro gemini-2.5-flash, 2.5-flash-lite e 2.0-flash (os únicos com busca grátis), depois os outros.
- Se TODOS derem 429 com busca, sai com código 3 e a mensagem "BUSCA SEM COTA". Nunca cai sozinho para "sem busca": fato sem fonte é pior que nenhum fato.
- Testes sem rede em `kit/testes/test_gemini.py`.

## Passo a passo para quem usa (G1, dev-fatos, roteiristas)
1. Fatos e fontes: rodar com `--busca`. Se sair com código 3, usar WebSearch e WebFetch do Claude e ABRIR as páginas (lição O1 de 26/11: nunca confiar em URL do Gemini sem abrir).
2. Volume sem fato novo (rascunho de roteiro, 3 versões de gancho, cenas.json, plateia de vídeo, revisão de som, comparação de 2 vídeos): rodar SEM `--busca`. Isso funciona no grátis e não gasta o limite do Claude.
3. Tendências (G1): o Gemini sem busca não sabe o que está em alta hoje. Pesquisar com WebSearch e passar o resultado no prompt para o Gemini pontuar e filtrar.
4. Nunca escrever, imprimir ou commitar a chave. Ela vem do Drive "PipoPop - segredos" para ~/.pipo/gemini_key, como já diz 05_GEMINI.md.

## O que fica para o Lucas (custa dinheiro, não liguei)
- Ligar o faturamento no projeto da chave no Google AI Studio libera: busca nos 3.x (5.000 por mês sem custo, segundo o fórum) e os modelos Pro para revisar vídeo. Antes, definir um teto de gasto no Google Cloud. Sem isso, o canal segue com o fluxo acima, que é grátis.
