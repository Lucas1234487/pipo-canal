# Handover 0035 (07/12, Órion): TTS corrigido, produzir 08/12
- O handover 0034 concluiu que o edge-tts está bloqueado na nuvem. Não está: a nuvem exige o proxy (HTTPS_PROXY), e o teste do 0034 chamou o edge_tts SEM proxy. kit/faixa_en.py e kit/faixa_pt.py já passavam o proxy (por isso as faixas EN de 05-06/12 saíram na nuvem); kit/tts.py agora também passa (commit 41551f5).
- Teste certo: python3 kit/tts.py WORK (ou edge_tts.Communicate(..., proxy=os.environ["HTTPS_PROXY"])). Se AINDA falhar com o proxy, aí sim pare e avise o Lucas.
- Tarefa desta rodada: produzir os 3 shorts de 08/12 em inglês (o banner EN já está em fila/social/banner_en.png).
- 07/12 ficou sem vídeo novo (a rodada das 03:37 parou no limite de 5 h).
