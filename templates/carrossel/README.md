# Modelo de carrossel Valle GL (estilo aprovado em 19/12/2026)

- `gen.py` gera os slides em HTML (1080x1350): manchete Inter Display Black com destaque amarelo #FFD100, cabeçalho VGL + página, plaquinhas HD em cena, telas de celular como prova.
- `shot.py` fotografa cada slide em PNG com o Playwright.
- Fotos HD das plaquinhas: pasta `marca/hd/`. Logo: `marca/vgl_logo.png`.
- Roteiro: gancho (até 8 palavras), contexto, 1 passo por slide, CTA "Comenta PALAVRA". Legenda com 3 hashtags.
- Para postar pela API do Instagram, converter os PNG para JPEG (qualidade 95).
