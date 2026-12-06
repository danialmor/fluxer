# Private pilot deployment — VERTEX Messenger

Use the original release, with only native name/logo branding. No custom UI build is needed. Release pinned to 2026.1205.194543; both release assets are checked against GitHub SHA-256 metadata before modification.

## Windows pilot

Install Docker Desktop with Linux containers. Choose an actual reachable hostname or host IPv4 (not a placeholder). In PowerShell from this checkout:
```powershell
.\vertex\deploy\install-windows.ps1 -Domain YOUR_ACTUAL_HOST
```
The script refuses to overwrite an existing folder. It downloads the official release, validates checksums, configures persistent storage, validates Compose and starts the container. Run only on a host authorized for this deployment. Docker Desktop licensing may apply to some organizations.

## Linux
Use vertex/deploy/prepare.py with the actual domain and a new folder, then run docker compose config --quiet, docker compose pull, docker compose up -d and docker compose ps inside that folder.

## First users
After healthy, run docker compose exec fluxer fluxerd setup-token in the installation folder. Open the host HTTPS URL. Create the first admin, select username sign-in if SMTP is unavailable (sign-in mode cannot later be changed), keep invite-only registration, and apply the central name/logo through native branding. Issue separate account and community invites to 2–5 pilot users. Never publish setup tokens or invite links in the public repo. Private IP HTTPS requires trusting the instance CA on each device; use a real hostname with trusted HTTPS for remote users. Forward TCP 80/443 and TCP 7881 plus UDP 7882 only as required for public hosting. Keep internal services private. Cloudflare Tunnel does not carry native voice traffic.

## Acceptance checklist
- Admin and two ordinary accounts can sign in; invite-only registration blocks unrelated signups.
- Create a private community and text/voice channels; verify role boundaries.
- Two devices exchange direct and group messages; verify search, attachment download, edit/delete, notifications.
- Test voice/video and screen sharing over intended networks; confirm native client discovery availability independently.
- Restart container and verify persistent messages; test backup and restore on a separate test instance.
- Apply name and logo without overriding the stock accent. Keep upstream attribution.
- After trusted HTTPS and pilot tests, set VERTEX messenger/runtime.json server_url to actual URL. Do not send VERTEX tokens to this server; SSO is a separate task.

Official documentation: https://docs.fluxer.com/operator/
This is prepared infrastructure, not an installed or tested instance.
