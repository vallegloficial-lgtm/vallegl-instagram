# vallegl-instagram

Publicador automático do Instagram @valle_gl2, sem custo, rodando no GitHub Actions.

## Como funciona

- `agenda.json` tem cada post: dia e hora (horário de Fortaleza), tipo (REEL, CARROSSEL ou FOTO), arquivos e legenda.
- `media/` guarda as imagens e vídeos.
- A cada 15 minutos o robô confere a agenda e posta o que já passou da hora.
- `state/postados.json` registra o que já foi postado, para nunca postar duas vezes.

## Segredos necessários

Em Settings → Secrets and variables → Actions:

- `IG_TOKEN`: token da API do Instagram gerado no painel da Meta.
- `IG_USER_ID`: ID da conta do Instagram (opcional; se faltar, o robô descobre sozinho).

O token nunca aparece nos registros.

## Testar sem postar

Actions → Publicar no Instagram → Run workflow → modo **verificar**.

## Postar um item na hora

Actions → Publicar no Instagram → Run workflow → modo **agora** e o id do item (ex.: `ter-22-reel`).

## Mudar dia, hora ou legenda

Edite `agenda.json` e salve (Commit changes).
