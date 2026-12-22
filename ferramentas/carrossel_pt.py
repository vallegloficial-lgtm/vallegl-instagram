#!/usr/bin/env python3
"""
carrossel_pt.py - nota de 0 a 100 para o roteiro de um carrossel em português.
Critérios da skill ig-carousel e do roteiro aprovado pela Valle GL. Mede a
construção do roteiro. NÃO prevê engajamento nem alcance.
Uso: python3 carrossel_pt.py roteiro.json
JSON: {"slides":[{"papel":"capa|contexto|passo|resumo|cta","manchete":"","apoio":"","fonte":""}]}
"""
import json, re, sys
from gancho_pt import avaliar, palavras, QUEBRA
s = json.load(open(sys.argv[1], encoding="utf-8"))["slides"]
capa, cta, meio = s[0], s[-1], s[1:-1]
tx = lambda x: x["manchete"]+" "+x.get("apoio", "")
g = avaliar(capa["manchete"])[1]
tem_num = lambda x: bool(re.search(r"\d", tx(x)))
fala = lambda x: bool(re.search(r"(?i)\b(você|seu|sua|seus|suas)\b", tx(x)))
frac = lambda f, l: sum(map(f, l))/len(l)
itens = [
 ("Gancho da capa (gancho_pt)", 25, g/100),
 ("Capa com até 8 palavras", 10, len(palavras(capa["manchete"])) <= 8),
 ("De 5 a 10 slides", 5, 5 <= len(s) <= 10),
 ("Slide 2 funciona sozinho (número ou fala com o dono)", 10, (tem_num(s[1])+fala(s[1]))/2),
 ("Manchetes internas com até 9 palavras", 10, frac(lambda x: len(palavras(x["manchete"])) <= 9, meio)),
 ("Apoio com até 25 palavras", 10, frac(lambda x: len(palavras(x.get("apoio", ""))) <= 25, meio)),
 ("Número concreto na metade dos slides do meio", 10, min(1, 2*frac(tem_num, meio))),
 ("Slide de resumo para salvar", 5, any(x["papel"] == "resumo" for x in s)),
 ("Uma ação só no fim, com palavra-chave", 10, bool(re.search(r"(?i)^comenta \w+", cta["manchete"])) and not re.search(r"(?i)\b(salva|curte|compartilha|segue)", tx(cta))),
 ("Dado com fonte", 5, any(x.get("fonte") for x in s) or not any("%" in tx(x) for x in s)),
]
t = 0
for n, p, v in itens: t += p*float(v); print(f"{p*float(v):5.1f}/{p:<3} {n}")
cortes = [m for x in s for r, m in QUEBRA[5:] if r.search(tx(x))]
for m in cortes: print("  -15  CORTE:", m)
print(f"TOTAL {max(0,t-15*len(cortes)):.1f}/100")
