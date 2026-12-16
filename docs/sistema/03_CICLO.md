# 03. Ciclo: o que acontece todo dia e toda semana

OBRIGATÓRIO em toda sessão que produz ou agenda (26/11): (1) gravar fila/_trava_producao.json ao começar a produzir e apagar ao terminar; (2) rodar python3 kit/guardrails.py <pasta> antes de agendar em qualquer rede (saída 1 = não agenda); (3) se um caminho de publicação falhar, seguir a cadeia de fallback do 05_CONTINUIDADE.md; (4) decisão drástica vai para docs/diretor/DECISOES_LUCAS.md e o dia segue; (5) registrar cada vídeo em dados/ (python3 kit/dados.py video <pasta> e, ao agendar, kit/dados.py post) e preencher no meta.json: aposta, tema, emocao, reconhecivel, estilo_animacao, versao_pipo, musica, meme, erro_proposital (07_DADOS); (6) roteiro só é aprovado com as 5 perguntas do 06_CRESCIMENTO.

Redes sociais (Instagram, Facebook, perfis, stories, memes, interação): o Diretor também é dono, ver specs/G7_redes.md. Toda produção diária, além dos 3 vídeos, faz os stories do dia e cuida do arquivo; a sessão semanal revisa perfis e posts de meme.

## 0a. Desde 30/11: docs/sistema/08_HISTORIAS_E_VISUAL.md (H = história inspirada, regras visuais, publicar abaixo do QA) e docs/diretor/ESCADA_DE_MELHORIA.md (cada vídeo melhor que o anterior) valem para todos.

## 0. Modo enxuto e guardas (Órion de Vídeo, 28/11; vale sobre o resto deste arquivo)
- Posse: `python3 kit/estado.py fila` e ler só docs/diretor/ESTADO.md + o que o prompt da tarefa mandar. O resto, sob demanda.
- Por vídeo: o Diretor escreve o roteiro; 1 produtor (Sonnet) faz cenas, som, render, montagem; QA-Gemini sempre; QA-Claude (Sonnet, agente novo) sempre por enquanto: em 26 e 27/11 ele pegou problema real em 3 dos últimos 5 vídeos (25/11 H, 26/11 M, 27/11 C), com o Gemini dando 7,4 a 8,8. Todo achado do QA-Claude que repetir 2x vira checagem em script (qa_check/guardrails) e, quando as classes de erro estiverem cobertas, ele passa a rodar só por gatilho (`guardrails.gatilhos_qa`).
- Guardas de falha fechada: `kit/buffer.py agendar --video` exige `--pasta` e guardrails.py = 0; "QA-Claude dispensado: motivo" só passa sem gatilho.
- Vigia: `python3 kit/tem_trabalho.py fila` primeiro; saída 0 = só métricas e encerra.
- Abertura A2 (desde 03/12, E3): a 1ª fala e o quadro 0 seguem specs/G2 "ABERTURA A2"; `python3 kit/gancho.py <WORK>` antes do produtor e antes do render, sem FALHA.
- Fecho da Pipo (desde 05/12, pedido do Lucas): vídeo sem loop termina com a Pipo no tema pedindo para seguir/curtir, variando a cada episódio (specs/G2 "FECHO DA PIPO"); `kit/gancho.py` cobra.
- C e M curtos em loop (desde 03/12, E4): até 62 palavras de fala, a última frase emenda na primeira; o `kit/gancho.py` cobra.
- Testes: `python3 kit/testes/test_guardas.py`.

## 1. Produção diária (tarefa agendada na nuvem, às 13:30 de Brasília desde 15/12, faz o DIA SEGUINTE; 2ª tentativa às 19:50; sem o Lucas)
**Nunca declarar bloqueio por validação própria (Lucas, 07/12):** use o mesmo caminho que já funcionou (os scripts do kit, ex.: `kit/tts.py`, que sai pelo proxy da nuvem); se falhar, tente o caminho anterior e ajuste; só pare depois de 2 tentativas reais, com o erro exato no handover e na mensagem ao Lucas.

