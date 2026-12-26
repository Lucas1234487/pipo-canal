# Como refazer (short do dentista, 08/01)
voz.py -> som.py -> monta.py -> gera_meta.py. Temporários em /tmp/r08.
- palco.py: carroça, plateia, banda, cadeira, juiz. filme.py: tempos das cenas (batem com a voz; mudou a voz, confira os tempos).
- Versão de envio: o áudio passa por um limitador (`alimiter=limit=0.80`) em 128k, senão o AAC estoura o pico.
