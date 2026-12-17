#!/usr/bin/env python3
"""Cichy sanity-check projektu ptc-antigravity-teacher (budżet kontekstu, szablony/postep, LaTeX, hooki, HTML, materialy/)."""

import glob
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []
warnings = []

# 1. Budżet GEMINI.md <= 5.5 KB (5632 B)
gemini_path = os.path.join(ROOT, "GEMINI.md")
g_size = os.path.getsize(gemini_path)
if g_size > 5632:
    errors.append(f"GEMINI.md przekracza limit 5.5 KB ({g_size} B > 5632 B)")

# 2. Szablony i (jeśli już utworzony) katalog postep/
for req in ("profil.md", "plan_nauki.md", "bledy_do_powtorki.md"):
    if not os.path.isfile(os.path.join(ROOT, "szablony", req)):
        errors.append(f"Brak szablonu szablony/{req}")

plan_candidates = [
    os.path.join(ROOT, "postep", "plan_nauki.md"),
    os.path.join(ROOT, "szablony", "plan_nauki.md"),
]
plan_path = next((p for p in plan_candidates if os.path.isfile(p)), None)
snap_lines = []
if plan_path:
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
        errors.append(f"Brak sekcji snapshotu w {os.path.relpath(plan_path, ROOT)}")
    elif len(snap_lines) > 10:
        errors.append(f"Snapshot w {os.path.relpath(plan_path, ROOT)} ma {len(snap_lines)} linii (limit 10)")

prof_path = os.path.join(ROOT, "postep", "profil.md")
if os.path.isfile(prof_path):
    p_lines = [l for l in open(prof_path, "r", encoding="utf-8") if l.strip()]
    if len(p_lines) > 20:
        errors.append(f"postep/profil.md ma {len(p_lines)} niepustych linii (limit 20)")

# 3. Zero znaków kontrolnych (uszkodzonego LaTeXa) w plikach markdown
md_files = (
    glob.glob(os.path.join(ROOT, "*.md"))
    + glob.glob(os.path.join(ROOT, "notatki", "*.md"))
    + glob.glob(os.path.join(ROOT, "szablony", "*.md"))
    + glob.glob(os.path.join(ROOT, "postep", "*.md"))
    + glob.glob(os.path.join(ROOT, "zadania", "*.md"))
    + glob.glob(os.path.join(ROOT, ".agents", "rules", "*.md"))
    + glob.glob(os.path.join(ROOT, ".agents", "skills", "*", "*.md"))
)
for p in sorted(md_files):
    txt = open(p, "r", encoding="utf-8", newline="").read()
    bad = sum(1 for ch in txt if ord(ch) < 32 and ch != "\n")
    if bad:
        errors.append(f"Znaki kontrolne ({bad}) w {os.path.relpath(p, ROOT)}")

# 4. Poprawność JSON w .agents/hooks.json oraz składnia Pythona (w pamięci)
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
if len(pdfs) == 0:
    warnings.append(
        "Brak PDF-ów w materialy/ (po git clone publicznego repo) — "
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

state_src = "postep/" if os.path.isdir(os.path.join(ROOT, "postep")) else "szablony/"
print(
    f"OK: GEMINI.md={g_size}B, snapshot({state_src})={len(snap_lines)} linii, "
    f"{len(md_files)} plikow .md czystych, {len(html_files)} HTML OK, "
    f"{len(pdfs)} PDF w materialy/, hooks.json OK."
)
for w in warnings:
    print(f"UWAGA: {w}")
