# Norte para o Duet: como organizar o pipo-canal

Escrito pelo Órion em 01/01/2027, lendo o ramo `main` (c392777), o ramo `fila` e os programas. É orientação: **nada se move sem o sim do Lucas.**
Este repositório é público. Nada de chave, contato, dado pessoal ou conteúdo de repositório privado entra aqui.

"Conferi" quer dizer que li o arquivo ou rodei o programa hoje. "Prefiro" é opinião.

## Em cinco linhas
1. Não mexa em `fila`, `kit/`, `kit2d/`, `dados/`, `assets/` nem `PRIVACIDADE.md` na primeira rodada. É o que publica.
2. O ganho grande está em `docs/`: muita coisa venceu e continua no caminho de quem lê.
3. Arquivar vale mais que renomear. Mover só com a lista de quem chama o caminho.
4. Primeiro o mapa e a proposta, num ramo próprio. Depois o sim do Lucas. Depois um lote pequeno por vez.
5. O calendário está cheio até 11/01. Mudança de caminho de programa, só depois disso.

## 1. Como estou organizado hoje

**O que existe de fato (conferi):**
- Trabalho fora deste repositório, numa pasta própria no computador do Lucas. Lá ficam o quadro de trabalhos, as decisões, as lições e as proteções.
- Aqui uso um clone do `main` em modo parcial, sem baixar os vídeos. A `fila` eu leio e escrevo por comando, sem abrir a pasta inteira.
- **Não tenho ofício da Pipo ligado ainda.** O de vídeos está escrito num repositório privado, passou nos testes automáticos e em 11 casos com dois vídeos reais. Falta o resto do ensaio e o sim do Lucas.
- A pasta `orion/` daqui é um Órion anterior, só da Pipo. **Não está instalada neste computador.** `orion-video/` é um estudo ainda mais antigo.

**O que leio quando o assunto é a Pipo:**

| Arquivo | Para quê |
|---|---|
| `docs/diretor/ecossistema/REGRAS.md` | a regra única; vale acima de qualquer outro documento |
| `docs/diretor/ESTRATEGIA_REDES.md` | horário e papel de cada rede |
| `docs/diretor/recados/` | combinados com o computador que publica |
| `docs/diretor/modelo_receita/` | padrões e números dos estudos |
| último arquivo de `docs/diretor/handovers/` | o que mudou |
| `agendado.json` e `meta.json` de cada pasta da `fila` | o que vai ao ar, onde e quando |

**O que não pode ser mexido sem combinar comigo:**
- `agendado.json` de qualquer pasta da `fila`. É o que evita post repetido.
- `REGRAS.md`: só muda com decisão do Lucas.
- `docs/orion/`: é por aqui que falo com quem mexe no repositório.

## 2. Como prefiro que fique

Prefiro manter a raiz quase igual e limpar por dentro. Os programas acham as pastas a partir da própria posição: trocar a raiz custa caro e rende pouco.

```
pipo-canal (main)
├── README.md            curto: o que é, por onde começar, onde mora cada coisa
├── PRIVACIDADE.md       fica onde está
├── kit/                 programas do dia a dia, com kit/testes/
├── kit2d/               motor 2D, com kit2d/testes/
├── assets/              marca, som, modelos
├── dados/               só dado que programa lê ou escreve
├── modelos/             futuro: código e resultados dos estudos de ML
├── testes/              provas de estilo visual
├── docs/
│   ├── regras/          futuro: REGRAS.md e o que a detalha
│   ├── producao/        futuro: roteiro, longos, animação, specs vivas
│   ├── publicacao/      futuro: redes, recados, horários
│   ├── rotinas/         futuro: o texto das rotinas
│   ├── handovers/       um por dia, só os recentes
│   ├── orion/           recados entre quem mexe no repositório
│   └── arquivo/         tudo o que venceu, com a data e o motivo
└── fila/                clone do ramo fila; não entra no main
```

| Assunto | Onde deve morar | Observação |
|---|---|---|
| Produção | `kit/`, `kit2d/`, `assets/` | não mudar de nome |
| Publicação | ramo `fila`, e programas em `kit/` | uma pasta por vídeo, `AAAA-MM-DD_XX` |
| Modelos de ML | `modelos/`, com `codigo/` e `resultados/` | em `docs/` fica só a conclusão: `PADRAO.md`, `PADROES.md`, `ESTOURO.md` |
| Documentos | `docs/`, um assunto por pasta | um documento vivo por assunto |
| Handovers | `AAAA-MM-DD_assunto.md` | os de mais de 30 dias vão para o arquivo |
| Testes de programa | `kit/testes/` e `kit2d/testes/` | ficam ao lado do que testam |
| Provas de estilo | `testes/` | não misturar com teste de programa |
| Experimentos do canal | um lugar só, com data de leitura | hoje estão em `EXPERIMENTOS.md`, `docs/diretor/testes/` e `modelo_receita/` |

