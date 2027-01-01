# Ciclo 01 (02/12): diagnóstico do Diretor

Fonte: Metricool (marca 8272438), lido em 02/12 ~10h. Dados por vídeo em dados/ig_fb_2026-12-02.csv.

## Números (18 reels de 25/11 a 01/12)
- Instagram: 11.867 views no total; mediana 212. Curtidas 2,1% das views. Comentários: 1 no total. Compartilhamentos: 7 no total.
- Horário no Instagram: das 19h em diante, 6 de 7 passaram de 1.000 views (mediana 1.297). Às 18h33, 1 de 5 (mediana 163). Antes das 17h, 0 de 6 (mediana 155).
- Pilar no Instagram (mediana): H 1.251, C 212, M 162. Confundido com horário: o H sempre saiu às 21h17; o único C à noite (poeira, 21h13) fez 1.297 e o M do golpe da voz (18h33) fez 1.384.
- Deslizaram nos 3 primeiros segundos: 23 a 31% nos que passaram de 1.000; 42 a 51% nos piores (panetone, Natal do espaço, metade do dobro, asteroide, "Ela é adulta").
- Média vista: H de 60 s segura 14 a 25 s (23 a 41%); C e M de 30 s seguram 9 a 16 s.
- Facebook: ~200 views por reel, 3 a 8 s de média vista, 0 curtidas. Quatro reels de 26/11 e o do amigo secreto ficaram com 0 ou 1 view. O FB não traz público hoje.
- YouTube: o Metricool parou de trazer dados por vídeo depois de 24/11 e a evolução do canal depois de 27/11 (inscritos: 27 em 27/11). Estamos cegos na rede principal desde 26/11. Provável conexão do YouTube no Metricool caída; precisa de reconexão (login do Lucas).
- Nota do Gemini x views no Instagram: correlação -0,42 (n=18). O H da sopa de pedra (Gemini 5,8) foi o mais visto (1.580); o C da vó (8,5) foi o menos visto (126).

## Diagnóstico
1. O canal não está estagnado no conteúdo, está preso no horário e na distribuição: 2 de cada 3 reels morrem em ~150 views. Quase todos os que saem à noite furam para ~1.300.
2. A pergunta que gera comentário nunca chega ao público: no IG/FB ela iria no 1º comentário, que o Buffer grátis não posta (53 pendentes), e no YouTube os 3 posts de hoje saíram com firstCommentText vazio.
3. Os posts de YouTube de 02/12 saíram com isAiGeneratedContent: true no Metricool, contra o GUARDRAILS §2 ("Não" para 2D). Corrigir antes das 12h07 precisa de updateScheduledPost.
4. O dinheiro de tokens (1,7 a 2,0 M por dia) vai para polimento visual que a nota do Gemini mede, e essa nota não prevê alcance. Gancho, horário, tema reconhecível (bicho, golpe, prédio, família) é o que se vê nos números.
5. Falha do Facebook em 01/12 (C da vó, 12h07): o Buffer devolveu "Facebook was unable to process the media" para a URL raw do upload.mp4. O mesmo arquivo saiu no Instagram no mesmo minuto, então a URL estava no ar. Causa provável: o upload.mp4 dessa pasta foi refeito na correção (lição de 01/12: saiu 1080p 80 MB e depois voltou a 720p) e o Facebook pegou o arquivo pesado ou em troca; hoje ele tem 3,6 MB. Foi 1 falha em 22 posts no FB pelo Buffer. Prevenção: não regravar upload.mp4 de pasta já agendada; se precisar, reagendar.

## O que mudou neste ciclo (no git)
- E1: grade de horários toda à noite (kit/guardrails.py SLOTS e 03_CICLO). Julgar em 06/12.
- E2: kit/buffer.py põe a pergunta na 2ª linha da legenda. G5 ganhou a checagem pós-agendamento (IA = Não, 1º comentário preenchido, pergunta na 2ª linha).
- Lição no caderno do Diretor.

## YouTube (lido no YouTube Studio, 02/12 10h40, Chrome pessoal)
- 28 dias (04/11 a 01/12): 27,8 mil views, 13,4 mil engajadas, 452 curtidas (1,6%), +43 inscritos (43 no total), 91,8 h assistidas.
- 50% ficam e 50% deslizam para o próximo. 97% das views vêm do feed de Shorts.
- Cada short fica entre 964 e 1.383 views (mediana ~1.200), sem diferença por horário ou pilar; só o ossinho do Natal fez 1.810.
- Leitura: o YouTube entrega o lote de teste (~1,1 mil) e para. O gargalo é o deslize nos primeiros segundos, não o horário. O E1 (grade da noite) é pelo Instagram; no YouTube, o que move é o gancho.
- Comentários: ~1 por vídeo, quase todos devem ser o comentário fixado da própria Pipo.
