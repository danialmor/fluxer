#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Apply the VERTEX brand to a configured rexctl-managed instance."""
import json
import pathlib
import re
import subprocess
import shutil

root = pathlib.Path(__file__).resolve().parents[2]
config = json.loads((root / "vertex-brand.json").read_text(encoding="utf-8"))
name = config["product_name"].strip()
color = config["theme_color"]
logo = (root / config["logo"]).resolve()
if not name or not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
    raise SystemExit("Invalid name or accent colour")
if not logo.is_file() or not logo.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
    raise SystemExit("Brand logo must be a PNG file")
rexctl = shutil.which("rexctl")
if not rexctl:
    raise SystemExit("Install rexctl and configure the target instance first.")
print("Check the managed instance before applying branding:")
subprocess.run([rexctl, "status"], check=True)
if input("Apply branding to this instance? [y/N] ").strip().lower() != "y":
    raise SystemExit("Cancelled")
subprocess.run([rexctl, "branding", "set", "--name", name, "--colour", color,
    "--logo", str(logo), "--icon", str(logo), "--symbol", str(logo),
    "--wordmark", str(logo), "--favicon", str(logo), "--favicon-dark", str(logo)], check=True)
subprocess.run([rexctl, "branding"], check=True)