Uma sessão do Diretor produz os 3 vídeos do dia seguinte, um por pilar (decisão do Lucas, 24/11):
- M = assunto do momento (data, tendência, notícia leve da semana: Black Friday, Natal, volta às aulas), 18 a 26 s em loop desde 03/12 (E4, specs/G2 "CURTO EM LOOP");
- H = história que já funciona (terror de regras, lenda, clássico, mitologia, mistério real, mundo com regra, releitura), tirada do banco (docs/sistema/09_BANCO_DE_PAUTAS.md), 45 a 65 s;
- C = conhecimento do banco ("e se", filme x verdade, mito no dia a dia, corpo no limite, mistério resolvido, paradoxo; cotidiano no máximo 1 a cada 3), 18 a 26 s em loop desde 03/12 (E4), acaba na resposta e emenda no começo.
A Pipo faz pontas e estoura em todos. Um 4º vídeo (Pipo protagonista) só depois de 5 dias seguidos em que os 3 passaram no piso sem correção manual (ver BASE 24/11).
HIERARQUIA (obrigatória, BRIEFING_v3): Diretor -> 1 Gerente de Produção por vídeo -> O1 Roteiro e Fala, O2 Cenário, O3 Sonoplastia, O4 Montagem -> QA-Claude (agente novo) + QA-Gemini -> agendamento automático (o Lucas só veta: pasta com segurar.json não é agendada).
1. Posse rápida: 00_LEIA_PRIMEIRO, GUARDRAILS, último handover, PAUTAS.md.
2. G1 Pesquisa (modo diário, de preferência só Gemini): 5 pautas pontuadas para o dia, cada uma com destinatário ("manda pro grupo da firma"), gancho de quadro 1 e pergunta final com lado. Respeita a fila de PAUTAS.md e o calendário (datas dos próximos 7 dias).
3. Diretor escolhe 3 pautas: M da trilha de atualidade (G1); H e C do banco (seção "Pauta" do ESTADO, filtro de atenção >= 7/10, 09_BANCO_DE_PAUTAS.md), em até 5 linhas de justificativa. Antes, olha a branch `fila`: se o pilar do dia já tem pasta pronta (ex.: produzida numa sessão com o Lucas), não produz esse pilar de novo; usa o tempo para melhorar o motor ou a reserva.
4. G2 Roteiro: roteiro.json + cenas.json + fatos.md de cada vídeo. Diretor lê os 3 roteiros (texto puro) e aprova ou manda 1 correção.
5. G3 Produção: narração, render 2D, compose, qa_check, versão de upload (720p, até 3,8 MB), metadados (título até 50 caracteres com palavra-chave no começo, descrição de 2 a 4 frases, 3 a 5 hashtags com #PipoPop, comentário fixado).
6. G4 Avaliação (PORTÃO OBRIGATÓRIO, pedido do Lucas): Gemini assiste a cada MP4 com som (5 perfis, fatos, continuidade, som) e faz uma 2ª passada só de pronúncia. Relatório em WORK/avaliacao_gemini.md. Sem relatório do Gemini o vídeo NÃO vai para a fila agendável: vai para fila/pendente_gemini/ e a sessão de publicação roda o G4 antes de agendar. kit/gemini.py já tenta de novo em queda de rede e troca de modelo em 429.
7. Diretor aplica o piso (GUARDRAILS seção 3): publica, corrige uma vez ou usa a reserva.
8. Os aprovados vão para a fila de publicação: branch git `fila` (pasta AAAA-MM-DD_M, _H e _C, com o MP4 de upload e meta.json), com push.
9. Handover curto do dia (o que saiu, notas, 1 lição) e push. Fim.

## 2. Vídeo de reserva
Manter sempre 2 vídeos evergreen prontos na branch `fila` (pasta reserva/). Se um dia der errado, publica a reserva e produz uma nova no dia seguinte.

## 3. Publicação em lote (decisão do Lucas: agendar em lote quando o PC estiver ligado)
Uma tarefa agendada que exige o PC pessoal do Lucas (Claude in Chrome no Chrome pessoal, nunca o da EMS) roda todo dia de manhã, e o Lucas também pode pedir "publica a fila" a qualquer hora.
1. Puxa a branch `fila`, pega tudo que ainda não foi agendado.
2. G5 sobe cada vídeo no YouTube Studio com o AGENDAMENTO do próprio Studio nos horários da tabela abaixo, preenche título, descrição, "não é para crianças", vídeo relacionado e declaração de IA (GUARDRAILS seção 2), e registra o link.
3. O comentário fixado é postado depois que o vídeo vai ao ar (próxima sessão com o PC ligado), junto com a rodada de comentários (curtir, responder, ocultar spam).
4. Se o PC estiver desligado, nada se perde: a fila acumula e a próxima sessão agenda os atrasados nos próximos horários livres.
Horários (07/12, decisão do Lucas: o canal nasce em inglês para os EUA; Brasília; código em `kit/guardrails.py` SLOTS/slots_do_dia):
| Vídeo | Todos os dias (braço NOITE) | Braço TARDE do teste |
|---|---|---|
| Short M | 20h00 | 15h00 |
| Short C | 21h00 | 17h00 |
| Short H | 22h00 | 18h00 |
| Longo | terça 11h00 (original do C), sexta 13h00 (original do H), domingo 11h00 (compilado) | (longos não entram no teste) |
Teste de horário: 14 dias a partir de 08/12/2026; dia PAR do mês = NOITE, dia ÍMPAR = TARDE. Grave o braço no meta.json (`"braco_horario": "noite"|"tarde"`); o guardrails avisa se o horário ou o braço não batem com o dia. A partir de 14/03/2027 (horário de verão dos EUA) tudo 1 h mais cedo (o código já faz). IG/FB recebem a versão PT sempre no horário do Brasil à noite (M 20h00, C 21h00, H 22h00), também nos dias do braço TARDE (`guardrails.slot_ig_fb`, meta `horario_ig_fb`).
(A grade de 26/11, de volta em 05/12 — seg-qui 12h07/18h33/21h17, sex 11h37/17h04/20h43, sáb 10h41/15h52/19h06, dom 11h13/15h38/19h09 — foi encerrada em 07/12. Retry de rede que falhou: 2 h antes do 1º horário do dia, ver 05_CONTINUIDADE.)
Ordem (07/12): M no 1º horário, C no 2º, H no 3º. Antes de agendar, a sessão confere que avaliacao_gemini.md existe e não tem erro grave; se faltar, roda o G4 ali mesmo.
Instagram (@pipo.pop88): mesmo vídeo, 15 a 45 min depois, quando o login no Chrome pessoal estiver ativo. Se não estiver, deixa a aba de login aberta e segue.

## 4. Métricas
- Diário (na sessão de publicação, 5 min): G6 lê no Studio os vídeos de 24 h e 7 dias e atualiza PLACAR.md.
- Semanal (domingo à noite): G6 completo (o que os 2 melhores têm em comum e os 2 piores não têm; projeção dos marcos de monetização) e propostas de série a partir dos mais engajados.

## 5. Pesquisa semanal (domingo à noite)
G1 completo: tendências e formatos da semana, datas das próximas 4 semanas, 3 concorrentes ganhando agora e por quê, e reabastece PAUTAS.md com 14 pautas novas. Usa Gemini com busca para o volume; o Claude filtra e pontua.

## 6. Melhoria contínua
Toda segunda, o Diretor escolhe 1 mudança para a semana (uma só), baseada no placar, e escreve na BASE com data. Exemplos: trocar a voz, mudar a duração, testar um formato fixo novo.
