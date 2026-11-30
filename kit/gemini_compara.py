"""Compara 2 vídeos no Gemini (anterior x novo). Uso: python3 kit/gemini_compara.py ANTERIOR.mp4 NOVO.mp4 [prompt] > saida.md"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import gemini as g
a, b = sys.argv[1], sys.argv[2]
p = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(__file__), "..", "docs/sistema/specs/prompt_compara.txt")
prompt = open(p).read() if os.path.exists(p) else p
fa, fb = g.sobe(a), g.sobe(b)
partes = [{"text": "VÍDEO A (anterior):"}, {"file_data": {"mime_type": "video/mp4", "file_uri": fa["uri"]}},
          {"text": "VÍDEO B (novo):"}, {"file_data": {"mime_type": "video/mp4", "file_uri": fb["uri"]}}, {"text": prompt}]
for m in ["gemini-3.6-flash", "gemini-2.5-flash"]:
    try:
        print(g.gerar(m, partes)); sys.stderr.write(f"modelo: {m}\n"); break
    except g.ErroAPI as e:
        sys.stderr.write(f"{m} indisponível ({e.code})\n")
else:
    sys.exit(1)