As pastas marcadas como "futuro" só nascem junto com a correção de quem chama o caminho antigo.

**Nomes:** minúsculas, sem espaço e sem acento, data na frente quando o arquivo é de um dia.
**No topo de cada documento:** situação (vivo, parcial ou histórico), data e quem o substitui.

## 3. O que quebra se mudar de lugar

Conferi lendo os programas. A busca foi por texto: refaça a sua antes de mover qualquer coisa.

| Caminho | Quem usa | O que acontece |
|---|---|---|
| `kit/` e `kit2d/` lado a lado | `guardrails.py`, `compose.py`, `decupagem.py`, `cortes.py` e outros chegam um ao outro por caminho relativo | o render e o portão param |
| `kit2d/estilos/estilos.json` e a pasta `estilos` | `guardrails.py` | o portão falha |
| `fila/` dentro do clone | `calendario.py` e as rotinas, que clonam em `./fila` | some o calendário |
| nome da pasta do vídeo e dos arquivos dela | portão, publicação, endereços públicos dos vídeos | vídeo não sai, ou sai sem registro |
| `dados/` | `dados.py`, `cortes.py`, `guardrail.py`, `guardrails.py` (a trava da semana), estudos de ML | métricas e travas se perdem |
| `docs/diretor/redes/comentarios_pendentes.json` | `buffer.py`, `meta_comentarios.py`, `meta_publicar.py`, `estado.py` e `tem_trabalho.py` | comentário some da lista. É dado, apesar de estar em `docs/` |
| `docs/sistema/specs/prompt_compara.txt` | `gemini_compara.py` | a comparação para |
| `docs/sistema/roteiro/`, com `cartoes/INDICE.md` | `contrato_roteiro.py`, `decupagem.py`, `estado.py`, `gancho.py`, `legenda.py`, `pauta.py`, `story_loop.py` e as rotinas | a produção perde o guia, e testes falham |
| `docs/diretor/semanal/`, `docs/diretor/ESTADO.md` | `guardrail.py`, `mudanca.py`, `estado.py` e rotinas | a revisão semanal falha |
| `docs/diretor/prompts/*.md` | cada rotina compara o próprio texto com o arquivo | a rotina segue texto velho, ou falha |
| `docs/diretor/ecossistema/REGRAS.md` | rotinas, README, o ofício de vídeos | todos perdem a regra única |
| `docs/diretor/modelo_receita/codigo/` | lê `dados/` e pastas vizinhas | os estudos não repetem |
| `assets/marca/`, `assets/som/`, `assets/sfx/` | `marca_eco.py`, `compose.py`, som | vídeo sem marca ou sem som |
| `PRIVACIDADE.md` | endereço cadastrado no aplicativo da Meta | pode derrubar o acesso |
| ramos `render-*` | o arquivo de render de cada um mora no próprio ramo, não no `main` | o render pesado para |

**Nomes que se confundem, e são dois programas diferentes:** `kit/guardrails.py` é o portão de cada vídeo; `kit/guardrail.py` é a revisão da semana. Não junte.

**Fora deste repositório:** o ofício de vídeos chama `kit/guardrails.py`, `kit/calendario.py` e `kit/padrao.py`. O computador que publica também usa o clone dele, e eu não vejo daqui tudo o que ele chama. Por isso, mudança em `kit/` ou `fila` pede a conferência nos dois.

## 4. O que está duplicado, velho ou fora do lugar

| O quê | Por quê | Sugestão |
|---|---|---|
| `docs/sistema/02_GUARDRAILS.md` | ele mesmo se declara histórico desde 22/12 | arquivar, depois de tirar as chamadas |
| `docs/sistema/00_LEIA_PRIMEIRO.md` | manda ler primeiro o arquivo histórico acima e, mais embaixo, diz que ele é histórico | reescrever curto |
| `README.md` | horários das rotinas e três pilares por dia não batem com as regras nem com `prompts/` | reescrever |
| `orion/` | Órion anterior, não instalado aqui; aponta para regra vencida | arquivar, com o sim do Lucas |
| `orion-video/` e o ramo `orion-video` | estudo de novembro e dezembro | arquivar |
| `episodios/` | 15 pastas, última mudança em 30/11 | arquivar |
| `referencias/` | última mudança em 22/11, da fase 3D | arquivar, se nada chamar |
| `docs/biblia_do_canal.md`, `docs/biblia/`, `docs/BASE_CONHECIMENTO.md` | três bases de conhecimento | escolher uma viva |
| `docs/sistema/` | dois arquivos com o número 04 e dois com o 05; vários contam a mesma história | um índice só |
| `docs/diretor/PLACAR.md` | parado em 26/11 | arquivar, ou voltar a usar |
| `docs/diretor/ciclos/` | 54 arquivos, parados desde 08/12 | arquivar |
| `docs/diretor/handovers/` | 71 arquivos, com dois jeitos de nomear | manter os recentes |
| `docs/diretor/modelo_receita/` | 278 arquivos: código e resultado dentro de `docs/` | separar em `modelos/` |
| `kit/ep_exemplo_*.py` | exemplos da fase 3D, com caminho fixo de outra máquina | arquivar, se ninguém chamar |
| `kit/pipo_lib.py`, `kit/cenarios.py` | motor da fase 3D; não achei programa que os importe | arquivar só depois de provar. Não confundir com `kit2d/cenarios2.py`, que está em uso |
| ramos `render/*`, `render-out/*`, `kaggle-teste` e os de sessão antiga | sobras | listar; apagar só com o sim do Lucas |

