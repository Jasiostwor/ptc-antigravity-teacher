#!/usr/bin/env python3
"""Antigravity lifecycle hooks for ptc-antigravity-teacher.

Modes:
  session        - SessionStart: auto-bootstraps postep/ from szablony/ if missing,
                   then injects profile + study snapshot + active errors + countdown.
  pre_invocation - PreInvocation: ensures context is also injected in /btw branches
                   (where SessionStart does not re-fire) or after postep/ changes,
                   deduplicated per conversationId + content hash.
  pre_tool       - PreToolUse: blocks read_file on full materialy/*.pdf and any writes
                   inside materialy/.
"""

import datetime
import hashlib
import json
import os
import shutil
import sys
import tempfile

EXAM_DATE = datetime.date(2027, 1, 15)
PROJECT_ROOT = os.path.realpath(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
)
POSTEP_FILES = ("profil.md", "plan_nauki.md", "bledy_do_powtorki.md")


def read_stdin_json() -> dict:
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def ensure_postep_files() -> None:
    """Copy missing private student files from szablony/ to gitignored postep/."""
    postep_dir = os.path.join(PROJECT_ROOT, "postep")
    szablony_dir = os.path.join(PROJECT_ROOT, "szablony")
    try:
        os.makedirs(postep_dir, exist_ok=True)
        for fname in POSTEP_FILES:
            dst = os.path.join(postep_dir, fname)
            src = os.path.join(szablony_dir, fname)
            if not os.path.exists(dst) and os.path.isfile(src):
                shutil.copyfile(src, dst)
    except OSError:
        pass


def extract_profile() -> str:
    prof_path = os.path.join(PROJECT_ROOT, "postep", "profil.md")
    if not os.path.isfile(prof_path):
        return ""
    with open(prof_path, "r", encoding="utf-8") as f:
        raw_lines = [line.strip() for line in f if line.strip()]
    limit = 15 if any("[DO UZUPEŁNIENIA NA STARCIE]" in l for l in raw_lines) else 6
    return "\n".join(raw_lines[:limit])


def extract_snapshot() -> str:
    plan_path = os.path.join(PROJECT_ROOT, "postep", "plan_nauki.md")
    lines = []
    if os.path.isfile(plan_path):
        in_snap = False
        with open(plan_path, "r", encoding="utf-8") as f:
            for line in f:
                s = line.rstrip("\n")
                if s.startswith("## Aktualny stan") or s.startswith("## Aktualny status"):
                    in_snap = True
                    continue
                if in_snap:
                    if s.strip() == "---" or s.startswith("## "):
                        break
                    if s.strip():
                        lines.append(s)
                    if len(lines) >= 12:
                        break
    return "\n".join(lines) if lines else "(brak snapshotu w postep/plan_nauki.md)"


def extract_active_errors() -> str:
    err_path = os.path.join(PROJECT_ROOT, "postep", "bledy_do_powtorki.md")
    if not os.path.isfile(err_path):
        return ""
    active = []
    in_new = False
    with open(err_path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s.startswith("## Nowe wpisy"):
                in_new = True
                continue
            if in_new and s.startswith("- ") and "[OPANOWANE]" not in s:
                active.append(s)
                if len(active) >= 8:
                    break
    return "\n".join(active)


def build_context_message() -> tuple[str, str]:
    ensure_postep_files()
    today = datetime.date.today()
    days_left = (EXAM_DATE - today).days
    prof = extract_profile()
    snap = extract_snapshot()
    errs = extract_active_errors()

    parts = [
        f"[PTC cz. 2 — auto-snapshot | dzisiaj: {today.isoformat()} | do kolokwium (2027-01-15): {days_left} dni]",
    ]
    if prof:
        parts.append("Profil studenta (postep/profil.md):")
        parts.append(prof)
    parts.append("Aktualny status (postep/plan_nauki.md):")
    parts.append(snap)
    if errs:
        parts.append("Aktywne błędy do powtórki (postep/bledy_do_powtorki.md):")
        parts.append(errs)
    parts.append(
        "[Auto-zapis postep/: WŁĄCZONY na stałe — po każdym domkniętym zadaniu/błędzie "
        "od razu aktualizuj postep/plan_nauki.md i postep/bledy_do_powtorki.md bez pytania, także w /btw.]"
    )
    msg = "\n".join(parts)
    digest = hashlib.sha256(msg.encode("utf-8")).hexdigest()[:12]
    return msg, digest


def state_file_path(payload: dict) -> str:
    art_dir = payload.get("artifactDirectoryPath")
    if art_dir:
        scratch = os.path.join(art_dir, "scratch")
        try:
            os.makedirs(scratch, exist_ok=True)
            return os.path.join(scratch, ".ptc_hook_state.json")
        except OSError:
            pass
    conv = payload.get("conversationId") or "default"
    safe = "".join(c for c in conv if c.isalnum() or c in "-_")[:48]
    return os.path.join(tempfile.gettempdir(), f"ptc_hook_state_{safe}.json")


def load_state(path: str) -> dict:
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_state(path: str, data: dict) -> None:
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)
    except Exception:
        pass


def handle_session(payload: dict) -> dict:
    msg, digest = build_context_message()
    conv_id = payload.get("conversationId") or "default"
    st_path = state_file_path(payload)
    state = load_state(st_path)
    state[conv_id] = digest
    save_state(st_path, state)
    return {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": msg,
                }
            }
        ]
    }


def handle_pre_invocation(payload: dict) -> dict:
    if payload.get("invocationNum", 0) != 0:
        return {}
    msg, digest = build_context_message()
    conv_id = payload.get("conversationId") or "default"
    st_path = state_file_path(payload)
    state = load_state(st_path)
    if state.get(conv_id) == digest:
        return {}
    state[conv_id] = digest
    save_state(st_path, state)
    return {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": msg,
                }
            }
        ]
    }


def is_inside(path_str: str, base_dir: str) -> bool:
    if not path_str:
        return False
    full = path_str if os.path.isabs(path_str) else os.path.join(PROJECT_ROOT, path_str)
    real = os.path.realpath(full)
    base = os.path.realpath(base_dir)
    return real == base or real.startswith(base + os.sep)


def handle_pre_tool(payload: dict) -> dict:
    tc = payload.get("toolCall") or {}
    name = tc.get("name") or ""
    args = tc.get("args") or {}
    path_str = args.get("Path") or args.get("path") or ""
    mat_dir = os.path.join(PROJECT_ROOT, "materialy")

    if is_inside(path_str, mat_dir):
        if name == "read_file" and path_str.lower().endswith(".pdf"):
            return {
                "decision": "deny",
                "reason": (
                    "ZAKAZ read_file na całych plikach PDF z materialy/ (oszczędność tokenów). "
                    "Sprawdź notatki/indeks_slajdow.md i użyj narzedzia/pdf_slajd.swift (macOS) "
                    "lub narzedzia/pdf_slajd.py (Windows/Linux) z trybem text, search lub render."
                ),
            }
        if name in ("write_file", "edit_file"):
            return {
                "decision": "deny",
                "reason": "ZAKAZ modyfikacji plików w materialy/ — materiały wykładowe są tylko do odczytu.",
            }

    return {"decision": "allow"}


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    payload = read_stdin_json()
    if mode == "session":
        out = handle_session(payload)
    elif mode == "pre_invocation":
        out = handle_pre_invocation(payload)
    elif mode == "pre_tool":
        out = handle_pre_tool(payload)
    else:
        out = {}
    sys.stdout.write(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
