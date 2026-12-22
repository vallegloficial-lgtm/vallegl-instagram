#!/usr/bin/env python3
"""
gancho_pt.py - nota de 0 a 100 para ganchos em português do Brasil.

Adaptação do hookscore.py (skill ig-reel): mesmos cinco critérios, mesma fórmula
e mesmos pesos. Só o vocabulário e as regras de língua mudaram para português.

O que mede: se o gancho é curto, concreto, tem algo em jogo, começa pelo que
importa e fala com alguém. O que NÃO mede: views, alcance ou engajamento.
Ainda não foi calibrado com resultados reais de posts. Uma nota alta diz que o
gancho está bem construído, não que o post vai viralizar.

Uso:
  python3 gancho_pt.py ganchos.txt            # um gancho por linha
  python3 gancho_pt.py --gancho "Sua frase."
"""
import argparse, re, statistics, sys

PALAVRA = re.compile(r"[0-9A-Za-zÀ-ÿ$%]+(?:[,.'’-][0-9A-Za-zÀ-ÿ%]+)*")
NUMERO = re.compile(r"(?:R\$\s?)?\d+(?:[.,]\d+)*\s?%?")
NOME = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-ZÀ-Ý][a-zà-ÿ]{2,}\b")
POR_EXTENSO = set("zero dois duas três quatro cinco seis sete oito nove dez doze quinze vinte trinta quarenta cinquenta sessenta setenta oitenta noventa cem mil milhão milhões metade dobro triplo dúzia".split())
DINHEIRO = set("real reais centavos dinheiro lucro faturamento salário aluguel prejuízo".split())
TENSAO = set("""pare para nunca jamais errado errada erro erros perdi perde perdem perder perdendo perdeu perdido
custa custam custou caro cara quebrou falhou falha falham ninguém nada não nem desiste desistem desistir desistiu
descarta descartam descartar ignora ignoram foge fogem some somem abandona abandonam demitido apagou matou mata
trocou cortou grátis pago cobrou pior piores odeia odeio desperdício desperdiça golpe mentira mentiram mentem
enganaram enganou verdade segredo escondido roubou antes até mas exceto menos problema risco perigo cuidado aviso
arrependi arrepende deveria ainda já só apenas sem contra esquece esqueceu esquecem""".split())
ABERTURA_FRACA = ["oi", "olá", "ola", "ei", "gente", "pessoal", "galera", "bom dia", "boa tarde", "boa noite", "então", "hoje eu", "hoje vou",
  "hoje vamos", "bem vindo", "bem-vindo", "basicamente", "sinceramente", "olha", "olhe", "bom", "tipo", "eu queria", "eu quero", "um dos",
  "uma das", "você já", "voce já", "já pensou", "neste vídeo", "nesse vídeo", "existe", "existem", "tem um", "isso é", "é um", "é uma",
  "como todos", "quando se", "sabe aquele", "sabia que", "você sabia", "conheça", "venha", "temos"]
IMPERATIVO = set("pare copie apague teste veja leia salve use faça escreva mande pegue comece nunca sempre coloque confira abra olhe responda troque peça".split())
QUEBRA = [
  (re.compile(r"(?i)^\s*(pare de rolar|não role|para de rolar)"), "Pedir para parar de rolar prova que o gancho não segurou."),
  (re.compile(r"(?i)\b(nest[ea]|ness[ea]|no) (vídeo|video|reel|post|carrossel) (de hoje )?(eu )?(vou|vamos|você)"), "Preâmbulo. Comece pelo resultado."),
  (re.compile(r"(?i)^\s*(oi|olá|ola|ei|e aí|fala|bom dia|boa tarde|boa noite|bem[- ]vind)"), "Saudação no gancho."),
  (re.compile(r"(?:^|\s)#\w+"), "Hashtag no gancho."),
  (re.compile(r"[\U0001F300-\U0001FAFF☀-➿]"), "Emoji no gancho."),
  (re.compile(r"(?i)\b(revolucion|alavanc|game changer|inovador|transforme seu|solução completa|melhor do mercado)"), "Clichê de propaganda proibido pela marca."),
  (re.compile(r"(?i)\b(garantid[oa]|garantimos|dobre (suas|seu)|triplique)"), "Promessa de resultado, proibida pela marca."),
]

