---
name: fazer-video
description: Fazer um vídeo do PipoPop a pedido do Lucas na conversa ("faz um vídeo sobre X", "quero um H de terror hoje", "refaz o C de amanhã"). Decide pasta, pilar e horário, confere trava e fila, e abre o gerente de vídeo. Para pauta de outro dia sem pressa, use orion-pipo:pedido.
---
# Fazer vídeo (Órion)

## 1. Entender o pedido (sem enrolar)
- Pilar: M (assunto do momento, 18-26 s em loop), H (história inspirada, 45-65 s), C (conhecimento, 18-26 s em loop).
  Se ele não disse e o tema deixa claro, escolha; se não, 1 pergunta com `AskUserQuestion`.
- Guarde as palavras dele (primeira fala, final, restrições) para o brief: pedido do Lucas sai como ele descreveu.
- Regras: `docs/diretor/ecossistema/REGRAS.md` (temas livres; o que nunca pode está no §1). Longos: quarta, sexta, sábado e domingo às 11:00; segunda, terça e quinta, short extra em loop; os pilares M/H/C abaixo valem só para pedido avulso de short.
- Item do §1 ou obra protegida: diga em uma linha o porquê e ofereça alternativa.

## 2. Onde e quando
- Pasta `AAAA-MM-DD_<pilar>` no dia em que vai ao ar; horário pelo `guardrails.SLOTS` (C 1º, M 2º, H 3º).
- Já existe pasta desse dia e pilar na fila? Pergunte se é para substituir (a antiga ganha `segurar.json`) ou usar
  outro dia. Nunca duas produções do mesmo pilar e dia.
- `fila/_trava_producao.json` ativo (< 5 h): o Diretor da nuvem está produzindo; espere ou produza para outro dia.
- Sem pressa (amanhã ou depois)? Prefira `orion-pipo:pedido`: a produção da madrugada faz, sem gastar a sessão.

## 3. Ambiente
A produção (render 2D, áudio) precisa de Linux com o kit (`bash kit/setup.sh`). No PC do Lucas sem isso, rode numa
sessão de nuvem do Claude Code com este repo ("leia orion/CLAUDE.md e assuma o Órion; faça o vídeo X") ou registre
como pedido. Não instale nada no PC dele sem perguntar.

## 4. Gerente
- Com ferramenta de abrir sessão disponível: abra a sessão "Gerente <pasta>" (cwd na raiz do repo) com o brief da
  skill `orion-pipo:gerente-video` + pauta + palavras do Lucas; registre:
  `python3 orion/plugin/scripts/orion.py sessao abrir --pasta <pasta> --id <id da sessão>`.
- Sem ela: rode você mesmo o playbook `orion-pipo:gerente-video`, mantendo cada etapa pesada em agente e guardando
  só caminhos e resumos.
- Lote de vários vídeos: um por vez.

## 5. Devolver ao Lucas (até 4 linhas)
O que saiu (título, pasta), quando vai ao ar e em quais redes, nota do Gemini e veredito do QA, o que não deu.
Se ele pediu para ver o roteiro antes, mostre a 1ª fala, a virada e o final em 5 linhas e espere o OK.
