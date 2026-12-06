#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Prepare a fresh, pinned upstream Docker deployment without starting it."""
import pathlib
import urllib.request
import sys
import re
import hashlib

if len(sys.argv) != 3:
    raise SystemExit("Usage: python prepare.py <hostname-or-IPv4> <new-directory>")
domain = sys.argv[1]
if domain == "chat.example.com" or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]*", domain):
    raise SystemExit("Supply your real hostname or IPv4 address, without a scheme")
target = pathlib.Path(sys.argv[2])
target.mkdir(parents=True, exist_ok=False)
base = "https://github.com/fluxerapp/fluxer/releases/download/fluxer-release%402026.1205.194543/"
digests = {"compose.yaml": "a35fd5f83f4e7cb94e4263751756368ef6f7507dcaee5608c54a2494e8b24267", "fluxer.env": "db0d299c1a4761501b6ca7179c19be52c0f0fae9eb0959e86a458f3b6522de52"}
for filename in ("compose.yaml", "fluxer.env"):
    with urllib.request.urlopen(base + filename, timeout=60) as response:
        raw = response.read()
        if hashlib.sha256(raw).hexdigest() != digests[filename]:
            raise SystemExit("Release asset checksum mismatch: " + filename)
        data = raw.decode("utf-8")
    if filename == "fluxer.env":
        data, count = re.subn(r"(?m)^FLUXER_DOMAIN=.*$", "FLUXER_DOMAIN=" + domain, data)
        if count != 1:
            raise SystemExit("Unexpected upstream environment format")
    else:
        data = "name: vertex-messenger\n" + data.replace("name: fluxer-data", "name: vertex-messenger-data")
    (target / filename).write_text(data, encoding="utf-8")
print("Prepared", target.resolve())
print("Run docker compose up -d in that directory; then check docker compose ps.")
