# PTC część 2 — Twój korepetytor AI w Google Antigravity

Kompletne, oszczędne tokenowo środowisko do nauki na sprawdzian **„PTC część 2”** (WI PP, **15.01.2027**, **1,5 h / 70 pkt**).

W środku masz: 4 kompendia egzaminacyjne, **23 autentyczne zadania z kolokwiów (2021–2026)** z **9 wektorowymi schematami 1:1 (`zadania/schematy/*.svg`)**, indeks 557 stron slajdów (agent nigdy nie ładuje całych PDF-ów), centrum narzędzi ze stoperem **1,5 h**, przeglądarką schematów do druku i 3 symulatorami HTML, sprawdzanie odręcznych zdjęć z kartki oraz metodykę nauki opartą na badaniach (krótkie rozgrzewki z poprzednich bloków, powtórki błędów `+1d/+3d/+7d` i zakaz oddawania gotowców przed Twoją próbą).

> **Bezproblemowe aktualizacje (`git pull`):** Twój prywatny profil, plan i błędy żyją w ignorowanym folderze `postep/`. Możesz w dowolnym momencie pobrać nowe poprawki z GitHuba bez konfliktów i bez utraty postępów.

---

## Szybki start (3 kroki)

### Krok 1: Zainstaluj wymagane narzędzia

