# VERTEX Messenger

An independent VERTEX-branded deployment of Fluxer. Upstream source and license remain intact.

## Central branding
The repository root `vertex-brand.json` contains the display name, accent color and single logo path. Replace `vertex/branding/logo.png` to update all supported runtime logo slots. The supplied yellow inverted triangle is a provisional mark, not an approved final logo. The script uses upstream's existing branding API through rexctl; it does not rewrite source files.

## Deployment
For a new Linux Docker host (Docker 24+, Compose, Python 3, minimum 2 cores and 2 GB RAM, 4 GB recommended for busy instances):
1. Point your real domain to the host and check ports 80/443 and voice ports 7881 TCP / 7882 UDP.
2. From the repository root run `python3 vertex/deploy/prepare.py YOUR_REAL_DOMAIN /path/to/new-install`. This downloads the pinned official release's Compose and environment files; it does not build this fork.
3. In that new directory run `docker compose config`, then `docker compose up -d` and `docker compose ps`.
4. Once healthy, run `docker compose exec fluxer fluxerd setup-token`. Keep the token private. Open the domain, create the first admin, choose invite-only registration and use the name and logo from the central brand configuration.
5. To use the automated branding script, install rexctl using the official documentation and adopt the running Compose installation with `rexctl adopt --dry-run` then `rexctl adopt` from the deployment directory. Alternatively install directly with rexctl and select Docker. Check the target with `rexctl status`.
6. Run `python3 vertex/branding/apply.py` from the repository. Repeat only after editing the central brand config or replacing the logo. Verify in the browser and admin panel.

Do not commit secrets, setup tokens, deployment data or private backups. The runtime branding is saved by Fluxer, not read from GitHub on every request. Desktop installer identity, mobile packages and any remaining upstream fallback branding need separate build integration before independent client releases. The upstream container is not a custom source build. No deployment or end-to-end test is asserted by these files.

Upstream: https://github.com/fluxerapp/fluxer — AGPL-3.0-or-later. Keep upstream attribution and provide corresponding source where required.
Docs: https://docs.fluxer.com/operator/
