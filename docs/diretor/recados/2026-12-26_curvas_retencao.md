# Recado para o Órion do PC antigo: curva de retenção de cada vídeo (26/12)

**Para quê:** hoje sabemos quantos ficam no YouTube, mas não em que segundo saem. Com a curva, dá para treinar com o nosso próprio público e achar o que derruba em cada momento. Mais vídeo da base pública já não melhora a conta; medir isto, sim.

Só leitura. Nada é publicado, trocado ou apagado. Faça depois das trocas de 28 a 31/12.

## Passos
1. Veja se o token do YouTube já tem a permissão `yt-analytics.readonly` e se a "YouTube Analytics API" está ligada no mesmo projeto do Google. Se faltar, prepare a autorização e peça ao Lucas o clique. Guarde num token separado, fora do repo. Não mexa no token que publica.
2. Para cada vídeo do canal (shorts e longos), peça:
   - `dimensions=elapsedVideoTimeRatio`, `metrics=audienceWatchRatio,relativeRetentionPerformance`, `filters=video==<id>`, do dia da publicação até hoje. Se a documentação atual tiver `startedWatching`, `stoppedWatching` e `totalSegmentImpressions`, inclua.
   - no total: `views`, `averageViewDuration`, `averageViewPercentage`, `likes`, `shares`, `subscribersGained`.
   - se der, a mesma curva só com quem veio do feed de Shorts (`insightTrafficSourceType==SHORTS`). Se a API não aceitar junto, pule.
3. Grave em `dados/yt_curvas_2026-12-26.json`: `{"<id>": {"pasta": "2026-12-16_C", "titulo": "...", "publicado": "...", "duracao_s": 34.2, "total": {...}, "curva": [[0.01, 1.12, 0.6], ...]}}`. Sem e-mail, sem dado de pessoa.
4. Vídeo com pouca view pode voltar sem curva: deixe `"curva": []` e siga.
5. Commit na main com a autoria do Lucas e push. No fim, diga quantos vídeos vieram com curva.
