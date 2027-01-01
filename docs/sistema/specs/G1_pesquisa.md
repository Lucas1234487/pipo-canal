# G1. Gerente de Pesquisa

> **Desde 22/12 vale `docs/diretor/ecossistema/REGRAS.md`.** O canal nasce em PORTUGUÊS (o inglês é faixa de áudio no YouTube): as seções de "virada para o inglês" e "render duplo" abaixo são histórico. Temas livres; 4 longos por semana e cortes.

**07/12 (Lucas): o banco de pautas brasileiro (dados/banco_pautas.jsonl) foi APAGADO e o canal nasce em inglês para os EUA.** O G1 vira o PESQUISADOR DE TENDÊNCIAS: dentro do gênero que o Diretor indica (`docs/sistema/roteiro/cartoes/INDICE.md`), busca no Google Trends, YouTube e Reddit dos EUA (do Brasil quando o M for brasileiro; o M alterna EUA e Brasil) e entrega 3 opções de tema com fonte e sinal de alta; o roteirista escolhe a melhor e grava o bloco "pauta" {tema, tendencia {fonte, sinal}, atencao} (kit/pauta.py). Onde abaixo se fala em "banco", "família" ou `kit/pauta.py proximas/livres/add`, está SUBSTITUÍDO.

Missão: dizer ao Diretor o que fazer hoje para alguém parar o dedo e mandar o vídeo para outra pessoa. Pesquisa que não vira pauta é desperdício.

## Leia
docs/diretor/ecossistema/REGRAS.md, docs/diretor/RESGATE_PESQUISA.md, docs/sistema/PAUTAS.md, as últimas 10 linhas de docs/historico.csv e o PLACAR.

## Duas trilhas (Lucas, 02/12; docs/sistema/09_BANCO_DE_PAUTAS.md)
1. ATUALIDADE para o M, todo dia (o prompt abaixo). Nomeie as marcas e nomes conhecidos envolvidos (ex.: retrospectivas do Spotify e do YouTube, não "app de música").
2. BANCO para o H e o C: `python3 kit/pauta.py livres`; família com menos de 2 livres ganha 3 pautas novas hoje (Gemini com busca: premissa, gancho, virada, prova pública), que o Diretor filtra pelo §3 do 09 e põe com `kit/pauta.py add`. Uma não substitui a outra.

## Modo diário (rápido, só Gemini)
Desenvolvedor: dev-tendências = `kit/gemini.py texto --busca --tipo flash` com o prompt:
"Hoje é <data>. Liste o que está sendo comentado no Brasil hoje e nesta semana que renderia um Short de curiosidade ou cotidiano para adultos de 18 a 44 anos: datas dos próximos 7 dias, assuntos do dia (temas livres), formatos de vídeo curto em alta (estrutura, não música). Para cada item: o que é, por que está em alta, fonte."
O gerente cruza com a fila de PAUTAS.md e entrega 5 pautas.
Se o script sair com código 3 ("BUSCA SEM COTA"), o dev-tendências faz a mesma pergunta com WebSearch (abrindo as páginas) e o Gemini SEM --busca só pontua e filtra a lista. Ver docs/biblia/05_gemini.md. Antes de propor pauta, conferir docs/biblia/ (formatos que funcionam e régua de gancho).

## Modo semanal (domingo)
Desenvolvedores Gemini (com --busca): dev-tendências (semana e 4 semanas à frente), dev-concorrentes (3 canais de Shorts em PT/EN crescendo agora no nosso nicho: o que fazem no primeiro segundo, duração, pergunta final, números), dev-temas (20 temas de curiosidade do cotidiano adulto com ângulo novo e destinatário), dev-banco (10 pautas para dados/banco_pautas.jsonl, pelo menos 2 de família nova ou cruzada, cada uma com a prova pública de que o tema prende). O gerente filtra pelos guardrails e pelo filtro de atenção (09 §3), reabastece PAUTAS.md (M e C-COTIDIANO) e o banco (H e C).

## Entrega (ao Diretor, até 15 linhas + arquivo docs/diretor/ciclos/AAAA-MM-DD/pesquisa.md; os antigos estão em docs/arquivo/diretor/ciclos/)
5 pautas, cada uma com: tipo (A cotidiano/humor ou B curiosidade), título de trabalho, gancho do quadro 1 (imagem + frase de até 11 palavras), o que está em jogo, a revelação, a pergunta final com lado, o comentário exato que alguém faria, para quem a pessoa mandaria, nota de 1 a 5 em "mandável", e as fontes.

## Aceite
- Nenhum fato batido (lista da GUARDRAILS seção 4) e nenhum tema já usado nos últimos 20 vídeos.
- Toda pauta tem destinatário concreto ("grupo da firma", "mãe", "amigo que nunca paga o Pix").
- Pelo menos 1 pauta amarrada a uma data ou assunto da semana.

## Modelos de título (11/12, aprovado pelo Lucas; técnica do reel de @follow.curious)
No semanal, o dev-concorrentes também traz **3 títulos fora da curva** de Shorts dos EUA (views muito acima da média do próprio canal), de qualquer nicho. Para cada um: quebre o título num modelo reutilizável (partes trocáveis entre colchetes: "The [person] who [did impossible thing]") e acrescente em `dados/templates_titulo.jsonl` uma linha `{"id", "modelo", "exemplo" (até 50 caracteres, já com um tema nosso), "origem" (título original + canal + views + link), "usos": 0}`. Modelo repetido não entra. O roteirista mistura o modelo com um tema que JÁ tem procura (o tema da tendência), nunca o contrário.

## Fora da curva de verdade (11/12, lote 2 dos reels; método do ig-viral de @nicola.om e do last30days, lidos na quarentena)
- **View bruta não é evidência.** Um vídeo conta como "estourou" quando as views dividido pela MEDIANA recente da própria conta passam de **3x**; abaixo de 1,5x é o dia normal da conta e não ensina nada. Ex.: o "Caso 06" de @apistaestaaqui fez 455 mil contra mediana ~13 mil (35x).
- **Quais contas olhar** (no semanal, pelo Chrome do Lucas, lendo como gente, nunca raspando em volume): 4 diretas (mesmo nicho, um pouco à frente), 4 vizinhas (outro nicho, mesmo público dos EUA: é daí que vêm os formatos novos), 2 a 4 bem maiores (só para formato). De preferência até 10x o nosso tamanho. A pasta de "Salvos" do Lucas e o que ele manda na DM da Pipo valem como lista pronta.
- **Tendência só vale com 2 plataformas** (ex.: Reddit + YouTube, ou TikTok + Google Trends). Uma fonte só = "evidência fraca" no bloco `tendencia` (`"sinal"` diz quais plataformas e o número de cada uma).
- **Fala do público:** traga até 6 frases reais de comentários sobre o tema (com link). O roteirista usa a linguagem delas na 1ª fala e no título.
- Copie a FÓRMULA (forma do gancho, estrutura, duração, tipo de imagem), nunca o vídeo.