def palavras(t): return PALAVRA.findall(t)
def limita(n): return max(0.0, min(100.0, n))

def tamanho(t):
    n, c = len(palavras(t)), len(t.strip())
    s = 100 if 5 <= n <= 12 else (100-(5-n)*20 if n < 5 else 100-(n-12)*11)
    if c > 60: s -= 12
    return limita(s), f"{n} palavras, {c} letras"
def concreto(t):
    nums = [x for x in NUMERO.findall(t) if x.strip()]
    low = [w.lower() for w in palavras(t)]
    ext = [w for w in low if w in POR_EXTENSO or w in DINHEIRO]
    nomes = sorted(set(NOME.findall(t)))
    k = len(nums)+len(nomes)+len(ext)
    return (15.0 if k == 0 else limita(45+k*30)), f"{k} coisa(s) concreta(s): {', '.join((nums+nomes+ext)[:4]) or 'nenhuma'}"
def em_jogo(t):
    m = sorted({w.lower() for w in palavras(t)} & TENSAO)
    # "para" só é tensão quando abre a frase (verbo), não quando é preposição
    if "para" in m and palavras(t)[0].lower() != "para": m.remove("para")
    if re.search(r"R\$\s?\d", t): m.append("preço")
    return {0: 20.0, 1: 70.0}.get(len(m), 100.0), f"{len(m)} marca(s) de tensão: {', '.join(m[:4]) or 'nenhuma'}"
def comeco(t):
    w = palavras(t); low = [x.lower() for x in w]
    if not w: return 0.0, "vazio"
    ini = " ".join(low[:3])
    fraca = next((a for a in ABERTURA_FRACA if ini == a or ini.startswith(a+" ")), None)
    p = next((i for i, x in enumerate(low) if (x in TENSAO and not (x == "para" and i)) or x in POR_EXTENSO or x in DINHEIRO
              or NUMERO.match(x) or (i and NOME.search("x "+w[i]))), None)
    base = 30.0 if p is None else 100.0 if p <= 3 else 70.0 if p <= 6 else 40.0
    d = "sem palavra forte" if p is None else f"palavra forte na posição {p+1}"
    return limita(base-(30 if fraca else 0)), d+(f"; abertura fraca \"{fraca}\"" if fraca else "")
def endereco(t):
    low = [x.lower() for x in palavras(t)]
    if set(low) & {"você", "voce", "vc", "seu", "sua", "seus", "suas", "te", "teu", "tua"}: return 100.0, "fala com o dono"
    if low and low[0] in IMPERATIVO: return 90.0, "abre com ordem"
    if set(low) & {"eu", "meu", "minha", "nós", "nosso", "nossa", "gente", "me"}: return 70.0, "primeira pessoa"
    return 35.0, "não fala com ninguém"

CRIT = {"TAMANHO": tamanho, "CONCRETO": concreto, "EM JOGO": em_jogo, "COMEÇO": comeco, "ENDEREÇO": endereco}
def avaliar(t):
    r = {k: f(t) for k, f in CRIT.items()}
    q = [m for p, m in QUEBRA if p.search(t)]
    s = [v[0] for v in r.values()]
    return r, limita(statistics.mean(s)*.6+min(s)*.4-15*len(q)), q

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("arquivo", nargs="?"); ap.add_argument("--gancho"); a = ap.parse_args()
    linhas = [a.gancho] if a.gancho else [l.strip() for l in (open(a.arquivo, encoding="utf-8") if a.arquivo else sys.stdin) if l.strip()]
    for t, (r, n, q) in sorted(((t, avaliar(t)) for t in linhas), key=lambda x: -x[1][1]):
        fraco = min(r, key=lambda k: r[k][0])
        print(f"{n:5.1f}  {t}\n       mais fraco: {fraco} ({r[fraco][0]:.0f}) {r[fraco][1]}" + "".join(f"\n       CORTE: {m}" for m in q))
        if len(linhas) == 1:
            for k, (v, d) in r.items(): print(f"       {k:<9} {v:5.0f}  {d}")
