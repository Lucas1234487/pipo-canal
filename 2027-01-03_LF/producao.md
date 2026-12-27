# Como refazer e como retomar (2027-01-03_LF)

## Ordem
roteiro_fonte.py -> gera_roteiro.py -> voz.py e voz_en.py -> tempos.py -> cap0 a cap8 (cada um importa o anterior) -> monta.py e monta.py FB -> som_longo.py pt|fb|en -> junta.sh -> gera_meta_longo.py -> capas.py.
- Ver qualquer trecho antes: `python3 cap8.py folha saida.jpg 12 45 300` (segundos).
- Retomar: monta.py pula os pedaços que já estão em /tmp/pf/lp. Para refazer um, apague o arquivo dele.
- **Cuidado:** cada quadroN só vale da vaga N-1 já aberta até a vaga N. Quem junta tudo é o quadro8. Em 27/12 o primeiro render saiu com as vagas 1 a 5 vazias porque o quadro8 chamava só o quadro7. Antes de renderizar, sempre uma folha com um quadro a cada 8 segundos do vídeo inteiro.
- SEM_LEG=1 tira a legenda queimada (para os cortes em pé).
- Facebook: o final sem "curte" sai com FB=1 (só o último pedaço muda).
