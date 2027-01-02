# Texto para o PC novo (colar no Claude Code de lá, uma vez só)

Contexto: sou o Lucas e este é o meu PC novo, pessoal. Quero deixar ligada a fila de estudo do meu canal PipoPop, que trabalha sozinha por horas. Faça:

1. Baixe só a parte do estudo do meu repositório público:
   `git clone --depth 1 --filter=blob:none --sparse https://github.com/Lucas1234487/pipo-canal ~/pipo_ml/repo`
   `git -C ~/pipo_ml/repo sparse-checkout set docs/diretor/modelo_receita`
2. Use o Python da coleta de ontem (3.11 a 3.13) e instale: `pip install -U numpy scipy pyarrow tokenizers onnxruntime scikit-learn lightgbm xgboost catboost numba jax optax`. Se algum pacote não existir para a versão, crie um ambiente em `~/pipo_ml/venv` com Python 3.12 e use ele.
3. Ligue numa janela própria, para continuar mesmo se este chat fechar: `python ~/pipo_ml/repo/docs/diretor/modelo_receita/codigo/pc/roda.py --horas 14`. Ele roda em prioridade baixa, deixa 2 núcleos livres e segura o PC acordado.
4. Espere a tarefa `e01_base` terminar e confira em `~/pipo_ml/feito.json` se deu `ok`. Erro de pacote ou de Windows: conserte o ambiente e ligue de novo. Erro do programa: não mexa no código, me mostre o fim do log em `~/pipo_ml/logs`.
5. Veja se ele conseguiu subir o resultado para o repositório. Se aparecer "nao consegui subir sozinho" e este PC tiver a minha conta pessoal do GitHub (Lucas1234487), acerte a credencial só neste clone. Se não tiver, tudo bem: os resultados ficam em `~/pipo_ml/resultados_para_anexar.zip` e eu anexo no outro chat.

Regras: nada de conta ou pasta do trabalho, nada de mexer no git global, nada de senha ou token em arquivo. Não apague o que já existe em `~/pipo_ml`. No fim, me diga em uma linha: a fila está ligada? A base deu ok? Subiu sozinho ou vou precisar anexar?
