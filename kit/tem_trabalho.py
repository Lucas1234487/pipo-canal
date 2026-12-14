"""Triagem barata da vigia (Órion de Vídeo, 28/11): "há algo a fazer?" sem gastar modelo.

Uso: python3 kit/tem_trabalho.py <pasta da branch fila> [--agora 2026-11-28T20:23] [--json]
Saída 0 = nada a fazer (a vigia só coleta métricas e encerra); 10 = há trabalho (lista no stdout).

Olha:
- pilares (M, H, C) de hoje cujo horário (guardrails.SLOTS) ainda não passou e que não têm pasta na fila;
- pastas de hoje e de amanhã sem agendado.json completo (youtube + meta_ig_fb);
- trava de produção ativa (< 5 h): se ativa, não manda produzir;
- comentários pendentes (feito=false), que só importam se o Chrome do Lucas responder;
- RETRY (pedido do Lucas, 05/12): toda rede que falhou fica em agendado.json["falhas"] ({"rede","erro","em"}).
  Nada fica travado: no dia seguinte à falha (e em todo dia depois, até sair) a vigia reagenda essa rede
  como VÍDEO EXTRA no horário de retry, 2 h antes do 1º slot do dia (slot_retry), pelo caminho seguinte da
  cadeia. Ao agendar, grava "retry": {"rede","horario","via","id"} na falha; quando sair, "publicado": true.
"""
import json, os, sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guardrails import SLOTS, PILARES, slots_do_dia  # noqa: E402  (07/12: grade nova + teste de horário)

# PILARES vem do guardrails (07/12: "MCH", a ordem dos slots do dia: M 20h, C 21h, H 22h; no braço TARDE 15h/17h/18h)
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def agendado_ok(p):
    try:
        a = json.load(open(os.path.join(p, "agendado.json"), encoding="utf-8"))
    except Exception:
        return False
    ig = a.get("meta_ig_fb") or a.get("ig_fb") or ({"ids": {k: a[k] for k in ("ig", "fb") if a.get(k)}} if (a.get("ig") or a.get("fb")) else None)   # 14/12: aceita as chaves ig/fb (auditoria 3)
    # 12/12 (Lucas: "não precisa pausar o experimento e pode colocar as músicas"): E-MUSICA ATIVO. IG/FB marcado
    # "publicado": false com motivo de janela/Chrome é trabalho da janela das 12h (áudio em alta pelo Meta Business Suite),
    # não da nuvem: conta como encaminhado. Sem motivo nenhum, volta para a fila de agendamento.
    if isinstance(ig, dict) and ig.get("publicado") is False and not ig.get("ids"):
        m = str(ig.get("motivo", "")).lower()
        if not ("chrome" in m or "janela" in m or "e-musica" in m):
            return False
    return bool(a.get("youtube")) and bool(ig)


def slot_retry(dia):
    """Horário do vídeo extra de retry: 2 h antes do 1º slot do dia (mais cedo que a grade normal)."""
    hh, mm = map(int, min(slots_do_dia(dia)).split(":"))
    return datetime(dia.year, dia.month, dia.day, hh, mm) - timedelta(hours=2)


def retries_pendentes(fila, agora):
    """Falhas sem retry agendado para depois de agora (inclui retry que já passou e não foi confirmado)."""
    out = []
    for nome in sorted(os.listdir(fila)) if os.path.isdir(fila) else []:
        try:
            a = json.load(open(os.path.join(fila, nome, "agendado.json"), encoding="utf-8"))
        except Exception:
            continue
        for f in a.get("falhas", []):
            if f.get("publicado"):
                continue
            r = f.get("retry") or {}
            try:
                futuro = datetime.fromisoformat(r["horario"]).replace(tzinfo=None) > agora
            except Exception:
                futuro = False
            if not futuro:
                dia = agora.date() if slot_retry(agora.date()) - agora > timedelta(minutes=30) else agora.date() + timedelta(days=1)
                out.append({"pasta": nome, "rede": f.get("rede"), "erro": f.get("erro", ""),
                            "horario": slot_retry(dia).isoformat(timespec="minutes") + "-03:00"})
    return out


def triagem(fila, agora):
    out = {"agora": agora.isoformat(timespec="minutes"), "produzir": [], "agendar": [], "trava_ativa": False,
           "comentarios_pendentes": 0, "retentar": []}
    tv = os.path.join(fila, "_trava_producao.json")
    if os.path.exists(tv):
        try:
            ini = datetime.fromisoformat(json.load(open(tv, encoding="utf-8"))["inicio"]).replace(tzinfo=None)
            out["trava_ativa"] = agora - ini < timedelta(hours=5)
        except Exception:
            out["trava_ativa"] = True  # trava ilegível: falha fechada (não produz)
    pastas = set(os.listdir(fila)) if os.path.isdir(fila) else set()
    hoje = agora.date()
    for dia in (hoje, hoje + timedelta(days=1)):
        for i, pil in enumerate(PILARES):
            nome = f"{dia.isoformat()}_{pil}"
            hh, mm = map(int, slots_do_dia(dia)[i].split(":"))
            slot = datetime(dia.year, dia.month, dia.day, hh, mm)
            if nome in pastas:
                if not agendado_ok(os.path.join(fila, nome)) and slot > agora:
                    out["agendar"].append(nome)
            elif dia == hoje and slot - agora > timedelta(hours=2) and not out["trava_ativa"]:
                out["produzir"].append(nome)  # só se ainda dá tempo (2 h de folga); amanhã é da madrugada
    out["retentar"] = retries_pendentes(fila, agora)
    try:
        L = json.load(open(os.path.join(RAIZ, "docs", "diretor", "redes", "comentarios_pendentes.json"), encoding="utf-8"))
        out["comentarios_pendentes"] = sum(1 for x in L if not x.get("feito"))
    except Exception:
        pass
    return out


if __name__ == "__main__":
    from zoneinfo import ZoneInfo
    v = sys.argv[sys.argv.index("--agora") + 1] if "--agora" in sys.argv else None
    a = [x for x in sys.argv[1:] if not x.startswith("--") and x != v]
    agora = datetime.now(ZoneInfo("America/Sao_Paulo")).replace(tzinfo=None)  # horário do canal, não do servidor
    if "--agora" in sys.argv:
        agora = datetime.fromisoformat(sys.argv[sys.argv.index("--agora") + 1])
    r = triagem(a[0] if a else "fila", agora)
    print(json.dumps(r, ensure_ascii=False) if "--json" in sys.argv else
          f"produzir: {r['produzir'] or '-'} | agendar: {r['agendar'] or '-'} | trava: {r['trava_ativa']} | retentar: {[(x['pasta'], x['rede'], x['horario']) for x in r['retentar']] or '-'} | comentários: {r['comentarios_pendentes']}")
    sys.exit(10 if (r["produzir"] or r["agendar"] or r["retentar"]) else 0)
