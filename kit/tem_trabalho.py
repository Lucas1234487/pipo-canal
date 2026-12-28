"""Triagem barata da vigia (Órion de Vídeo, 28/11): "há algo a fazer?" sem gastar modelo.

Uso: python3 kit/tem_trabalho.py <pasta da branch fila> [--agora 2026-11-28T20:23] [--json]
Saída 0 = nada a fazer (a vigia só coleta métricas e encerra); 10 = há trabalho (lista no stdout).

Olha:
- pilares (M, H, C) de hoje cujo horário (guardrails.SLOTS) ainda não passou e que não têm pasta na fila;
- pastas de hoje e de amanhã sem agendado.json completo (youtube + meta_ig_fb);
- trava de produção ativa (< 5 h, início lido em UTC e convertido para Brasília; ativa=false não conta): se ativa, não manda produzir;
- a partir das 13:30 (produção diária) o DIA SEGUINTE entra em `produzir` (D+1); antes disso, só o resgate de hoje;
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
    # 18/12 (Lucas, ordem API > Buffer > Chrome): motivo "api" (IG esperando o meta_publicar.py do Órion local) também conta.
    if isinstance(ig, dict) and ig.get("publicado") is False and not ig.get("ids"):
        m = str(ig.get("motivo", "")).lower()
        if not ("chrome" in m or "janela" in m or "e-musica" in m or "api" in m):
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


HORA_PRODUCAO_MIN = 13 * 60 + 30     # a produção diária roda às 13:30 (Brasília) e faz o dia seguinte (D+1)
TRAVAS = ("_trava_producao.json", "_trava_extra.json")   # a da vigia é dela mesma: não bloqueia a triagem
TRAVA_HORAS = 5


def inicio_local(txt):
    """'inicio' da trava em horário de Brasília SEM fuso (como o `agora` da triagem). B1 (15/12): as travas gravam UTC
    ('...Z' ou '+00:00'); antes o código só tirava o fuso e a trava ficava 3 h adiantada. Sem fuso no texto = já é Brasília."""
    from zoneinfo import ZoneInfo
    dt = datetime.fromisoformat(str(txt).replace("Z", "+00:00"))
    if dt.tzinfo is not None:
        dt = dt.astimezone(ZoneInfo("America/Sao_Paulo"))
    return dt.replace(tzinfo=None)


def trava_ativa(fila, agora):
    """True se alguma trava de produção tem ativa != false e início há menos de 5 h. Trava ilegível: falha fechada."""
    for nome in TRAVAS:
        tv = os.path.join(fila, nome)
        if not os.path.exists(tv):
            continue
        try:
            t = json.load(open(tv, encoding="utf-8"))
            if t.get("ativa") is False:
                continue
            if agora - inicio_local(t["inicio"]) < timedelta(hours=TRAVA_HORAS):
                return True
        except Exception:
            return True
    return False


def nao_publicado(p):
    """L013 (16/12, Lucas): vídeo que devia estar no ar e não está NUNCA é 'nada pendente'. Devolve as redes paradas:
    YouTube sem id (ex.: pendente_api) e IG/FB com publicado=false sem ids."""
    try:
        a = json.load(open(os.path.join(p, "agendado.json"), encoding="utf-8"))
    except Exception:
        return []
    redes = []
    yt = a.get("youtube")
    # 18/12: publicado à mão pelo Buffer web (sem id da API) vem com "publicado": true; conta como no ar.
    # 28/12: "status": "não publicar" é decisão explícita do Lucas (versão do teste, reprise): não é vídeo parado.
    if isinstance(yt, dict) and not yt.get("id") and yt.get("publicado") is not True and not str(yt.get("status", "")).lower().startswith(("não publicar", "nao publicar")):
        redes.append("youtube")
    ig = a.get("meta_ig_fb") or a.get("ig_fb")
    # 18/12: com o FB pelo Buffer e o IG pela API, ter só um dos dois não basta; o IG sem id continua parado.
    if isinstance(ig, dict) and ig.get("publicado") is False and not (ig.get("ids") or (ig.get("instagram") and ig.get("facebook"))):
        redes.append("ig_fb")
    return redes


def triagem(fila, agora):
    out = {"agora": agora.isoformat(timespec="minutes"), "produzir": [], "agendar": [], "trava_ativa": False,
           "comentarios_pendentes": 0, "retentar": [], "publicar": []}
    pastas0 = sorted(os.listdir(fila)) if os.path.isdir(fila) else []
    # E5 (17/12): olha 7 dias para trás (não só ontem e hoje); pasta de 2 dias ou mais atrás ainda parada = "atrasado_24h"
    # (a janela das 12h não alcançou; o vigia avisa o Lucas em vez de dar "nada pendente").
    for k in range(7, -1, -1):
        d = agora.date() - timedelta(days=k)
        for nome in pastas0:
            if nome.startswith(d.isoformat()):
                redes = nao_publicado(os.path.join(fila, nome))
                if redes:
                    out["publicar"].append({"pasta": nome, "redes": redes, "atrasado_24h": k >= 2})
    out["trava_ativa"] = trava_ativa(fila, agora)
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
                out["produzir"].append(nome)  # resgate de HOJE: só se ainda dá tempo (2 h de folga)
            elif dia > hoje and agora.hour * 60 + agora.minute >= HORA_PRODUCAO_MIN and not out["trava_ativa"]:
                out["produzir"].append(nome)  # B1 (15/12): a produção das 13:30 faz o DIA SEGUINTE (D+1); a 2ª tentativa é às 19:50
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
          f"produzir: {r['produzir'] or '-'} | agendar: {r['agendar'] or '-'} | trava: {r['trava_ativa']} | retentar: {[(x['pasta'], x['rede'], x['horario']) for x in r['retentar']] or '-'} | comentários: {r['comentarios_pendentes']} | NÃO PUBLICADO (avisar o Lucas): {[(x['pasta'], x['redes'], 'ATRASADO >24h' if x.get('atrasado_24h') else 'hoje/ontem') for x in r['publicar']] or '-'}")
    if "--json" not in sys.argv:
        try:      # 27/12 (Lucas: nenhum dia vazio, em rede nenhuma). A vigia só avisa; não cria vídeo para tapar buraco
            import calendario
            calendario.FILA = os.path.abspath(a[0] if a else "fila"); b = calendario.buracos(5)
            print("CALENDÁRIO, próximos 5 dias (piso de 2 por rede): " + ("BURACO em " + "; ".join(b) + ". Diga ao Lucas em 1 linha; não crie vídeo." if b else "sem buraco"))
        except Exception as e:
            print("CALENDÁRIO: não consegui ler:", e)
    sys.exit(10 if (r["produzir"] or r["agendar"] or r["retentar"] or r["publicar"]) else 0)
