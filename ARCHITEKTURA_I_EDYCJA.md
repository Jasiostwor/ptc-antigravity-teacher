# Architektura systemu i przewodnik edycji (`ptc-antigravity-teacher`)

Zwięzła dokumentacja techniczna: jak działa środowisko do nauki **PTC część 2** w Google Antigravity oraz jak je bezpiecznie rozwijać i aktualizować bez psucia `git pull` i budżetu tokenów.

---

## 1. Jak działa ten system (5 warstw)

Całość jest zaprojektowana wokół dwóch celów: **maksymalnej oszczędności tokenów** oraz **bezkonfliktowych aktualizacji (`git pull --ff-only`)** dla każdego studenta.

### Warstwa 1: Stała pamięć projektu (`GEMINI.md`, limit ≤ 5.5 KB)
- Plik `GEMINI.md` jest ładowany w każdej turze rozmowy.
- Przechowuje wyłącznie stałe fundamenty: zakres 4 bloków, listę wykluczeń (bez VHDL, PLD, TTL/CMOS, DRAM, Cache, mikrokodu), hierarchię źródeł i listę szybkich komend.
- **Nie jest edytowany w trakcie nauki** — wszystkie dane indywidualne żyją w ignorowanym katalogu `postep/`.

### Warstwa 2: Automatyczne hooki (`.agents/hooks.json` + `.agents/hooks/ptc_hooks.py`)
- **`SessionStart` i `PreInvocation` (działa też w wątkach pobocznych `/btw` z deduplikacją):**
  - automatycznie tworzy brakujące pliki w `postep/` na podstawie wzorów z `szablony/`,
  - wstrzykuje **max 6 niepustych linii** z `postep/profil.md` (w tym flagę `Styl profesora: TAK / NIE`; w trakcie pierwszego uruchomienia przed usunięciem znacznika `[DO UZUPEŁNIENIA NA STARCIE]` do 15 linii),
  - wstrzykuje snapshot stanu z `postep/plan_nauki.md`, aktywne błędy z `postep/bledy_do_powtorki.md` oraz odliczanie dni do kolokwium (`15.01.2027`).
- **`PreToolUse`:**
  - twardo blokuje `read_file` na całych plikach PDF z `materialy/` (557 stron), wymuszając użycie lekkich narzędzi `pdf_slajd.swift` / `pdf_slajd.py`,
  - twardo blokuje modyfikację jakichkolwiek plików w `materialy/`.

### Warstwa 3: Reguły warunkowe (`.agents/rules/` — ładowane tylko w kontekście)
- `aktualizacja-kontekstu.md` — bezobsługowy zapis postępów po każdym domkniętym kroku wyłącznie w `postep/` (bez czekania na „kończymy na dziś” i bez commitów postępu na `main`).
- `weryfikacja-obliczen.md` — cicha weryfikacja w `python3` przed podaniem lub oceną nietrywialnych obliczeń (arytmetyka szeregowa, redukcja stanów, ROM BIN/HEX, przeplot i czasy SRAM, moduły zegarów).
- `higiena-zadan-i-zdjec.md` — zakaz otwierania kluczy `*klucz*.md` przed próbą studenta, selektywne czytanie bloków banku zadań przez `Mapa sekcji` (`StartLine`/`EndLine`) oraz otwieranie max 1 zdjęcia naraz.

### Warstwa 4: Skille (`.agents/skills/` — ładowane na żądanie)
- `/start` (`start/SKILL.md`) — jednorazowy onboarding (test środowiska + 4 klikalne pytania `ask_question`, w tym wybór stylu profesora + dobór planu Pełny / Intensywny / Ratunkowy).
- `/trener-ptc` (`trener-ptc/SKILL.md`) — logika komend jednosłownych (`dalej`, `status`, `quiz`, `egzamin`, `ściąga`, `sprawdź aktualizacje`), rozgrzewki *interleaving*, 3-stopniowy *fading scaffolding* oraz okazjonalne anegdoty on-demand z `notatki/anegdoty_profesora.md` (gdy `Styl profesora: TAK`).
- `/sprawdz-kartke` (`sprawdz-kartke/SKILL.md`) — sprawdzanie zdjęć z kartki (wklejonych `Cmd+V`, z `zadania/dzienne/`, komendy „sprawdź najnowsze”, automatyczna konwersja `.HEIC` na macOS); zawsze najpierw transkrypcja bez zgadywania nieczytelnych podpisów, potem checklista błędów.
- `/sprawdz-kolokwium` (`sprawdz-kolokwium/SKILL.md`) — generator i surowy egzaminator (**1,5 h = 90 min, 70 pkt**): **Wariant A** (4 bloki, styl `14.01.2022`) lub **Wariant B** (duża synteza BO/ASM + wybór 3A/3B, styl `16.01.2026`) + opcjonalny timer `schedule`.
- `/pdf-materialy` (`pdf-materialy/SKILL.md`) — wyszukiwanie przez `notatki/indeks_slajdow.md` oraz `pdf_slajd.swift` (macOS) / `pdf_slajd.py` (Windows/Linux): `search` → `text` → 1-slajdowy `render` do `/tmp/`.
- `/wizualizator-ptc` (`wizualizator-ptc/SKILL.md`) — hierarchia wizualizacji: gotowe schematy 1:1 (`zadania/schematy/*.svg` + `narzedzia/zadania_graficzne.html`) → Mermaid → interaktywne symulatory HTML.

