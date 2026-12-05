# Órion do PipoPop

Porta de conversa do Lucas para fazer vídeos do canal. Você fala com o Órion; ele olha o estado do canal, abre um
gerente por vídeo, e os agentes fazem roteiro, produção, QA, publicação, métricas e comentários. O que sai entra na
mesma fila, nos mesmos dados e nos mesmos handovers do Diretor da nuvem.

> Até 05/12/2026 o Órion era o orquestrador do trabalho de programação. O escopo mudou: agora é só o PipoPop. Do Órion
> antigo veio o método (gerentes, agentes limpos, guardas com teste, aposentadoria por contexto, lições, painel), sem
> nenhum conteúdo de trabalho.

Constituição: [CLAUDE.md](CLAUDE.md) · como funciona e por quê: [ARQUITETURA.md](ARQUITETURA.md) · regras do canal:
`docs/sistema/02_GUARDRAILS.md`.

## Instalar (uma vez, no Claude Code com a conta pessoal)
Da pasta do clone do pipo-canal:
```bash
claude plugin marketplace add ./orion
claude plugin install orion-pipo@orion-pipo-local
```
E a fila, uma vez (gitignored na raiz):
```bash
git clone --depth 1 --branch fila https://github.com/Lucas1234487/pipo-canal fila
```
Os ganchos chamam `python3` e, se não existir, `python` (Windows). Depois de mudar `plugin/`, suba a versão em
`plugin/.claude-plugin/plugin.json`, rode `claude plugin marketplace update orion-pipo-local` e
`claude plugin update orion-pipo@orion-pipo-local`, e reinicie a sessão. Desligar: `claude plugin disable orion-pipo`.

Nunca no PC ou no Chrome do trabalho.

## Usar
Abra uma sessão do Claude Code na pasta `orion/` (ela carrega o CLAUDE.md) e fale normalmente:

| Você diz | O que acontece |
|---|---|
| "bom dia", "como tá o canal?" | posse: o que vai ao ar, números, o que precisa de você |
| "faz um C sobre por que o gato ronrona" | gerente de vídeo: roteiro (Opus), produção (Sonnet), QA duplo, guardrails, fila |
| "amanhã quero um H da Loira do Banheiro" | vira pedido em PAUTAS.md; a produção da madrugada faz primeiro |
| "segura o M de hoje" | segurar.json na hora e, se já agendado, sai da fila da rede |
| "publica a fila" | agendamento nas 3 redes (Metricool, Buffer, Chrome pessoal) |
| "achei o H fraco, o som tava ótimo" | vira avaliação e regra no caderno do papel |
| "responde os comentários" | rodada na voz da Pipo |
| "como foi a semana?" | números, melhor e pior vídeo, 1 mudança proposta |
| "mostra o painel" | `orion/painel/index.html` |

A produção (render 2D e áudio) precisa de Linux com o kit (`bash kit/setup.sh`). No PC sem isso, peça o vídeo numa
sessão de nuvem do Claude Code com este repo ("leia orion/CLAUDE.md e assuma o Órion") ou deixe como pedido para a
madrugada.

## Peças
```
orion/
├── CLAUDE.md, ARQUITETURA.md, README.md
├── config.json              limites: contexto 60/70, agentes por dia, sites bloqueados no Chrome, lições no contexto
├── .claude-plugin/          marketplace local "orion-pipo-local"
├── plugin/                  o plugin "orion-pipo"
│   ├── agents/              roteirista, produtor, qa-claude, pesquisador, publicador, analista, comentarista, melhorias, criador
│   ├── skills/              posse, fazer-video, gerente-video, pedido, vetar, publicar, avaliar, comentarios, semanal, aposentar, licoes, painel
│   ├── hooks/               guard.py (política), regras.py (aposentar, lições, veto), vivo.py (agentes ao vivo), comum.py
│   └── scripts/             orion.py (posse, pedido, veto, avaliação, gerentes), licoes.py, painel.py, testes.py
├── estado/                  local, fora do git (só licoes.json vai para o git)
└── painel/index.html        gerado, fora do git
```

## Testes
`python3 orion/plugin/scripts/testes.py` (da raiz): guardas, aposentadoria, lições, pedido, veto e painel, numa cópia
temporária. Toda regra nova que der para checar vira guarda com caso de teste.
