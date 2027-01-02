# Fábrica de personagens (01/01/2027)

Pedido do Lucas: mais casos como o do Wesley, um modelo de IA e um fluxo para criar personagens nossos. Nada aqui muda o calendário, a produção ou a regra de julgamento dos personagens atuais. Nada foi publicado.

## 1. Resposta curta

- **A IA não sabe, antes de postar, qual personagem vai pegar.** Ela gera muitos, corta os fracos e lê o resultado de cada episódio melhor do que o olho.
- **O que mais limita é testar poucos.** Com a premissa de que 13% dos personagens são acerto, o teste de 3 x 4 acha um em cerca de 26% das vezes. Com 12 pilotos e 36 vídeos, em cerca de 59%.
- **A regra já escrita para 12/01 está boa para o nosso canal.** Quase não elege falso (2%), porque os nossos vídeos quase nunca passam de 1,5 vez o normal por sorte.
- **Nada garante.** Num estúdio grande, mais de 30 personagens testados deram 4 sucessos.

## 2. O que a pesquisa nova achou

Lido por resumo de página, sem abrir os perfis. Conferi na fonte só a regra do YouTube e o número do BuzzFeed. Não achei estudo que isole o efeito de personagem recorrente em vídeo curto orgânico.

### Pegaram

| Caso | O que é | Números | Fonte |
|---|---|---|---|
| Mr. Nobody (IA) | homem de terno e cabeça enfaixada que dança | 0 a 100 mil seguidores em 8 semanas, 2 a 3 vídeos por dia (relato do autor) | [higgsfield](https://higgsfield.ai/@mrnobodyy/blogs/100k-tiktok-followers-in-8-weeks) |
| Le Poisson Steve (2D simples) | peixe laranja com braços que desfila | 1º post, 8,5 mi em uma semana; o canal próprio ficou pequeno | [knowyourmeme](https://knowyourmeme.com/memes/le-poisson-steve) |
| Crawly, o mago verde | mago que engatinha em loja até ser expulso | já engatinhava em lojas havia meses; com o personagem, 11 mi em 3 dias | [knowyourmeme](https://knowyourmeme.com/memes/tiny-green-mall-wizard-crawly_possessed) |
| Jean Phil (IA) | loiro de bigode que luta com a sombra | 100 mil na 1ª semana; na 4ª, só mais 5 mil | [creatorflow](https://creatorflow.so/blog/jean-phil-ai-influencer/) |
| Gatos chineses (IA) | gatos que cozinham na roça | 1,76 mi de seguidores em 7 meses; o 2º gato entrou porque só o visual não bastava | [SCMP](https://www.scmp.com/news/people-culture/china-personalities/article/3373622/ai-generated-cats-showcasing-rural-life-chinese-cuisine-land-major-brand-sponsorships) |
| Tiny Grandma (boneca) | avó minúscula dona de restaurante | dezenas de milhares para 2 mi por vídeo, depois de 6 meses de preparo | [cartoonbrew](https://www.cartoonbrew.com/shorts/tiny-grandma-youtube-marie-hart-peter-heacock-260502.html) |
| That's So Drea (boneca) | boneca penteada como filha | no YouTube, 10 mil a 100 mil inscritos em 2 semanas | [tubefilter](https://www.tubefilter.com/2024/01/05/youtube-millionaires-thats-so-drea/amp/) |
| Zuka (IA, Brasil) | bola de futebol falante, de empresa | 500 mil seguidores em 40 dias (número da própria empresa) | [forbes](https://forbes.com.br/forbes-tech/2026/04/conheca-a-empresa-que-quer-transformar-o-creator-economy-na-nova-disney-da-ia/) |

### Falharam ou morreram

| Caso | O que houve | Fonte |
|---|---|---|
| BuzzFeed Animation Lab | mais de 30 personagens, 4 sucessos (matéria de 2021) | [inc](https://www.inc.com/geoffrey-james/tiktok-buzzfeed-are-disrupting-a-250b-industry.html) |
| Fruit Love Island (IA) | 300 mi de views e fim em 15 dias | [wikipedia](https://en.wikipedia.org/wiki/Fruit_Love_Island) |
| Bandar Apna Dost (IA) | 2,07 bi de views, depois perdeu a maior parte dos vídeos e das views | [buzzincontent](https://www.buzzincontent.com/news/bandar-apna-dost-youtube-videos-removed-ai-monetisation-rules-appeal-12961968) |
| Canal de IA com 29 vídeos | 6 mil views e 7 inscritos | [dev.to](https://dev.to/maxxmini/i-automated-a-youtube-channel-with-ai-29-videos-0-budget-heres-what-happened-1ef8) |
| Big Yowie, antes do acerto | cerca de 12 experimentos que não pegaram | [kapwing](https://www.kapwing.com/resources/what-it-takes-to-make-viral-ai-video-content-we-asked-bigfoot/) |

### O que se repete (leitura minha, amostra puxada para quem deu certo)
1. Silhueta com um traço estranho, legível em 1 segundo.
2. Uma ação fixa em cenário que muda.
3. Relação ou tipo social que a pessoa reconhece (mãe e filha, avó, vizinho).
4. Quando o personagem certo entra, o sinal costuma vir cedo, no 1º ou 2º vídeo.
5. Traço sozinho esfria em semanas; segundo personagem ou arco curto reacende.

## 3. O modelo de IA

Quatro peças. Só a última é treinada, e ainda não tem dado para isso.

1. **Gerador** (LLM grátis): recebe a ficha em branco (seção 6) e devolve 30 candidatos diferentes entre si.
2. **Porteiro**: lista de cortes objetivos (seção 4, etapa 2). Não dá nota de sucesso. A melhor conta que temos, com o histórico do canal, acerta 65,5% ao apontar qual vídeo estoura contra um comum, e nunca viu personagem.
3. **Juiz** (`juiz.py`): depois de cada episódio, diz a chance de o personagem ser um acerto.
   - Nota do episódio: log das views do 1º dia sobre a mediana dos 20 anteriores, média das redes, com piso de metade do normal (tombo grande é distribuição).
   - Parte de 13% de chance e atualiza: comum fica perto de 1 vez o normal, acerto perto de 5 vezes.
   - Dobra acima de 80%, mata abaixo de 5%, nunca decide com 1 episódio. A verba extra vai para quem tem mais chance (amostragem de Thompson).
   - `python juiz.py episodios.csv`, colunas `personagem,episodio,rede,views,base`.
4. **Aprendiz** (depois): com 150 a 200 vídeos nossos anotados (personagem, traços, emoção, retenção), treinar o modelo do próprio canal.

### O que a simulação mostra (`python simula.py`, uns 8 min)
Barulho tirado dos nossos 44 números de alcance no Instagram e views no YouTube. "Acerto de verdade" = efeito de 3 vezes ou mais.

| Plano de teste | Acha um acerto (premissa 5% / 13% / 25%) | Elege um falso (13%) |
|---|---|---|
| Regra de 12/01, 3 x 4 | 11 / 26 / 46% | 2% |
| 3 x 4 só com o juiz | 5 / 14 / 32% | 0% |
| 6 pilotos e juiz, 12 vídeos | 11 / 32 / 56% | 0% |
| 8 pilotos e juiz, 24 vídeos | 16 / 44 / 72% | 0% |
| 12 pilotos e juiz, 36 vídeos | 24 / 59 / 87% | 0% |

Num perfil que oscila muito para cima (desvio 1,0, normal), a regra "2 de 4 passam de 2,7 vezes" elege falso em 37% das vezes e o juiz em 2% a 15%. Lá o juiz usa `RUIDO = 1.0` e `PISO = -9`.

**Atalho dos envios:** a regra de 12/01 também dá vitória com envios acima de 1 por mil, e a simulação não inclui isso. Nos nossos reels, 3 de 47 passaram disso (2 envios em 1.000 pessoas já bastam). Vale escrever antes de 12/01 se é a média dos 4 episódios; um episódio só não deveria eleger.

**Limites:** os 13%, o efeito de 5 vezes e o formato do barulho são suposições. Os 13% vêm de um estúdio com marca grande e podem ser otimistas para nós. A simulação serve para comparar planos, não para prometer resultado.

## 4. Fluxo de desenvolvimento

| Etapa | O que sai | Passa se | Quem |
|---|---|---|---|
| 1. Gerar | 30 fichas | não repete nome, traço nem motor de episódio | IA |
| 2. Cortar | 6 fichas | todos os cortes abaixo | IA |
| 3. Desenhar | 1 quadro parado por personagem | reconhecível em silhueta preta no tamanho do celular; Lucas aprova (REGRAS §4.22) | IA e Lucas |
| 4. Piloto | 1 short de 15 a 30 s por personagem, mesmo formato e horário | passou no portão | IA; Lucas aprova o post |
| 5. Julgar | chance de cada um em 72 h | metade de cima ganha o 2º e o 3º episódio | juiz |
| 6. Dobrar | 1 por dia por 2 semanas, situação e desfecho sempre novos | 3 seguidos abaixo da própria média: entra um 2º personagem ou descansa | juiz e Lucas |
| 7. Registrar | personagem, episódio e notas no `videos.jsonl` | sempre, também os que morreram | IA |

Cortes da etapa 2:
- um traço absurdo fixo, uma ação fixa e um lugar;
- dá para listar 20 episódios diferentes, com desfechos diferentes (o YouTube não monetiza "personagens na mesma situação repetidas vezes com o mesmo desfecho");
- nada de Wesley, cuia, escola, olho amarelo ou sorriso gigante, nem parecido com marca ou pessoa real;
- nunca política, religião ou futebol; humor adulto, não infantil;
- dá para desenhar no `kit2d` em camadas, que mantém o personagem igual de graça e deixa prova de autoria.

Trial Reels ajuda no piloto (vai só para não seguidores, métricas em cerca de 24 h), se a conta tiver os 200 seguidores exigidos.

## 5. Como isso encaixa nos personagens atuais

- Dona Celma, Brito e Jurema: 12 episódios de 12 a 23/01, decisão em 26/01 pela regra já escrita. Nada muda.
- O juiz roda **em sombra**: registrado aqui antes do 1º episódio, com `RUIDO = 0.7`, `PISO = -0.7` e 13%. Depois de cada episódio anota a chance, sem decidir nada.
- Validação sem a parte 4: comparar em 26/01 e depois o que o juiz disse no 2º episódio com o que o personagem fez no 3º e no 4º. É dado novo, que ninguém viu.
- Depois de 26/01: a fila nova entra por esta fábrica, no lugar de quem perder.
- Validação com mais casos: `modelo_receita/codigo/pc/personagem_recorrente.py` mede, só nas partes 0 a 3 da base do TikTok, quantos canais que criaram um nome ou bordão próprio pegaram, quantos largaram e se o sinal dos 2 primeiros vídeos se mantém. Dá a chance real de acerto no lugar dos 13%. Rodar no PC novo quando a prova final terminar:
  ```
  cd C:\Users\Lucas\pipo_ml\repo\docs\diretor\modelo_receita\codigo\pc
  python personagem_recorrente.py
  ```

## 6. Ficha em branco (entrada do gerador)

> Crie 30 personagens para shorts em 2D, em português do Brasil, humor adulto e seco. Para cada um: nome; traço visual absurdo e fixo que se reconhece em silhueta; lugar fixo do dia a dia brasileiro; ação fixa que se repete com resultado diferente; quem narra e que relação tem com o personagem; segredo que nunca é dito; o que o público vai discutir nos comentários; 5 títulos de episódio, cada um com desfecho diferente. Proibido copiar personagem existente, marca ou pessoa real; nada de política, religião ou futebol; os 30 precisam ser diferentes entre si em traço, lugar e ação.

Exemplos de saída, ainda sem conferir nome nem originalidade:

| Nome | Traço | Lugar | Ação fixa |
|---|---|---|---|
| Rosângela do cartório | carimbo maior que o braço | cartório de bairro | carimba a mentira na testa de quem fala |
| Seu Nivaldo | trena que nunca termina de sair | obra eterna na rua | mede o que ninguém pediu e acerta o que vai dar errado |
| Cleide do suporte | headset que não tira nem dormindo | sala de casa | transforma cada briga de família em protocolo |
| Val da feira | pilha de sacolas mais alta que a barraca | feira de domingo | troca o que você pediu pelo que você precisava |

## 7. Riscos

- YouTube: conteúdo repetitivo ou de molde genérico perde monetização; IA para mostrar personagem e história que você inventou é permitida ([regra](https://support.google.com/youtube/answer/1311392?hl=en)).
- TikTok pede rótulo em conteúdo todo gerado por IA, sem exceção clara para desenho; rotular na dúvida.
- Direito autoral: o desenho é protegido sem registro e nome isolado não é (Lei 9.610). Registro de marca no INPI só depois que pegar (cerca de R$ 440 por classe com desconto).