| Narzędzie | Wymagane? | Po co? | Instalacja |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** | **Tak** | Uruchamia projekt (`GEMINI.md`, hooki, skille, reguły). | Aplikacja Google Antigravity |
| **Python 3** | **Tak** | Hooki auto-kontekstu, bezbłędna weryfikacja obliczeń (ROM/SRAM/redukcje) i obsługa PDF na Windows/Linux. | **macOS:** `brew install python` lub [python.org](https://www.python.org/downloads/)<br>**Windows:** [python.org](https://www.python.org/downloads/) *(zaznacz „Add python.exe to PATH”)*<br>**Linux:** `sudo apt install python3` |
| **Git** | **Zalecane** | Klonowanie repo i łatwe aktualizacje przez `git pull`. | **macOS:** `xcode-select --install`<br>**Windows:** [git-scm.com](https://git-scm.com/downloads)<br>**Linux:** `sudo apt install git` |
| **PyMuPDF** *(tylko Windows/Linux)* | *Nie na macOS* | Wyciąganie i render 1 slajdu z PDF-ów (na macOS działa wbudowany `swift` bez instalacji). | **Windows / Linux:** `pip install pymupdf` *(lub lekko tylko tekst: `pip install pypdf`)* |

---

### Krok 2: Pobierz projekt i dorzuć PDF-y

**Opcja A — z GitHuba *(zalecane — dostajesz aktualizacje przez `git pull`)*:**
1. Sklonuj repozytorium:
   ```bash
   git clone https://github.com/Jasiostwor/ptc-antigravity-teacher.git
   ```
2. Skopiuj PDF-y z eKursów do folderu `materialy/` *(publiczne repo celowo nie zawiera cudzych PDF-ów)*:
   - **8 plików z zakresu PTC cz. 2:** `liczniki.pdf`, `PTCw3_25.pdf`, `PTCW4_26.pdf`, `automaty.pdf`, `ptc_w5_26swp.pdf`, `ptc_cw5-6_26.pdf`, `ptcw_14_25v.pdf`, `PTCw_pamiec_25.pdf`.
3. Otwórz folder `ptc-antigravity-teacher` w **Google Antigravity** jako projekt (`Projects`).

**Opcja B — z gotowej paczki ZIP:** rozpakuj archiwum (PDF-y są już w `materialy/`) i otwórz folder w Google Antigravity jako projekt.

> **Oszczędność limitu:** wyłącz tymczasowo w **Plugins Manager** nieużywane pluginy programistyczne (np. Expo, Firebase, Mobbin) — odzyskasz ~3–4 tys. tokenów na **każdym** zapytaniu.

---

### Krok 3: Pierwszy czat — uruchom `/plan` i `/start`

Otwórz pierwszy czat w tym projekcie i **wpisz po prostu**:

```text
/plan /start
```

**Co zrobi za Ciebie agent (automatycznie):**
1. Po cichu sprawdzi Twój system, Pythona, narzędzie PDF i utworzy Twój prywatny folder `postep/` z szablonów.
2. Wyświetli Ci **4 klikalne pytania** (kiedy zaczynasz, co sprawiało kłopot w PTC cz. 1, jaki styl pracy wolisz oraz czy agent ma próbować odzywać się stylem profesora z okazjonalnymi anegdotami).
3. Dobierze wariant planu do liczby dni pozostałych do `15.01.2027`:
   - **Tryb pełny (≥ 14 dni):** wszystkie 4 bloki + 3 próbne kolokwia po **1,5 h / 70 pkt** (cel: 55–70 pkt),
   - **Tryb intensywny (6–13 dni):** skondensowane bloki + codzienne 10-min sprinty + 2 próbne kolokwia po **1,5 h / 70 pkt** (cel: 45–58 pkt),
   - **Tryb ratunkowy (≤ 5 dni):** pakiet „pewne zaliczenie” (~40–48/70 pkt: Liczniki + SRAM + redukcja/ROM + `1 z N`).
4. Pokaże gotowy plan (z wbudowanymi rozgrzewkami, powtórkami błędów, sprintami i buforami) do zatwierdzenia jednym kliknięciem i zapisze zwięzły profil (max 6 linii) w `postep/profil.md` oraz harmonogram w `postep/plan_nauki.md`.

> **Uwaga dla Windows:** jeśli w terminalu komenda `python3` otwiera Microsoft Store zamiast Pythona, wyłącz ten alias w *Ustawienia → Aplikacje → Aliasy wykonywania aplikacji (`python3.exe`)* albo skopiuj `python.exe` jako `python3.exe`. Nie edytuj trackowanych plików repo, żeby `git pull` zawsze wchodził czysto (gdybyś musiał zmienić `.agents/hooks.json`, od razu uruchom `git update-index --skip-worktree .agents/hooks.json`).

---

## Jak używać na co dzień (ściąga komend)

Najważniejsza zasada: **1 czat = 1 blok lub 1 próbne kolokwium**. Nie musisz pisać „kończymy na dziś” — agent sam zapisuje postępy w `postep/` po każdym domkniętym kroku, a na starcie kolejnego czatu (również w `/btw`) hook automatycznie wstrzykuje Twój profil, plan i listę błędów.

| Co wpisać w czacie | Co się stanie |
| :--- | :--- |
| **`dalej`** | **Codzienny start w nowym czacie (zastępuje wpisywanie `/trener-ptc`):** 3-linijkowy status → 1 krótkie pytanie rozgrzewkowe ze starszego bloku (*interleaving*) → dzisiejszy krok z Twojego planu (w tym styl i anegdoty profesora z `notatki/anegdoty_profesora.md`, jeśli włączyłeś je w konfiguracji). |
| **`status`** | Szybki dashboard gotowości przeliczony na punkty egzaminacyjne (`X / 70 pkt`) + lista zaległych powtórek z `postep/bledy_do_powtorki.md`. |
| **`quiz`** | Błyskawiczny 5-pytaniowy quiz klikany (`ask_question`) z najczęstszych pułapek egzaminacyjnych → wynik `X/5` + automatyczny zapis pomyłek do powtórki. |
| **`egzamin`** | 1-kliknięciowy skrót do `/sprawdz-kolokwium` (**1,5 h / 70 pkt**): wybór formatu (**Wariant A:** 4 bloki w stylu `14.01.2022` vs **Wariant B:** duża synteza BO/ASM + wybór 3A/3B w stylu `16.01.2026`) + wbudowany timer **90 min** i surowa ocena wg zasad profesora. |
| **Wklej zdjęcie (`Cmd+V`)** lub napisz **`sprawdź najnowsze`** | Uruchamia `/sprawdz-kartke`: bierze wklejone zdjęcie lub najnowszy plik z `zadania/dzienne/` (automatycznie konwertuje `.HEIC` z iPhone'a na macOS), najpierw wypisuje co odczytał z pisma, a potem wskazuje błędy bez dawania od razu gotowca. |
| **`ściąga`** | Na dzień przed kolokwium (14.01) generuje w `postep/sciaga_przed_kolokwium.md` 1-stronicową kartę z **Twoich własnych błędów** + kluczowych wzorów. |
| **`sprawdź aktualizacje`** | Robi `git fetch`, streszcza nowości z GitHuba w 2–3 punktach i pobiera je czystym `git pull --ff-only` bez ruszania `postep/`. |
| **`/trener-ptc`** | Opcjonalny skrót, gdy chcesz wskoczyć poza planem w konkretny temat lub 10-minutowy sprint (zegar BCD, redukcja, przeplot SRAM) — na co dzień wystarczy samo `dalej`. |
| **`/pdf-materialy`** | Podgląd pojedynczego slajdu profesora (tekst albo 1 obrazek PNG schematu) zamiast marnowania tokenów na cały PDF. |

---

## Centrum symulatorów i stoper 1,5 h (`narzedzia/index.html`)

Otwórz plik **`narzedzia/index.html`** w przeglądarce — masz tam w jednej zakładce:
- **Stoper egzaminacyjny `90:00` (1,5 h)** z podziałem faz na 4 zadania (`15 + 22 + 28 + 15 min` + `10 min` na sprawdzenie) i sygnałem ostrzegawczym na 15 min przed końcem, plus presety **`10:00` (sprint)** i **`02:00` (rozgrzewka)**.
- **4 narzędzia graficzne i symulatory (działają offline, zero bibliotek):**
  1. `zadania_graficzne.html` — **przeglądarka schematów 1:1 (SVG + tryb druku czystej kartki)** dla autentycznych zadań `K3.1–K3.7` (BO i ASM) oraz `K4.2` (wykresy czasowe SRAM),
  2. `symulator_automatow.html` — automaty z wykładu krok po kroku (U2/UZ/NKB + tabele `ROM1`/`ROM2` i wariant 2 ze slajdu 39),
  3. `trener_redukcji.html` — klikana tablica równoważności (4 przykłady z wykładu i zestawu + animacja propagacji `X1 → X2 → X3`),
  4. `kalkulator_sram.html` — macierz SRAM, przełącznik `GCS'` (stan `Z`), przeplot oraz własne klikane przypisanie linii do demuxa.
- **Checklistę ostatnich 10 minut kolokwium** (najczęstsze pułapki punktowe profesora).

---

## 4 zasady skutecznej i taniej nauki

1. **Nowy temat = nowy czat + słowo `dalej`.** Historia długiego czatu rośnie z każdą turą i zjada limit; nowy czat dzięki hookowi od razu wie, gdzie skończyłeś.
2. **Dobieraj model pod zadanie:** lżejszy model do powtórek teorii i fiszek; mocniejszy do sprawdzania zdjęć z kartki, trudnych zadań ASM/redukcji i pełnych kolokwiów próbnych.
3. **Zawsze spróbuj sam przed podpowiedzią:** agent nie odda gotowca przed Twoją próbą (badania pokazują, że bierne czytanie gotowych rozwiązań od AI obniża wynik na samodzielnym egzaminie).
4. **Rysuj na kartce długopisem:** na kolokwium nie ma myszki ani `Ctrl+Z` — wrzucaj zdjęcia z kartki (wklej `Cmd+V` lub zrzuć do `zadania/dzienne/`).

---

## Struktura projektu (dla zaawansowanych)

| Ścieżka | W Git? | Zawartość |
| :--- | :---: | :--- |
| `GEMINI.md` | Trackowany | Stałe zasady projektu (≤ 5.5 KB): zakres, wykluczenia, komendy i hierarchia źródeł. Nigdy nieedytowany podczas nauki. |
| `szablony/` | Trackowany | Czyste wzory (`profil.md`, `plan_nauki.md`, `bledy_do_powtorki.md`) kopiowane automatycznie raz do `postep/`. |
| `postep/` | **Ignorowany** | Twój prywatny profil, plan, dziennik błędów (`+1d/+3d/+7d`), wygenerowana `sciaga_przed_kolokwium.md` oraz opcjonalny plik `moje_anegdoty.md`. |
| `materialy/` | PDF ignorowane | `zakres1.md`, `zakres2.md` oraz PDF-y wykładowe/ćwiczeniowe (tylko do odczytu — chronione hookiem). |
| `notatki/` | Trackowany | 4 kompendia (`01..04`), `indeks_slajdow.md` (mapa slajdów w zakresie cz. 2) oraz `anegdoty_profesora.md` (humorystyczne powiedzonka, ładowane on-demand). |
| `zadania/` | Próbne/zdjęcia ignorowane | `01_zestaw_startowy.md` (9 zadań), **`02_zadania_z_kolokwiow.md` (23 autentyczne zadania 2021–2026)**, **`schematy/*.svg` (9 wektorowych schematów 1:1)**, zweryfikowane klucze `*klucz*.md` (chronione przed spoilerem), `dzienne/` na zdjęcia. |
| `narzedzia/` | Trackowany | `index.html` (hub + stoper 1,5 h), `zadania_graficzne.html` (schematy 1:1 + druk), 3 symulatory offline (`symulator_automatow`, `trener_redukcji`, `kalkulator_sram`), `pdf_slajd.swift` (macOS), `pdf_slajd.py` (cross-platform), `check_projekt.py`. |
| `.agents/` | Trackowany | `hooks.json` (`SessionStart` + `/btw`-safe `PreInvocation` + `PreToolUse`), 3 reguły i 6 skilli (`/start`, `/trener-ptc`, `/sprawdz-kartke`, `/sprawdz-kolokwium`, `/pdf-materialy`, `/wizualizator-ptc`). |

Szybki test poprawności środowiska w dowolnym momencie:
```bash
python3 narzedzia/check_projekt.py
```
