# Lockery client-review previews

Three plain HTML interfaces for Afrotrack, On the Move Laundry and the shared ACP. Content is a draft for structure approval. The previews have no live forms, accounts, payments or customer records.

## Local review

Run `python build.py`, then `python -m http.server 8000 --directory site`. Open http://localhost:8000/ and choose a preview. Each site includes a linked sitemap. Edit `SITES` in `build.py` and regenerate the committed HTML.

## Container

Run `docker build -t lockery-preview .`. The container listens on port 8080 and selects a site by its HTTP Host header. The default host shows the review index.

## Delivery

The GitHub workflow tests the HTML links and builds the container on pull requests. Pushes to main publish an image to GHCR. Deployment is enabled only after configuring the restricted server deployment identity, `PREVIEW_SSH_KEY`, `PREVIEW_SSH_HOST_KEY` and the repository variable `PREVIEW_DEPLOY_ENABLED=true`. The SSH host key secret must contain the verified known_hosts entry for 156.38.234.154. Never commit private keys.

The server deployment command must accept only an image digest from this repository and run the preview container with restricted privileges. Keep the server-side command and credentials outside this repository's writable deployment files.
