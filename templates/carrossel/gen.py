import base64, os, json
D = "/home/claude/car2"
PL = "/home/claude/plaq_fix/final"
def b64(p, mime="image/png"):
    return f"data:{mime};base64," + base64.b64encode(open(p, "rb").read()).decode()
IMG = {k: b64(f"{PL}/Plaquinha_{k}.png") for k in ["google", "pix", "wifi", "whatsapp", "instagram"]}
LOGO = open('/home/claude/logo/vgl_b64.txt').read().strip()

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'Inter'}
.dark{background:#0A0A0B;color:#fff}
.dark:before{content:"";position:absolute;inset:0;background:radial-gradient(900px 700px at 50% 102%,rgba(255,209,0,.16),transparent 65%),radial-gradient(700px 500px at 100% 0%,rgba(255,255,255,.05),transparent 60%)}
.beige{background:#ECE6DA;color:#111}
.beige:before{content:"";position:absolute;inset:0;background:radial-gradient(900px 700px at 50% 100%,rgba(255,255,255,.55),transparent 65%)}
.yel{background:#FFD100;color:#111}
.grain{position:absolute;inset:0;opacity:.06;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");pointer-events:none}
.hd{position:absolute;left:72px;right:72px;top:58px;display:flex;align-items:center;justify-content:space-between;z-index:5}
.brand{display:flex;align-items:center;gap:16px;font-family:'Inter Display';font-weight:700;font-size:24px;letter-spacing:.04em}
.brand img{height:30px}
.beige .brand img,.yel .brand img{filter:brightness(0)}
.pg{font-family:'Inter Display';font-weight:600;font-size:24px;padding:10px 20px;border-radius:999px;background:rgba(255,255,255,.08)}
.beige .pg,.yel .pg{background:rgba(0,0,0,.07)}
.ft{position:absolute;left:72px;right:72px;bottom:54px;display:flex;justify-content:space-between;font-family:'Inter Display';font-weight:600;font-size:24px;opacity:.55;z-index:5}
.tag{display:inline-block;font-family:'Inter Display';font-weight:800;font-size:22px;letter-spacing:.14em;padding:12px 22px;border-radius:10px;background:#FFD100;color:#111;text-transform:uppercase}
.dark .tag.ghost{background:rgba(255,209,0,.12);color:#FFD100;border:1.5px solid rgba(255,209,0,.45)}
.lab{font-family:'Inter Display';font-weight:800;font-size:24px;letter-spacing:.2em;text-transform:uppercase;color:#FFD100}
.beige .lab{color:#8A6A00}
.h{font-family:'Inter Display';font-weight:900;letter-spacing:-.05em;line-height:.94}
.h.up{text-transform:uppercase}
.dark .a{color:#FFD100}
.beige .a,.yel .a{color:#111;background:linear-gradient(transparent 52%,#FFD100 52%,#FFD100 90%,transparent 90%);padding:0 .06em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.beige .mk{background:linear-gradient(transparent 58%,#FFD100 58%,#FFD100 92%,transparent 92%)}
.sub{font-family:'Inter';font-weight:500;font-size:36px;line-height:1.25;letter-spacing:-.01em}
.dark .sub{color:#BDBDBD}.beige .sub{color:#3B3B3B}
.sub b{font-weight:800}.dark .sub b{color:#fff}
.blk{position:absolute;left:72px;right:72px;text-align:center}
.c{display:flex;flex-direction:column;align-items:center;gap:26px}
/* stage + plaque */
.stage{position:absolute;left:0;right:0;bottom:90px;height:640px}
.floor{position:absolute;left:-10%;right:-10%;bottom:0;height:300px;background:linear-gradient(180deg,rgba(255,255,255,.04),rgba(255,255,255,0));transform:perspective(600px) rotateX(55deg);transform-origin:50% 100%}
.beige .floor{background:linear-gradient(180deg,rgba(0,0,0,.06),rgba(0,0,0,0))}
.spot{position:absolute;left:50%;width:900px;height:560px;margin-left:-450px;bottom:40px;background:radial-gradient(closest-side,rgba(255,209,0,.30),rgba(255,209,0,0));filter:blur(10px)}
.beige .spot{background:radial-gradient(closest-side,rgba(255,255,255,.9),rgba(255,255,255,0))}
.pq{position:absolute;transform-style:preserve-3d}
.pq img{display:block;width:100%;height:100%;border-radius:22px;-webkit-box-reflect:below 6px linear-gradient(transparent 72%,rgba(255,255,255,.22));filter:drop-shadow(0 40px 50px rgba(0,0,0,.55))}
.beige .pq img{-webkit-box-reflect:below 6px linear-gradient(transparent 75%,rgba(255,255,255,.35));filter:drop-shadow(0 34px 40px rgba(60,40,0,.28))}
.pq:after{content:"";position:absolute;left:8%;right:8%;bottom:-18px;height:30px;border-radius:50%;background:rgba(0,0,0,.55);filter:blur(16px);z-index:-1}
/* phone */
.ph{position:absolute;width:360px;height:740px;border-radius:64px;background:linear-gradient(145deg,#3b3b3f,#141416 42%,#2b2b2e);padding:12px;box-shadow:0 60px 110px rgba(0,0,0,.55),0 0 0 1.5px rgba(255,255,255,.14) inset}
.ph .sc{position:relative;width:100%;height:100%;border-radius:53px;overflow:hidden;background:#fff;color:#111;font-family:'Inter'}
.ph .isl{position:absolute;left:50%;top:16px;width:112px;height:32px;margin-left:-56px;border-radius:18px;background:#000;z-index:5}
.ph .gl{position:absolute;inset:0;background:linear-gradient(120deg,rgba(255,255,255,.16),rgba(255,255,255,0) 40%);pointer-events:none;z-index:6}
.ring{position:absolute;border-radius:50%;border:5px solid #FFD100}
.card{border-radius:28px;background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.16);box-shadow:0 30px 60px rgba(0,0,0,.4)}
.beige .card{background:#fff;border-color:rgba(0,0,0,.06);box-shadow:0 24px 50px rgba(80,60,0,.14)}
.pill{display:inline-flex;align-items:center;gap:14px;padding:22px 40px;border-radius:999px;background:#FFD100;color:#111;font-family:'Inter Display';font-weight:900;font-size:40px;letter-spacing:-.02em}
"""

def head(n, tot, theme):
    return f"""<div class="hd"><div class="brand"><img src="{LOGO}">VALE NFC</div><div class="pg">{n:02d}/{tot:02d}</div></div>"""
def foot(left, right="arraste →"):
    return f"""<div class="ft"><span>{left}</span><span>{right}</span></div>"""

def plaque(k, x, y, w, ry=-18, rz=0, extra=""):
    h = w * 1696 / 1096
    return f"""<div class="pq" style="left:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px;transform:perspective(1600px) rotateY({ry}deg) rotateZ({rz}deg) {extra}"><img src="{IMG[k]}"></div>"""

def phone(x, y, screen, rot=0, scale=1.0, ry=0):
    return f"""<div class="ph" style="left:{x}px;top:{y}px;transform:perspective(1600px) rotateY({ry}deg) rotate({rot}deg) scale({scale})"><div class="sc">{screen}</div><div class="isl"></div><div class="gl"></div></div>"""

STAR = "&#9733;"
def scr_review(filled=5, btn=True):
    stars = "".join(f'<span style="color:{"#FFC400" if i < filled else "#DDD8CB"}">{STAR}</span>' for i in range(5))
    return f"""<div style="padding:92px 28px 0;text-align:center">
<div style="width:96px;height:96px;border-radius:26px;background:#FFD100;margin:0 auto 18px;display:flex;align-items:center;justify-content:center"><svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10l1.5-5h13L20 10M4 10v9h16v-9M4 10h16M9 19v-5h6v5"/></svg></div>
<div style="font-weight:800;font-size:32px;letter-spacing:-.03em">Seu Negócio</div>
<div style="font-weight:500;font-size:19px;color:#7a776f;margin-top:6px">Avalie sua experiência</div>
<div style="font-size:54px;letter-spacing:4px;margin-top:36px">{stars}</div>
<div style="margin:30px auto 0;width:88%;height:120px;border-radius:16px;border:2px solid #ECE8DE;text-align:left;padding:16px;font-size:18px;color:#9a978f">Conte como foi...</div>
{'<div style="display:inline-block;margin-top:28px;padding:16px 30px;border-radius:999px;background:#FFD100;font-weight:800;font-size:22px">Publicar</div>' if btn else ''}
</div>"""

def scr_steps(n_done=0):
    st = ["Abrir o buscador", "Digitar o nome da loja", "Achar o perfil certo", "Rolar até avaliações", "Tocar em avaliar", "Escrever e publicar"]
    rows = "".join(f"""<div style="display:flex;align-items:center;gap:14px;padding:15px 16px;border-radius:16px;background:#F4F1EA;margin-bottom:11px"><span style="flex:none;width:38px;height:38px;border-radius:50%;background:#111;color:#FFD100;font-weight:800;font-size:19px;display:flex;align-items:center;justify-content:center">{i+1}</span><span style="font-weight:700;font-size:20px;letter-spacing:-.01em">{s}</span></div>""" for i, s in enumerate(st))
    return f"""<div style="padding:84px 22px 0"><div style="font-weight:800;font-size:24px;margin:0 6px 18px">Para avaliar hoje:</div>{rows}</div>"""

def scr_chat():
    return """<div style="padding:88px 22px 0;background:#F3F1EC;height:100%">
<div style="font-weight:700;font-size:18px;color:#8b887f;text-align:center;margin-bottom:22px">Hoje, 12:40</div>
<div style="max-width:78%;background:#fff;border-radius:22px 22px 22px 6px;padding:16px 18px;font-size:21px;font-weight:500;box-shadow:0 2px 6px rgba(0,0,0,.05)">Adorei o atendimento! Vou deixar uma avaliação!</div>
<div style="font-weight:700;font-size:18px;color:#8b887f;text-align:center;margin:40px 0 18px">3 dias depois</div>
<div style="background:#fff;border-radius:20px;padding:20px;text-align:center;box-shadow:0 2px 6px rgba(0,0,0,.05)"><div style="font-weight:800;font-size:22px">Avaliações recebidas</div><div style="font-size:46px;letter-spacing:4px;color:#DDD8CB;margin-top:10px">&#9733;&#9733;&#9733;&#9733;&#9733;</div><div style="font-size:18px;color:#8b887f;margin-top:6px">Nenhuma avaliação nova</div></div></div>"""

def scr_ok(title, line, btn=None, icon="check"):
    ic = '<path d="M7.5 12.5l3 3 6-7"/>' if icon == "check" else '<path d="M2 9a15 15 0 0120 0M5 12.5a10 10 0 0114 0M8.5 16a5 5 0 017 0"/><circle cx="12" cy="19" r="1" fill="#111"/>'
    b = f'<div style="display:inline-block;margin-top:30px;padding:18px 34px;border-radius:999px;background:#111;color:#FFD100;font-weight:800;font-size:22px">{btn}</div>' if btn else ""
    return f"""<div style="padding:150px 30px 0;text-align:center">
<div style="width:150px;height:150px;border-radius:50%;background:#FFD100;margin:0 auto;display:flex;align-items:center;justify-content:center"><svg width="86" height="86" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{ic}</svg></div>
<div style="font-weight:800;font-size:34px;letter-spacing:-.03em;margin-top:34px">{title}</div>
<div style="font-weight:500;font-size:21px;color:#77746c;margin-top:12px;line-height:1.35">{line}</div>{b}</div>"""

def rings(cx, cy, rs=(150, 230, 310), op=(.9, .55, .28)):
    return "".join(f'<div class="ring" style="left:{cx-r}px;top:{cy-r}px;width:{2*r}px;height:{2*r}px;opacity:{o}"></div>' for r, o in zip(rs, op))

def S(theme, n, tot, footl, body, footr="arraste →"):
    return f"""<div class="s {theme}"><div class="grain"></div>{head(n, tot, theme)}{body}{foot(footl, footr)}</div>"""

def cta(theme, n, tot, kw="PLAQUINHA"):
    lineup = plaque("google", 150, 200, 230, ry=24, rz=-4) + plaque("pix", 425, 170, 230, ry=0) + plaque("wifi", 700, 200, 230, ry=-24, rz=4)
    body = f"""<div class="stage"><div class="spot"></div><div class="floor"></div>{lineup}</div>
<div class="blk c" style="top:200px"><div class="lab">Quer na sua loja?</div>
<div class="h up" style="font-size:132px">Comenta<br><span class="a">{kw}</span></div>
<div class="sub" style="max-width:820px">que eu te mando os modelos <b>no direct.</b></div>
<div style="font-family:'Inter Display';font-weight:900;font-size:44px;letter-spacing:-.03em;margin-top:6px">Seja visto.</div></div>"""
    return S(theme, n, tot, "@valle_gl2", body, "Vale do São Francisco · Araripe · Cariri")

# ---------------- carrossel 1 (dark) ----------------
T1 = 6
c1 = []
c1.append(S("dark", 1, T1, "Avaliações no Google", f"""
<div class="blk c" style="top:180px"><span class="tag ghost">Para comércios do Vale, Araripe e Cariri</span>
<div class="h up" style="font-size:104px">Te enganaram<br>sobre avaliação<br>no <span class="a">Google.</span></div>
<div class="sub">Pedir no caixa não basta. <b>Arrasta.</b></div></div>
<div class="stage"><div class="spot"></div><div class="floor"></div>{plaque('google', 405, 190, 270, ry=-16, rz=-3)}</div>"""))
c1.append(S("dark", 2, T1, "Contexto", f"""
<div class="blk c" style="top:190px"><div class="lab">O que acontece</div>
<div class="h" style="font-size:96px">Ele promete <span class="a">avaliar.</span><br>Chega em casa<br>e esquece.</div>
<div class="sub">Não é falta de vontade. <b>É o caminho.</b></div></div>
{phone(360, 760, scr_chat(), rot=-3)}"""))
c1.append(S("dark", 3, T1, "Passo 1 · O problema", f"""
<div class="blk c" style="top:190px"><div class="lab">Passo 1</div>
<div class="h" style="font-size:104px">São <span class="a">6 passos</span><br>até a estrela.</div>
<div class="sub">No meio do caminho, <b>ele desiste.</b></div></div>
{phone(360, 700, scr_steps(), rot=2)}"""))
c1.append(S("dark", 4, T1, "Passo 2 · A solução", f"""
<div class="blk c" style="top:190px"><div class="lab">Passo 2</div>
<div class="h" style="font-size:104px">Com a plaquinha,<br>é <span class="a">1 toque.</span></div>
<div class="sub">Ele aproxima o celular. <b>Pronto.</b></div></div>
<div class="stage"><div class="spot"></div><div class="floor"></div>{rings(455, 330)}{plaque('google', 300, 150, 280, ry=14, rz=-4)}{phone(560, 190, scr_review(0, False), rot=-12, scale=.82)}</div>"""))
c1.append(S("dark", 5, T1, "Passo 3 · O resultado", f"""
<div class="blk c" style="top:190px"><div class="lab">Passo 3</div>
<div class="h" style="font-size:100px">A avaliação<br><span class="a">abre na hora.</span></div>
<div class="sub">Sem buscar seu nome. <b>Sem link. Sem QR code.</b></div></div>
{phone(360, 690, scr_review(5))}"""))
c1.append(cta("dark", 6, T1))

# ---------------- carrossel 2 (beige) ----------------
T2 = 6
c2 = []
flow = f"""<div class="stage" style="height:600px"><div class="spot"></div><div class="floor"></div>
<div style="position:absolute;left:84px;top:40px;font-family:'Inter Display';font-weight:800;font-size:22px;letter-spacing:.14em;background:#111;color:#fff;padding:10px 18px;border-radius:8px">HOJE</div>
<div style="position:absolute;right:84px;top:40px;font-family:'Inter Display';font-weight:800;font-size:22px;letter-spacing:.14em;background:#FFD100;color:#111;padding:10px 18px;border-radius:8px">COM A VALE NFC</div>
{phone(70, -20, scr_steps(), rot=-6, scale=.68, ry=18)}
<div style="position:absolute;left:470px;top:300px;width:140px;height:140px;border-radius:34px;background:#FFD100;box-shadow:0 30px 60px rgba(120,90,0,.35),0 0 80px rgba(255,209,0,.6);display:flex;align-items:center;justify-content:center"><img src="{LOGO}" style="width:104px;filter:brightness(0)"></div>
<svg style="position:absolute;left:380px;top:345px" width="90" height="50"><path d="M5 25h70M60 10l15 15-15 15" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<svg style="position:absolute;left:615px;top:345px" width="90" height="50"><path d="M5 25h70M60 10l15 15-15 15" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
{plaque('google', 740, 110, 240, ry=-20, rz=4)}</div>"""
c2.append(S("beige", 1, T2, "Avaliações no Google", f"""
<div class="blk c" style="top:180px"><span class="tag">Para comércios do Vale, Araripe e Cariri</span>
<div class="h up" style="font-size:150px">6 passos<br>ou <span class="a">1 toque?</span></div>
<div class="sub">Como seu cliente te avalia hoje. <b>E como pode ser.</b></div></div>{flow}"""))
dots = "".join(f'<div style="width:96px;height:96px;border-radius:50%;background:{"#111" if i<5 else "transparent"};border:4px {"solid" if i<5 else "dashed"} #111;color:#FFD100;display:flex;align-items:center;justify-content:center;font-family:Inter Display;font-weight:900;font-size:40px;opacity:{1-i*0.12}">{i+1 if i<5 else "?"}</div>' for i in range(6))
c2.append(S("beige", 2, T2, "Contexto", f"""
<div class="blk c" style="top:200px"><div class="lab">Por que importa</div>
<div class="h" style="font-size:104px">Cada passo é<br>uma chance de<br><span class="a">desistir.</span></div>
<div class="sub">Quanto mais longo o caminho, <b>mais gente para no meio.</b></div></div>
<div style="position:absolute;left:72px;right:72px;top:900px;display:flex;justify-content:space-between;align-items:center">{dots}</div>
<div style="position:absolute;left:72px;right:72px;top:1030px;text-align:center;font-family:'Inter Display';font-weight:700;font-size:28px;color:#6b6457">Seu cliente pode parar em qualquer um deles.</div>"""))
grid_items = [("Abrir o buscador", '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>'), ("Digitar o nome", '<path d="M4 7h16M4 12h10M4 17h7"/>'), ("Achar o perfil", '<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="11" r="2.4"/>'), ("Rolar a página", '<path d="M12 4v16M7 15l5 5 5-5"/>'), ("Tocar em avaliar", '<path d="M6 3l12 9-5.4 1.2 3 5.6-2.6 1.4-3-5.6L6 18z"/>'), ("Escrever e publicar", '<path d="M4 20l4-1 11-11-3-3L5 16z"/>')]
grid = "".join(f'<div class="card" style="padding:26px 24px;display:flex;flex-direction:column;gap:18px;align-items:flex-start"><div style="display:flex;gap:14px;align-items:center"><span style="width:52px;height:52px;border-radius:50%;background:#111;color:#FFD100;font-family:Inter Display;font-weight:900;font-size:26px;display:flex;align-items:center;justify-content:center">{i+1}</span><svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{p}</svg></div><div style="font-family:Inter Display;font-weight:800;font-size:32px;letter-spacing:-.03em;line-height:1.05">{t}</div></div>' for i, (t, p) in enumerate(grid_items))
c2.append(S("beige", 3, T2, "Passo 1 · Hoje", f"""
<div class="blk c" style="top:190px"><div class="lab">Passo 1 · Hoje</div>
<div class="h" style="font-size:96px">O caminho tem<br><span class="a">6 paradas.</span></div></div>
<div style="position:absolute;left:72px;right:72px;top:560px;display:grid;grid-template-columns:1fr 1fr;gap:22px">{grid}</div>"""))
c2.append(S("beige", 4, T2, "Passo 2 · Com a Vale NFC", f"""
<div class="blk c" style="top:190px"><div class="lab">Passo 2 · Com a Vale NFC</div>
<div class="h" style="font-size:104px">Aproximar o<br>celular. <span class="a">Só isso.</span></div>
<div class="sub">A página de avaliação <b>abre sozinha.</b></div></div>
<div class="stage"><div class="spot"></div><div class="floor"></div>{rings(455, 330)}{plaque('google', 300, 150, 280, ry=14, rz=-4)}{phone(560, 190, scr_review(5, False), rot=-12, scale=.82)}</div>"""))
c2.append(S("beige", 5, T2, "Passo 3 · Lado a lado", f"""
<div class="blk c" style="top:190px"><div class="lab">Passo 3 · Lado a lado</div>
<div class="h" style="font-size:104px"><span class="a">6 passos</span><br>viram 1 toque.</div></div>
<div style="position:absolute;left:72px;right:72px;top:560px;display:grid;grid-template-columns:1fr 1fr;gap:26px">
<div class="card" style="height:470px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px"><div style="font-family:Inter Display;font-weight:800;font-size:26px;letter-spacing:.14em;color:#8b8478">HOJE</div><div style="font-family:Inter Display;font-weight:900;font-size:260px;letter-spacing:-.06em;line-height:.9;color:#c9c2b4;position:relative">6<div style="position:absolute;left:-20px;right:-20px;top:48%;height:14px;background:#111;transform:rotate(-14deg);border-radius:7px"></div></div><div style="font-family:Inter Display;font-weight:800;font-size:34px;color:#8b8478">passos</div></div>
<div class="card" style="height:470px;background:#111;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;box-shadow:0 30px 70px rgba(80,60,0,.3)"><div style="font-family:Inter Display;font-weight:800;font-size:26px;letter-spacing:.14em;color:#FFD100">COM A PLAQUINHA</div><div style="font-family:Inter Display;font-weight:900;font-size:260px;letter-spacing:-.06em;line-height:.9;color:#FFD100;text-shadow:0 0 60px rgba(255,209,0,.5)">1</div><div style="font-family:Inter Display;font-weight:800;font-size:34px;color:#fff">toque</div></div></div>
<div class="blk" style="top:1070px"><div class="sub" style="font-size:30px">Funciona em celulares <b>compatíveis com NFC.</b></div></div>"""))
c2.append(cta("beige", 6, T2))

# ---------------- carrossel 3 (dark) ----------------
T3 = 7
c3 = []
c3.append(S("dark", 1, T3, "Plaquinhas para balcão", f"""
<div class="blk c" style="top:180px"><span class="tag ghost">Para comércios do Vale, Araripe e Cariri</span>
<div class="h up" style="font-size:112px">Pare de soletrar<br><span class="a">senha, Pix</span> e<br>link do <span class="a">Google.</span></div>
<div class="sub">3 plaquinhas resolvem em 1 toque. <b>Arrasta.</b></div></div>
<div class="stage"><div class="spot"></div><div class="floor"></div>{plaque('google', 180, 300, 220, ry=26, rz=-6)}{plaque('wifi', 680, 300, 220, ry=-26, rz=6)}{plaque('pix', 410, 240, 260, ry=0)}</div>"""))
c3.append(S("dark", 2, T3, "Contexto", f"""
<div class="blk c" style="top:190px"><div class="lab">O que seu cliente quer</div>
<div class="h" style="font-size:100px">Avaliar, pagar<br>e conectar.<br><span class="a">Sem perguntar.</span></div>
<div class="sub">Cada pergunta no balcão <b>é tempo perdido.</b></div></div>
<div class="stage"><div class="spot"></div><div class="floor"></div>{plaque('google', 130, 230, 230, ry=18)}{plaque('pix', 425, 230, 230, ry=0)}{plaque('wifi', 720, 230, 230, ry=-18)}</div>"""))
def stepslide(n, k, lab, h, sub, screen):
    return S("dark", n, T3, f"{lab}", f"""
<div class="blk c" style="top:190px"><div class="lab">{lab}</div>
<div class="h" style="font-size:104px">{h}</div>
<div class="sub">{sub}</div></div>
<div class="stage"><div class="spot"></div><div class="floor"></div>{rings(455, 330)}{plaque(k, 300, 150, 280, ry=14, rz=-4)}{phone(560, 190, screen, rot=-12, scale=.82)}</div>""")
c3.append(stepslide(3, "pix", "1 · Pix", 'A chave aparece<br><span class="a">no celular.</span>', 'Sem soletrar. <b>Sem errar um número.</b>', scr_ok("Chave Pix", "Toque para copiar e pagar<br>no app do seu banco", "Copiar chave")))
c3.append(stepslide(4, "wifi", "2 · Wi-Fi", 'Conecta sem<br>pedir <span class="a">a senha.</span>', 'O cliente aproxima <b>e já está na rede.</b>', scr_ok("Conectado", "Rede da loja", None, icon="wifi")))
c3.append(stepslide(5, "google", "3 · Google", 'Avaliação em<br><span class="a">1 toque.</span>', 'A página de avaliação <b>abre na hora.</b>', scr_review(5, False)))
c3.append(S("dark", 6, T3, "E mais", f"""
<div class="blk c" style="top:190px"><div class="lab">E mais</div>
<div class="h" style="font-size:100px">Tem também<br><span class="a">WhatsApp e<br>Instagram.</span></div>
<div class="sub">Funciona em celulares <b>compatíveis com NFC.</b></div></div>
<div class="stage" style="height:560px"><div class="spot"></div><div class="floor"></div>
{plaque('google', 50, 190, 180, ry=22)}{plaque('pix', 245, 170, 180, ry=10)}{plaque('wifi', 450, 150, 180, ry=0)}{plaque('whatsapp', 655, 170, 180, ry=-10)}{plaque('instagram', 850, 190, 180, ry=-22)}</div>"""))
c3.append(cta("dark", 7, T3))

for name, slides in [("Te_enganaram", c1), ("6_passos", c2), ("3_plaquinhas", c3)]:
    for i, body in enumerate(slides, 1):
        open(f"{D}/html/{name}_{i:02d}.html", "w").write(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
print("ok")
