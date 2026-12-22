# Lockery client-review previews

Three plain HTML interfaces for Afrotrack, On the Move Laundry and the shared ACP. Content is a draft for structure approval. The previews have no live forms, accounts, payments or customer records.

The shared design guide is at `/design-system/` on each preview hostname. Its source is `design-system/index.html`.

## Local review

Run `python build.py`, then `python -m http.server 8000 --directory site`. Open http://localhost:8000/ and choose a preview. Each site includes a linked sitemap. Edit `SITES` in `build.py` and regenerate the committed HTML.

## Container

Run `docker build -t lockery-preview .`. The container listens on port 8080 and selects a site by its HTTP Host header. The default host shows the review index.

## Delivery

The GitHub workflow tests the HTML links, builds the container and checks the virtual hosts on pull requests. Pushes to main publish an image to GHCR. The gated deployment step sends the generated static sites to the server with the unprivileged `deploy` account and switches a release symlink. Caddy serves the files from a read-only mount.

The deployment gate is `PREVIEW_DEPLOY_ENABLED=true`. Before enabling it, configure the repository secrets `PREVIEW_SSH_KEY` and `PREVIEW_SSH_HOST_KEY`. The host-key secret should contain the verified `known_hosts` entry for `156.38.234.154`. The private key belongs to a dedicated non-root deploy account and must never be committed.

At present, CI and image publishing pass. A one-time static preview release is live on Afrotrack and OTML. Continuous deployment remains disabled until the deployment secrets are added and the gate is enabled.
