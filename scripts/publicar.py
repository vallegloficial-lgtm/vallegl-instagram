#!/usr/bin/env python3
"""Publicador da Valle GL: lê agenda.json e posta no Instagram na hora marcada.

Modos:
  python3 scripts/publicar.py verificar      -> testa o token e mostra a conta (não posta nada)
  python3 scripts/publicar.py agendados      -> posta o que já passou da hora e ainda não foi postado
  python3 scripts/publicar.py agora <id>     -> posta um item da agenda agora (ex.: ter-22-reel)

Variáveis de ambiente (segredos do GitHub): IG_TOKEN e, opcional, IG_USER_ID.
O token nunca é impresso.
"""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSAO = os.environ.get("IG_API_VERSION", "v26.0")
TOKEN = os.environ.get("IG_TOKEN", "").strip()
REPO = os.environ.get("GITHUB_REPOSITORY", "vallegloficial-lgtm/vallegl-instagram")
RAMO = os.environ.get("GITHUB_REF_NAME", "main")
ATRASO_MAX = timedelta(hours=12)  # não posta itens com mais de 12 h de atraso

# Token do login unificado (começa com EAA) usa graph.facebook.com; token do login do Instagram (IG...) usa graph.instagram.com
HOST = "https://graph.instagram.com" if TOKEN.startswith("IG") else "https://graph.facebook.com"


class ErroAPI(Exception):
    pass