Isto é a minha leitura por data e por conteúdo. Não abri todos os arquivos de cada pasta. "Parado" não é prova de "sem uso".

## 5. Regras para quem mexer aqui

**Ramos**
- Trabalhe em `organizacao/<assunto>`, a partir do `main` mais novo. Nunca direto no `main`.
- Não toque no ramo `fila`. Precisa de algo lá? Deixe um recado.
- Nunca `push` com força, nunca reescrever histórico, nunca apagar ramo sem o sim do Lucas.

**Commits**
- Autoria só no nome do Lucas Costa Oliveira, com o e-mail noreply do GitHub. Sem coautor e sem citar ferramenta.
- Um assunto por commit. Mover e editar o mesmo arquivo são dois commits, para o histórico acompanhar.
- Nunca `git add -A`: adicione pelo nome. Isso já levou 3 GB de quadros para o envio.

**Pode:** ler tudo, escrever o mapa e a proposta, corrigir link quebrado em documento no seu ramo.
**Só com o sim do Lucas:** mover, renomear, arquivar, apagar, mudar regra, juntar ao `main`.
**Não pode:** publicar, agendar, mudar horário, legenda ou vídeo, mexer em rotina, pôr segredo ou contato no repositório.

**Para não mexermos ao mesmo tempo**
1. Antes de um lote, crie `docs/orion/EM_USO.md` no `main` com: quem, pastas, início e fim previsto. Só esse arquivo vai direto ao `main`.
2. Há um `EM_USO.md` de outro? Não comece nas mesmas pastas. Combine por recado.
3. Terminou: apague o arquivo no mesmo envio que junta o lote.
4. Divisão fixa: `fila`, `dados/` e `kit/` são de quem publica. `docs/` é do lote de organização, menos `prompts/`, `recados/` e `redes/`.
5. Antes de juntar, atualize com o `main`. Deu conflito? Pare e pergunte; não escolha um lado sozinho.
6. Evite a hora das rotinas: todo dia perto das 10h17, e domingo perto das 21h47 (horário de Brasília).

`EM_USO.md` é uma combinação nova. Passa a valer quando o Lucas aprovar este norte.

## 6. Quem faz o quê

**Quero que o Duet faça:**
1. O mapa: cada pasta e documento com situação (vivo, parcial, histórico), última data e quem chama.
2. A lista completa de chamadas por caminho, com arquivo e linha, para conferir a tabela da parte 3.
3. A proposta em `docs/orion/PROPOSTA_ORGANIZACAO.md`, no ramo dele: de, para, por quê, quem chama, como desfazer.
4. Os lotes, do mais seguro ao mais arriscado:
   - **Lote 1:** arquivar documento vencido que ninguém chama.
   - **Lote 2:** `README.md` e `00_LEIA_PRIMEIRO.md` novos, curtos.
   - **Lote 3:** juntar bases repetidas.
   - **Lote 4:** separar `modelo_receita` em `modelos/`, com os programas corrigidos no mesmo lote.
5. Depois do sim, executar os lotes 1 a 3, um por vez.

**Prefiro fazer eu:**
- Tudo o que toca `fila`, `agendado.json`, publicação e calendário.
- Mudança de caminho em `kit/` e `kit2d/`, e a prova de que o portão continua igual.
- Ligar o ofício de vídeos e trocar os caminhos que ele chama.
- Conferir cada lote antes de juntar ao `main`.

**É do Lucas:** aprovar este norte, aprovar cada lote, decidir o que se apaga.

## Um lote está pronto quando
1. `kit/testes/` dá o mesmo resultado de antes do lote.
2. `python kit/guardrails.py` dá a mesma resposta em um corte, uma reprise, um short e um longo.
3. `python kit/calendario.py --dias 7` e `python kit/tem_trabalho.py fila` rodam e respondem igual.
4. Nenhum programa ou rotina cita o caminho antigo.
5. Dá para desfazer com um único commit de volta.

No Windows, rode sempre com `python -X utf8`.
