#!/usr/bin/env python3
"""Cichy sanity-check projektu PTC cz. 2 (budżet kontekstu, LaTeX, hooki, HTML, materialy/)."""

import glob
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []

# 1. Budżet GEMINI.md <= 5.5 KB (5632 B)
gemini_path = os.path.join(ROOT, "GEMINI.md")
g_size = os.path.getsize(gemini_path)
if g_size > 5632:
    errors.append(f"GEMINI.md przekracza limit 5.5 KB ({g_size} B > 5632 B)")

# 2. Długość snapshotu w 00_profil_i_plan_nauki.md <= 10 linii
plan_path = os.path.join(ROOT, "notatki", "00_profil_i_plan_nauki.md")
snap_lines = []
in_snap = False
with open(plan_path, "r", encoding="utf-8") as f:
    for line in f:
        s = line.strip()
        if s.startswith("## Aktualny stan") or s.startswith("## Aktualny status"):
            in_snap = True
            continue
        if in_snap:
            if s == "---" or s.startswith("## "):
                break
            if s:
                snap_lines.append(s)
if not snap_lines:
    errors.append("Brak sekcji snapshotu w notatki/00_profil_i_plan_nauki.md")
elif len(snap_lines) > 10:
    errors.append(f"Snapshot w 00_profil_i_plan_nauki.md ma {len(snap_lines)} linii (limit 10)")

# 3. Zero znaków kontrolnych (uszkodzonego LaTeXa) w plikach markdown
md_files = (
    glob.glob(os.path.join(ROOT, "*.md"))
    + glob.glob(os.path.join(ROOT, "notatki", "*.md"))
    + glob.glob(os.path.join(ROOT, "zadania", "*.md"))
    + glob.glob(os.path.join(ROOT, ".agents", "rules", "*.md"))
    + glob.glob(os.path.join(ROOT, ".agents", "skills", "*", "*.md"))
)
for p in sorted(md_files):
    txt = open(p, "r", encoding="utf-8", newline="").read()
    bad = sum(1 for ch in txt if ord(ch) < 32 and ch != "\n")
    if bad:
        errors.append(f"Znaki kontrolne ({bad}) w {os.path.relpath(p, ROOT)}")

# 4. Poprawność JSON w .agents/hooks.json oraz składnia Pythona
hooks_json = os.path.join(ROOT, ".agents", "hooks.json")
try:
    hdata = json.load(open(hooks_json, "r", encoding="utf-8"))
    assert isinstance(hdata, dict) and hdata
except Exception as e:
    errors.append(f"Błąd w .agents/hooks.json: {e}")

for pyf in glob.glob(os.path.join(ROOT, ".agents", "hooks", "*.py")) + glob.glob(
    os.path.join(ROOT, "narzedzia", "*.py")
):
    try:
        src = open(pyf, "r", encoding="utf-8").read()
        compile(src, pyf, "exec")
    except Exception as e:
        errors.append(f"Błąd składni Python {os.path.relpath(pyf, ROOT)}: {e}")

# 5. Składnia JS w narzedzia/*.html (jeśli node jest dostępny)
html_files = sorted(glob.glob(os.path.join(ROOT, "narzedzia", "*.html")))
if shutil.which("node"):
    for hf in html_files:
        html = open(hf, "r", encoding="utf-8").read()
        for idx, m in enumerate(re.finditer(r"<script[^>]*>([\s\S]*?)</script>", html)):
            res = subprocess.run(
                ["node", "-e", "new Function(require('fs').readFileSync(0,'utf8'))"],
                input=m.group(1), text=True, capture_output=True
            )
            if res.returncode != 0:
                errors.append(f"Błąd JS w {os.path.relpath(hf, ROOT)} (script {idx}): {res.stderr.strip()}")

# 6. Integralność materialy/ (zakres1/2 + PDF-y cz. 2)
mat_dir = os.path.join(ROOT, "materialy")
pdfs = [f for f in os.listdir(mat_dir) if f.lower().endswith(".pdf")]
ptc2_required = [
    "liczniki.pdf", "PTCw3_25.pdf", "PTCW4_26.pdf", "automaty.pdf",
    "ptc_w5_26swp.pdf", "ptc_cw5-6_26.pdf", "ptcw_14_25v.pdf", "PTCw_pamiec_25.pdf",
]
warnings = []
if len(pdfs) == 0:
    warnings.append(
        "Brak PDF-ów w materialy/ (np. po git clone publicznego repo) — "
        "wrzuć pliki wykładowe do materialy/, aby korzystać z pdf_slajd."
    )
else:
    missing_ptc2 = [f for f in ptc2_required if f not in pdfs]
    if missing_ptc2:
        errors.append(f"Brakujące PDF-y z zakresu PTC cz. 2 w materialy/: {', '.join(missing_ptc2)}")
for req in ("zakres1.md", "zakres2.md"):
    if not os.path.isfile(os.path.join(mat_dir, req)):
        errors.append(f"Brak pliku materialy/{req}")

if errors:
    print("FAIL:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print(
    f"OK: GEMINI.md={g_size}B, snapshot={len(snap_lines)} linii, "
    f"{len(md_files)} plikow .md czystych, {len(html_files)} HTML OK, "
    f"{len(pdfs)} PDF w materialy/, hooks.json OK."
)
for w in warnings:
    print(f"UWAGA: {w}")
