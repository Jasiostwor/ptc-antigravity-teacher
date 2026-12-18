#!/usr/bin/env python3
"""Cross-platform CLI do oszczędnego korzystania z PDF-ów w materialy/.

Identyczny interfejs jak narzedzia/pdf_slajd.swift:
  python3 narzedzia/pdf_slajd.py text <plik.pdf> <strony>
  python3 narzedzia/pdf_slajd.py render <plik.pdf> <strona> [out.png]
  python3 narzedzia/pdf_slajd.py search <fraza> [--all]

Obsługiwane backendy (wykrywane automatycznie):
  1. PyMuPDF (`fitz`) — pełna obsługa text, search i render (zalecane na Windows/Linux: pip install pymupdf)
  2. `pypdf` — obsługa text i search (+ render przez pdftoppm jeśli dostępny)
  3. macOS fallback — deleguje do `swift narzedzia/pdf_slajd.swift` bez potrzeby instalacji paczek Pythona.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

PTC2_SCOPE = [
    ("liczniki.pdf", [(1, 52)]),
    ("PTCw3_25.pdf", [(26, 30), (33, 43)]),
    ("PTCW4_26.pdf", [(1, 31)]),
    ("automaty.pdf", [(1, 41)]),
    ("ptc_w5_26swp.pdf", [(1, 38), (46, 53)]),
    ("ptc_cw5-6_26.pdf", [(1, 38), (58, 63), (67, 73), (75, 98)]),
    ("ptcw_14_25v.pdf", [(2, 2), (13, 22)]),
    ("PTCw_pamiec_25.pdf", [(2, 6), (14, 19)]),
    ("przykladowe zadania 2026.pdf", [(2, 4)]),
]


def resolve_pdf(arg: str) -> str | None:
    for cand in (arg, os.path.join(PROJECT_ROOT, "materialy", arg), os.path.join("materialy", arg)):
        if os.path.isfile(cand):
            return cand
    return None


def is_in_scope(filename: str, page: int) -> bool:
    for fname, ranges in PTC2_SCOPE:
        if fname == filename:
            return any(a <= page <= b for a, b in ranges)
    return False


def parse_pages(spec: str, max_page: int) -> list[int]:
    out = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            bounds = part.split("-", 1)
            if len(bounds) == 2 and bounds[0].isdigit() and bounds[1].isdigit():
                a, b = int(bounds[0]), int(bounds[1])
                for p in range(a, b + 1):
                    if 1 <= p <= max_page:
                        out.append(p)
        elif part.isdigit():
            p = int(part)
            if 1 <= p <= max_page:
                out.append(p)
    return out


def clean_text(raw: str) -> str:
    return "\n".join(line.strip() for line in raw.splitlines() if line.strip())


def detect_backend() -> str:
    try:
        import fitz  # noqa: F401
        return "fitz"
    except ImportError:
        pass
    try:
        import pypdf  # noqa: F401
        return "pypdf"
    except ImportError:
        pass
    swift_script = os.path.join(SCRIPT_DIR, "pdf_slajd.swift")
    if sys.platform == "darwin" and shutil.which("swift") and os.path.isfile(swift_script):
        return "swift"
    return "none"


def read_doc_pages(path: str, backend: str) -> list[str]:
    if backend == "fitz":
        import fitz
        with fitz.open(path) as doc:
            return [page.get_text("text") or "" for page in doc]
    if backend == "pypdf":
        import pypdf
        reader = pypdf.PdfReader(path)
        return [(p.extract_text() or "") for p in reader.pages]
    raise RuntimeError("No Python PDF backend")


def cmd_text(file_arg: str, pages_arg: str, backend: str) -> int:
    path = resolve_pdf(file_arg)
    if not path:
        sys.stderr.write(f"Błąd: nie znaleziono PDF '{file_arg}'\n")
        return 1
    pages_txt = read_doc_pages(path, backend)
    name = os.path.basename(path)
    pages = parse_pages(pages_arg, len(pages_txt))
    if not pages:
        sys.stderr.write(f"Błąd: niepoprawny zakres stron '{pages_arg}' (plik ma {len(pages_txt)} str.)\n")
        return 1
    for p in pages:
        warn = "" if is_in_scope(name, p) else " [UWAGA: poza zakresem PTC cz. 2]"
        print(f"=== {name} : slajd {p}/{len(pages_txt)}{warn} ===")
        txt = clean_text(pages_txt[p - 1])
        print(txt if txt else "(brak warstwy tekstowej — użyj trybu render)")
    return 0


def cmd_render(file_arg: str, page_arg: str, out_arg: str | None, backend: str) -> int:
    path = resolve_pdf(file_arg)
    if not path:
        sys.stderr.write(f"Błąd: nie znaleziono PDF '{file_arg}'\n")
        return 1
    if not page_arg.isdigit():
        sys.stderr.write(f"Błąd: niepoprawny numer strony '{page_arg}'\n")
        return 1
    p = int(page_arg)
    name = os.path.basename(path)
    base = os.path.splitext(name)[0]
    out_path = out_arg or os.path.join(tempfile.gettempdir(), f"ptc_{base}_s{p}.png")

    if backend == "fitz":
        import fitz
        with fitz.open(path) as doc:
            if not (1 <= p <= len(doc)):
                sys.stderr.write(f"Błąd: strona poza zakresem 1-{len(doc)}\n")
                return 1
            pix = doc[p - 1].get_pixmap(dpi=150)
            pix.save(out_path)
            size_kb = os.path.getsize(out_path) // 1024
            warn = "" if is_in_scope(name, p) else " [UWAGA: poza zakresem PTC cz. 2]"
            print(f"{out_path} ({pix.width}x{pix.height}, {size_kb} KB){warn}")
            return 0

    if shutil.which("pdftoppm"):
        prefix = os.path.splitext(out_path)[0]
        res = subprocess.run(
            ["pdftoppm", "-png", "-r", "150", "-singlefile", "-f", str(p), "-l", str(p), path, prefix],
            capture_output=True, text=True
        )
        if res.returncode == 0 and os.path.isfile(prefix + ".png"):
            if prefix + ".png" != out_path:
                os.replace(prefix + ".png", out_path)
            size_kb = os.path.getsize(out_path) // 1024
            warn = "" if is_in_scope(name, p) else " [UWAGA: poza zakresem PTC cz. 2]"
            print(f"{out_path} ({size_kb} KB){warn}")
            return 0

    sys.stderr.write("Tryb render wymaga PyMuPDF (zainstaluj: pip install pymupdf) lub pdftoppm.\n")
    return 1


def cmd_search(query: str, include_all: bool, backend: str) -> int:
    needle = query.lower()
    hits = 0
    max_hits = 25
    mat_dir = os.path.join(PROJECT_ROOT, "materialy")

    if include_all:
        files = sorted(f for f in os.listdir(mat_dir) if f.lower().endswith(".pdf"))
        targets = [(f, None) for f in files]
    else:
        targets = PTC2_SCOPE

    for fname, ranges in targets:
        path = resolve_pdf(fname)
        if not path:
            continue
        pages_txt = read_doc_pages(path, backend)
        for idx, raw in enumerate(pages_txt):
            p = idx + 1
            if ranges is not None and not any(a <= p <= b for a, b in ranges):
                continue
            lower = raw.lower()
            pos = lower.find(needle)
            if pos != -1:
                start = max(0, pos - 35)
                end = min(len(raw), pos + len(needle) + 65)
                snippet = re.sub(r"\s+", " ", raw[start:end])
                print(f"{fname}:s{p} — ...{snippet}...")
                hits += 1
                if hits >= max_hits:
                    print(f"(limit {max_hits} trafień — zawęź frazę)")
                    return 0
    if hits == 0:
        suffix = "" if include_all else " w zakresie PTC cz. 2 (spróbuj --all)"
        print(f"Brak trafień dla '{query}'{suffix}.")
    return 0


def main() -> int:
    if len(sys.argv) < 3:
        sys.stderr.write(
            "Użycie:\n"
            "  python3 narzedzia/pdf_slajd.py text <plik.pdf> <strony>\n"
            "  python3 narzedzia/pdf_slajd.py render <plik.pdf> <strona> [out.png]\n"
            "  python3 narzedzia/pdf_slajd.py search <fraza> [--all]\n"
        )
        return 1

    backend = detect_backend()
    if backend == "swift":
        swift_script = os.path.join(SCRIPT_DIR, "pdf_slajd.swift")
        return subprocess.call(["swift", swift_script, *sys.argv[1:]])
    if backend == "none":
        sys.stderr.write(
            "Brak biblioteki PDF dla Pythona. Zainstaluj jedną komendą:\n"
            "  pip install pymupdf   (pełna obsługa: text + search + render PNG)\n"
            "lub lekko (tylko tekst): pip install pypdf\n"
        )
        return 1

    cmd = sys.argv[1]
    if cmd == "text" and len(sys.argv) >= 4:
        return cmd_text(sys.argv[2], sys.argv[3], backend)
    if cmd == "render" and len(sys.argv) >= 4:
        return cmd_render(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) >= 5 else None, backend)
    if cmd == "search":
        include_all = "--all" in sys.argv[2:]
        q = " ".join(a for a in sys.argv[2:] if a != "--all")
        return cmd_search(q, include_all, backend)
    sys.stderr.write(f"Nieznana komenda: {cmd}\n")
    return 1


if __name__ == "__main__":
    sys.exit(main())