def chamar(metodo, caminho, params=None, host=None):
    params = dict(params or {})
    url = f"{host or HOST}/{VERSAO}/{caminho.lstrip('/')}"
    dados = None
    if metodo == "GET":
        if params:
            url += "?" + urllib.parse.urlencode(params)
    else:
        dados = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=dados, method=metodo)
    req.add_header("Authorization", f"Bearer {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        corpo = e.read().decode(errors="replace")
        raise ErroAPI(f"{metodo} {caminho} -> HTTP {e.code}: {corpo.replace(TOKEN, '***') if TOKEN else corpo}")


def id_da_conta():
    """Descobre a conta do Instagram ligada ao token; usa IG_USER_ID só se a descoberta não funcionar."""
    erros = []
    if HOST.endswith("facebook.com"):
        try:
            contas = chamar("GET", "me/assigned_instagram_accounts").get("data", [])
            if contas:
                return contas[0]["id"]
            erros.append("assigned_instagram_accounts veio vazio")
        except ErroAPI as e:
            erros.append(str(e))
    else:
        try:
            return chamar("GET", "me", {"fields": "user_id"})["user_id"]
        except ErroAPI as e:
            erros.append(str(e))
    ig = os.environ.get("IG_USER_ID", "").strip()
    if ig:
        return ig
    raise ErroAPI("Não achei a conta do Instagram ligada ao token: " + " | ".join(erros))


def url_publica(caminho):
    return f"https://raw.githubusercontent.com/{REPO}/{RAMO}/{urllib.parse.quote(caminho)}"


def esperar_pronto(cid, limite=600):
    t0 = time.time()
    while time.time() - t0 < limite:
        st = chamar("GET", cid, {"fields": "status_code,status"})
        cod = st.get("status_code")
        if cod == "FINISHED":
            return
        if cod in ("ERROR", "EXPIRED"):
            raise ErroAPI(f"Contêiner {cid} falhou: {st}")
        time.sleep(8)
    raise ErroAPI(f"Contêiner {cid} não ficou pronto em {limite}s")


def subir_video(ig, arquivo, extra):
    """Cria o contêiner com upload direto (resumable) e envia o arquivo de vídeo."""
    p = {"media_type": extra.pop("media_type"), "upload_type": "resumable", **extra}
    r = chamar("POST", f"{ig}/media", p)
    cid = r["id"]
    corpo = open(os.path.join(RAIZ, arquivo), "rb").read()
    up = r.get("uri") or f"https://rupload.facebook.com/ig-api-upload/{VERSAO}/{cid}"
    req = urllib.request.Request(up, data=corpo, method="POST")
    req.add_header("Authorization", f"OAuth {TOKEN}")
    req.add_header("offset", "0")
    req.add_header("file_size", str(len(corpo)))
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            resp.read()
    except urllib.error.HTTPError as e:
        raise ErroAPI(f"Envio do vídeo falhou: HTTP {e.code}: {e.read().decode(errors='replace')}")
    return cid


def publicar(ig, post):
    tipo, midias, legenda = post["tipo"], post["midias"], post["legenda"]
    if tipo == "REEL":
        cid = subir_video(ig, midias[0], {"media_type": "REELS", "caption": legenda, "share_to_feed": "true"})
    elif tipo == "FOTO":
        cid = chamar("POST", f"{ig}/media", {"image_url": url_publica(midias[0]), "caption": legenda})["id"]
    elif tipo == "CARROSSEL":
        filhos = []
        for m in midias:
            if m.lower().endswith(".mp4"):
                c = subir_video(ig, m, {"media_type": "VIDEO", "is_carousel_item": "true"})
            else:
                c = chamar("POST", f"{ig}/media", {"image_url": url_publica(m), "is_carousel_item": "true"})["id"]
            filhos.append(c)
        for c in filhos:
            esperar_pronto(c)
        cid = chamar("POST", f"{ig}/media", {"media_type": "CAROUSEL",
                                              "children": ",".join(filhos), "caption": legenda})["id"]
    else:
        raise ErroAPI(f"Tipo desconhecido: {tipo}")
    esperar_pronto(cid)
    r = chamar("POST", f"{ig}/media_publish", {"creation_id": cid})
    return r.get("id")


def carregar():
    agenda = json.load(open(os.path.join(RAIZ, "agenda.json"), encoding="utf-8"))
    caminho = os.path.join(RAIZ, "state", "postados.json")
    postados = json.load(open(caminho, encoding="utf-8")) if os.path.exists(caminho) else {}
    return agenda, postados, caminho


def salvar(postados, caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(postados, f, ensure_ascii=False, indent=2)


def main():
    if not TOKEN:
        sys.exit("Falta o segredo IG_TOKEN no repositório.")
    modo = sys.argv[1] if len(sys.argv) > 1 else "agendados"
    if modo == "verificar":
        for host in ("https://graph.facebook.com", "https://graph.instagram.com"):
            for cam, par in (("me", {"fields": "id,name"}), ("me", {"fields": "user_id,username"}),
                             ("me/assigned_instagram_accounts", {}), ("me/accounts", {"fields": "instagram_business_account{id,username}"})):
                try:
                    print("DIAG", host, cam, "->", json.dumps(chamar("GET", cam, par, host=host))[:400])
                except Exception as e:
                    print("DIAG", host, cam, "-> falhou:", str(e)[:300])
    ig = id_da_conta()
    if modo == "verificar":
        conta = chamar("GET", ig, {"fields": "username"})
        lim = chamar("GET", f"{ig}/content_publishing_limit", {"fields": "quota_usage,config"})
        print(f"OK: token funcionando para @{conta.get('username')} (ID {ig}).")
        print(f"Uso de publicação nas últimas 24 h: {lim.get('data', [{}])[0]}")
        return
    agenda, postados, caminho = carregar()
    fuso = ZoneInfo(agenda.get("fuso", "America/Fortaleza"))
    agora = datetime.now(fuso)
    if modo == "agora":
        alvo = [p for p in agenda["posts"] if p["id"] == sys.argv[2]]
        if not alvo:
            sys.exit(f"Item {sys.argv[2]} não está na agenda.")
    else:
        alvo = []
        for p in agenda["posts"]:
            if p["id"] in postados:
                continue
            quando = datetime.strptime(p["quando"], "%Y-%m-%d %H:%M").replace(tzinfo=fuso)
            if quando <= agora:
                if agora - quando > ATRASO_MAX:
                    print(f"Pulado (atraso maior que 12 h): {p['id']}")
                    continue
                alvo.append(p)
    if not alvo:
        print(f"{agora:%d/%m %H:%M}: nada para postar agora.")
        return
    falhou = False
    for p in alvo:
        try:
            mid = publicar(ig, p)
            postados[p["id"]] = {"media_id": mid, "postado_em": datetime.now(fuso).isoformat(timespec="minutes")}
            salvar(postados, caminho)
            print(f"Postado: {p['id']} (media {mid})")
        except ErroAPI as e:
            falhou = True
            print(f"ERRO ao postar {p['id']}: {e}")
    if falhou:
        sys.exit(1)


if __name__ == "__main__":
    main()