### Warstwa 5: Materiały, bank zadań i narzędzia offline
- `notatki/` — 4 kompendia (`01..04_*.md`), `indeks_slajdow.md` oraz `anegdoty_profesora.md` (ładowane wyłącznie on-demand, zero narzutu tokenów na starcie).
- `zadania/` — `01_zestaw_startowy.md`, `02_zadania_z_kolokwiow.md` (23 autentyczne zadania 2021–2026 z nagłówkiem `Mapa sekcji`), 9 wektorowych schematów 1:1 w `zadania/schematy/*.svg` oraz chronione klucze `*klucz*.md`.
- `narzedzia/` — `index.html` (hub + stoper `90:00`), `zadania_graficzne.html` (przeglądarka schematów 1:1 z trybem czystej kartki do druku), 3 symulatory offline (`symulator_automatow.html`, `trener_redukcji.html`, `kalkulator_sram.html`), `pdf_slajd.swift`, `pdf_slajd.py` oraz `check_projekt.py`.

---

## 2. Jak edytować system (bez psucia `git pull` i limitów)

### Złota zasada podziału plików
- **Pliki wspólne (trackowane w Git):** `GEMINI.md`, `README.md`, `.agents/`, `notatki/`, `szablony/`, `narzedzia/`, `zadania/01_*`, `zadania/02_*`, `zadania/schematy/`. Zmiany tutaj po wypchnięciu na `main` trafiają do wszystkich użytkowników przez czyste `git pull --ff-only` (lub komendę `sprawdź aktualizacje`).
- **Pliki prywatne studenta (ignorowane przez `.gitignore`):** `postep/*` (`profil.md`, `plan_nauki.md`, `bledy_do_powtorki.md`, `sciaga_przed_kolokwium.md`, opcjonalne `moje_anegdoty.md`), `zadania/dzienne/*`, `zadania/kolokwium_probne_*.md`, `materialy/*.pdf`. Nigdy nie dodawaj ich na siłę do Gita.

### Najczęstsze modyfikacje — gdzie wejść

| Co chcesz zmienić | Gdzie edytować | Na co uważać |
| :--- | :--- | :--- |
| **Dodać anegdoty profesora** | `notatki/anegdoty_profesora.md` *(dla wszystkich)* albo `postep/moje_anegdoty.md` *(tylko lokalnie)* | Zero imion/nazwisk — pilnuje tego strażnik anonimizacji w `check_projekt.py`. |
| **Dodać nowe zadanie z kolokwium** | `zadania/02_zadania_z_kolokwiow.md` + `zadania/02_klucz_kolokwiow.md` | Po dodaniu zaktualizuj numery linii w `Mapa sekcji` na górze obu plików; obliczenia zweryfikuj w `python3`. |
| **Dodać schemat 1:1 (SVG)** | 1. Zapisz plik `zadania/schematy/<ID>_nazwa.svg`<br>2. Osadź `![...](schematy/<ID>_nazwa.svg)` w `02_zadania_z_kolokwiow.md`<br>3. Dopisz wpis w tablicy `TASKS` w `narzedzia/zadania_graficzne.html` | `check_projekt.py` sprawdza poprawność XML każdego SVG i czy każdy link z banku zadań istnieje na dysku. |
| **Zmienić komendę lub zachowanie trybu** | Odpowiedni plik `.agents/skills/<nazwa>/SKILL.md` lub `.agents/rules/*.md` | Jeśli zmieniasz nazwę komendy lub format egzaminu, zaktualizuj też `GEMINI.md` i `README.md`. |
| **Zmienić zasady globalne / zakres** | `GEMINI.md` | **Twardy limit ≤ 5.5 KB (`5632 B`)** — zastępuj i skracaj zamiast doklejać. |
| **Zmienić domyślny plan / profil startowy** | `szablony/plan_nauki.md`, `szablony/profil.md`, `szablony/bledy_do_powtorki.md` | Zmiana w `szablony/` działa dla nowych kopii (nie nadpisze istniejącego `postep/` u osób, które już zaczęły). Snapshot ≤ 10 linii, profil po onboardingu ≤ 6 linii. |
| **Zmienić datę kolokwium lub logikę hooków** | `.agents/hooks/ptc_hooks.py` (`EXAM_DATE`) i `.agents/hooks.json` | Nie edytuj niczego w `materialy/`. |

### Procedura po każdej edycji (zawsze 3 kroki)

1. **Uruchom automatyczną weryfikację:**
   ```bash
   python3 narzedzia/check_projekt.py
   ```
   Skrypt sprawdza: limit `GEMINI.md` (≤ 5632 B), długość snapshotu (≤ 10 linii), brak znaków kontrolnych w Markdownie, składnię JSON/Python/JS (wszystkie pliki HTML), poprawność XML i linków wszystkich `zadania/schematy/*.svg`, brak danych osobowych (anonimizacja) oraz obecność plików w `materialy/`.

2. **Sprawdź diff i zrób czysty commit:**
   ```bash
   git status --short
   git diff --check
   git add <zmienione_pliki>
   git commit -m "feat/fix/docs: krótki opis zmiany"
   ```

3. **Wypchnij na GitHuba (gdy chcesz udostępnić aktualizację innym):**
   ```bash
   git push origin main
   ```
   Pozostali użytkownicy pobiorą zmiany bez konfliktów, wpisując w czacie **`sprawdź aktualizacje`** lub uruchamiając `git pull --ff-only`.
